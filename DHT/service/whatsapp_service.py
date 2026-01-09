from twilio.rest import Client
from django.conf import settings


def send_whatsapp_alert(message_text):
    client = Client(
        settings.TWILIO_ACCOUNT_SID,
        settings.TWILIO_AUTH_TOKEN
    )

    message = client.messages.create(
        from_=settings.TWILIO_WHATSAPP_FROM,
        to=settings.TWILIO_WHATSAPP_TO,
        body=message_text
    )

    return message.sid
