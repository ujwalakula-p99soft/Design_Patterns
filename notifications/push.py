from .notification import Notification

class PushNotification(Notification):

    def send(self,message:str):
        return f"Push sent: {message}"