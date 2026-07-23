from AiBrowserAgent.brain.dependencies import *
import base64
from pathlib import Path
from email.message import EmailMessage

def mail(to, subject, textmessage):

    SCOPES = ["https://www.googleapis.com/auth/gmail.send"]

    token_path = Path(__file__).parent / "token.json"

    creds = Credentials.from_authorized_user_file(
        str(token_path),
        SCOPES
    )

    service = build("gmail", "v1", credentials=creds)

    message = EmailMessage()
    message["To"] = to
    message["Subject"] = subject
    message.set_content(textmessage)

    encoded_message = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode()

    send_message = (
        service.users()
        .messages()
        .send(
            userId="me",
            body={"raw": encoded_message},
        )
        .execute()
    )

    return send_message["id"]