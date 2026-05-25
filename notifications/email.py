from .notification import Notification

class EmailNotification(Notification):

    def send(self,message:str):
        return f"Email sent: {message}"