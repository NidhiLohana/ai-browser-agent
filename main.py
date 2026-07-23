from AiBrowserAgent.brain.embeddings import get_context, send_llm_a_prompt
from AiBrowserAgent.brain.prompts import prompt
from AiBrowserAgent.brain.action import take_action
from AiBrowserAgent.backend.database import get_messages
from AiBrowserAgent.brain.actions.browser_agent import close_agent
import atexit

atexit.register(close_agent)


def format_conversation(messages):

    if not messages:
        return "No previous conversation."

    conversation = []

    for message in messages:

        role = message["role"].capitalize()
        content = message["content"]

        conversation.append(f"{role}: {content}")

    return "\n".join(conversation)


def assistant_reply(user_message, chat_id):

    context = get_context(user_message)

    messages = get_messages(chat_id)

    conversation = format_conversation(messages)

    action_plan = send_llm_a_prompt(
        prompt(
            context=context,
            question=user_message,
            conversation=conversation
        )
    )

    return take_action(action_plan)