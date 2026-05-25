from .observer import Observer


class SMSSubscriber(Observer):

    def update(self,message):

        print(
            f"SMS Notification: {message}"
        )