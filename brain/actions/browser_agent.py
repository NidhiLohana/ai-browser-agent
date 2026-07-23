import threading
import queue
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
from AiBrowserAgent.brain.actions.formfiller import get_details
from AiBrowserAgent.brain.prompts import google_form_filler_prompt
from AiBrowserAgent.brain.embeddings import (
    send_llm_a_prompt,
    get_context
)
import json

class BrowserAgent:
    def __init__(self, headless: bool = False):
        self._cmd_queue = queue.Queue()
        self._ready = threading.Event()
        self.closed = threading.Event()
        self._thread = threading.Thread(target=self._run, args=(headless,), daemon=True)
        self._thread.start()
        self._ready.wait()

    def _run(self, headless):
        with sync_playwright() as p:
            self.browser = p.chromium.launch(headless=headless)

            def _on_disconnected():
                self.closed.set()
                self._cmd_queue.put((None, None))

            self.browser.on("disconnected", _on_disconnected)
            self._ready.set()

            while True:
                func, result_queue = self._cmd_queue.get()
                if func is None:
                    break
                try:
                    if not self.browser.is_connected():
                        raise RuntimeError("Browser is closed")
                    result_queue.put((True, func(self)))
                except Exception as e:
                    self.closed.set()
                    result_queue.put((False, e))

            if self.browser.is_connected():
                self.browser.close()

        self.closed.set()

    def _call(self, func):
        if self.closed.is_set():
            raise RuntimeError("Browser is closed")

        result_queue = queue.Queue()
        self._cmd_queue.put((func, result_queue))
        ok, result = result_queue.get()

        if not ok:
            self.closed.set()
            raise RuntimeError(f"Browser action failed: {result}")

        return result

    def _settle(self, page):
        """
        Best-effort extra settle time for late content (ads, lazy images).
        Bounded and non-fatal — if the page never goes idle, we just move on.
        """
        try:
            page.wait_for_load_state("networkidle", timeout=5000)
        except Exception:
            pass  # fine, page is usable even if background requests never stop

    # ---- actions: each opens a NEW tab, current tab is left untouched ----
    def do_open_website(self, url: str):
        def _action(agent):
            page = agent.browser.new_page()
            page.goto(url, wait_until="domcontentloaded", timeout=30000)
            agent._settle(page)
            page.bring_to_front()
            return True
        return self._call(_action)

    def do_youtube_search(self, query: str):
        def _action(agent):
            page = agent.browser.new_page()
            page.goto("https://www.youtube.com", wait_until="domcontentloaded", timeout=30000)
            page.locator('input[name="search_query"]').fill(query)
            page.locator('input[name="search_query"]').press("Enter")
            page.wait_for_load_state("domcontentloaded", timeout=30000)
            agent._settle(page)
            page.bring_to_front()
            return True
        return self._call(_action)


    def form_filler(self, url: str):
        def _action(agent):
            page = agent.browser.new_page()
            page.goto(url, wait_until="domcontentloaded", timeout=10000)
            agent._settle(page)

            soup = BeautifulSoup(page.content(), "html.parser")
            bs_questions = soup.find_all(attrs={"role": "listitem"})
            pw_questions = page.locator('[role="listitem"]')

            form_schema = get_details(bs_questions)  # dict: title -> {type, required, options}
            for idx, title in enumerate(form_schema):
                form_schema[title]["index"] = idx

            query_text = "\n".join(form_schema.keys())
            context = get_context(query_text)

            raw = send_llm_a_prompt(google_form_filler_prompt(form_schema, context))
            raw = raw.replace("```json", "").replace("```", "").strip()

            try:
                action = json.loads(raw)
            except json.JSONDecodeError:
                return "Sorry, I couldn't understand your request."

            for answer in action:
                title = answer["title"]
                if title not in form_schema:
                    print(f"{title} not found.")
                    continue
                value = answer["value"]
                if value is None:
                    continue

                info = form_schema[title]
                q = pw_questions.nth(info["index"])

                try:
                    if info["type"] in ("short_answer", "email", "number"):
                        q.locator("input").first.fill(str(value))
                    elif info["type"] == "paragraph":
                        q.locator("textarea").fill(str(value))
                    elif info["type"] == "multiple_choice":
                        q.get_by_role("radio", name=value).click()
                    elif info["type"] == "checkbox":
                        for option in value:
                            q.get_by_role("checkbox", name=option).click()
                    elif info["type"] == "dropdown":
                        q.locator('[role="combobox"]').click()
                        page.get_by_role("option", name=value).click()
                    else:
                        print(f"Unsupported type for {title}")
                except Exception as e:
                    print(f"Failed to fill {title}: {e}")

            page.bring_to_front()
            return True

        return self._call(_action)

_agent = None
_agent_lock = threading.Lock()


def get_agent() -> BrowserAgent:
    global _agent
    with _agent_lock:
        if _agent is None or _agent.closed.is_set():
            _agent = BrowserAgent(headless=False)
        return _agent


def close_agent():
    global _agent
    with _agent_lock:
        if _agent is not None:
            _agent.close()
            _agent = None