from AiBrowserAgent.brain.actions.browser_agent import get_agent


def _run_with_retry(fn, **kwargs):
    last_error = None
    for attempt in range(2):
        try:
            agent = get_agent()
            method = getattr(agent, fn)
            return method(**kwargs)
        except Exception as e:          # broaden: catches TypeError/AttributeError too
            last_error = e
            continue
    print(f"Browser action failed after retries: {last_error}")
    return False


def open_website(url: str) -> bool:
    return _run_with_retry("do_open_website", url=url)


def youtube_search(query: str) -> bool:
    return _run_with_retry("do_youtube_search", query=query)


def form_filler(url: str) -> bool:
    return _run_with_retry("form_filler", url=url)   