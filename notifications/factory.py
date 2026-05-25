from .email import EmailNotification
from .sms import SMSNotification
from .push import PushNotification

class NotificationFactory:

    @staticmethod
    def create(notification_type:str):

        if notification_type=="email":
            return EmailNotification()

        elif notification_type=="sms":
            return SMSNotification()

        elif notification_type=="push":
            return PushNotification()

        raise ValueError(
            "Invalid notification type"
        )