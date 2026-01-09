import os
from django.core.mail import send_mail
from django.conf import settings
from django.conf import settings
from twilio.rest import Client
import requests

def send_whatsapp_alert(message):
    """
    Envoie un message WhatsApp via Twilio.
    """
    account_sid = getattr(settings, 'TWILIO_ACCOUNT_SID', None)
    auth_token = getattr(settings, 'TWILIO_AUTH_TOKEN', None)
    from_number = getattr(settings, 'TWILIO_WHATSAPP_NUMBER', None)
    to_number = getattr(settings, 'WHATSAPP_TO_NUMBER', None)

    if not all([account_sid, auth_token, from_number, to_number]):
        print("⚠️ Twilio (WhatsApp) non configuré correctement.")
        return

    try:
        client = Client(account_sid, auth_token)
        
        msg = client.messages.create(
            from_=from_number,
            body=message,
            to=to_number
        )
        print(f"✅ WhatsApp envoyé : {msg.sid}")
    except Exception as e:
        print(f"❌ Erreur envoi WhatsApp : {e}")

def send_telegram_message(message):
    """
    Envoie un message sur Telegram via le bot configuré.
    """
    token = settings.TELEGRAM_BOT_TOKEN
    chat_id = settings.TELEGRAM_CHAT_ID
    
    if not token or not chat_id:
        print("⚠️ Telegram non configuré (TOKEN ou CHAT_ID manquant)")
        return

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message
    }
    
    try:
        requests.post(url, json=payload)
    except Exception as e:
        print(f"❌ Erreur envoi Telegram: {e}")

def send_email_alert(subject, message):
    """
    Envoie un email d'alerte.
    """
    if not settings.EMAIL_HOST_USER:
        print("⚠️ Email non configuré")
        return

    try:
        send_mail(
            subject,
            message,
            settings.EMAIL_HOST_USER,
            [settings.ADMIN_EMAIL], # Email de l'admin à configurer
            fail_silently=False,
        )
    except Exception as e:
        print(f"❌ Erreur envoi Email: {e}")
