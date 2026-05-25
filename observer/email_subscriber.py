from .observer import Observer


class EmailSubscriber(Observer):

    def update(self,message):

        print(
            f"Email Notification: {message}"
        )