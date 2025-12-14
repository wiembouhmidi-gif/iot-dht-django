from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import DHTData
import requests
from django.conf import settings
from django.core.mail import send_mail

@receiver(post_save, sender=DHTData)
def send_notifications(sender, instance, created, **kwargs):
    if created:
        # Message à envoyer
        message = f"🌡️ Nouvelle mesure DHT :\nTempérature : {instance.temperature}°C\nHumidité : {instance.humidity}%"

        # --- Envoi Telegram ---
        telegram_url = f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}/sendMessage"
        params = {"chat_id": settings.TELEGRAM_CHAT_ID, "text": message}
        try:
            requests.get(telegram_url, params=params)
        except Exception as e:
            print("Erreur Telegram :", e)

        # --- Envoi Email ---
        try:
            send_mail(
                subject="Nouvelle donnée DHT reçue",
                message=message,
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[settings.EMAIL_HOST_USER],
                fail_silently=False,
            )
        except Exception as e:
            print("Erreur Email :", e)
