import json
import datetime
import PIL

from AiBrowserAgent.brain.actions.gmail import mail
from AiBrowserAgent.brain.embeddings import (
    get_context,
    send_llm_a_prompt,
)
from AiBrowserAgent.brain.prompts import analyzepdf_prompt
from AiBrowserAgent.brain.actions.open import (
    open_website,
    youtube_search,
    form_filler

)
from AiBrowserAgent.brain.actions.eventcalendar import schedule_event

def take_action(action_plan):
    print("=" * 50)
    print("RAW LLM OUTPUT:")
    print(action_plan)
    print("=" * 50)
    action_plan = (
    action_plan
    .replace("```json", "")
    .replace("```", "")
    .strip())
    try:
        action= json.loads(action_plan)

    except json.JSONDecodeError:
        return "Sorry, I couldn't understand your request."

    action_type = action["action"]

    if action_type == "email":

        message_id = mail(
            action["to"],
            action["subject"],
            action["message"],
        )

        if message_id:
            return "Email sent successfully."

        return "Unable to send email."

    elif action_type=="ask_ai":
        response=send_llm_a_prompt(action["query"])
        return response
    
    elif action_type == "calendar":
        created_event = schedule_event(
            event_name=action["event_name"],
            start_time=action["start_time"],
            location=action.get("location", ""),
            end_time=action.get("end_time"),
        )

        if created_event:
            return "Event created successfully."

        return "Unable to create event."

    elif action_type == "answercontext":
        
        context = get_context(action["query"])
        print("Retrieved Context:")
        print(context)

        return send_llm_a_prompt(
            analyzepdf_prompt(
                context,
                action["query"],
            )
        )
    elif action_type == "open_website":
        result = open_website(
            url=action["url"],
        )

        if result:
            return f"Opened {action['url']} successfully."

        return "Unable to open the website."

    elif action_type == "youtube_search":
        result = youtube_search(
            query=action["query"],
        )

        if result:
            return f"Searched YouTube for '{action['query']}'."

        return "Unable to perform YouTube search."

    elif action_type=="form_filler":
        result= form_filler(
            url=action["url"]
        )
        if result:
                return "Google form filled."
        
        return "Unable to fill google form"


    elif action_type == "clarify":
        return action["question"]


    else:

        return "Unsupported action."
    
if __name__=="__main__":
    action_plan={
        "action":"answercontext",
        "query":"In the digital era of social media and mass communication what has become a valuable assest?"
    }
    output= take_action(json.dumps(action_plan))
    print(output)