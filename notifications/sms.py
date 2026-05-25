from .notification import Notification

class SMSNotification(Notification):

    def send(self,message:str):
        return f"SMS sent: {message}"