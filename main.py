from fastapi import FastAPI
from core.logger import SingletonLogger
from notifications.factory import NotificationFactory
from users.builder import UserBuilder
from adapters.weather_adapter import WeatherAdapter
from decorators.auth_decorator import require_auth
from payment.credit_card import CreditCardPayment
from payment.upi import UPIPayment
from payment.paypal import PaypalPayment
from payment.payment_context import PaymentContext

from observer.event_manager import EventManager
from observer.email_subscriber import EmailSubscriber
from observer.sms_subscriber import SMSSubscriber

app=FastAPI()

logger=SingletonLogger.get_instance()


@app.get("/")
def home():

    logger.info("Home API called")

    return {
        "message":"Design Patterns API"
    }


@app.post("/send/{notification_type}")
def send_notification(
    notification_type:str,
    message:str
):

    logger.info(
        f"{notification_type} notification requested"
    )

    service=NotificationFactory.create(
        notification_type
    )

    result=service.send(message)

    return {
        "result":result
    }


@app.post("/user")
def create_user():

    logger.info(
        "Creating user with Builder pattern"
    )

    user=(
        UserBuilder()
        .set_name("Ujwal")
        .set_email("ujwal@gmail.com")
        .set_phone("987654321")
        .build()
    )

    return user

@app.get("/weather")
def weather():

    service=WeatherAdapter()

    return service.get_weather()


@app.get("/secure-data")
@require_auth
def secure_data(token:str):

    return {
        "message":"Sensitive data"
    }


@app.post("/pay/{payment_type}")
def pay(
    payment_type:str,
    amount:float
):

    strategy_map={

        "card":CreditCardPayment(),
        "upi":UPIPayment(),
        "paypal":PaypalPayment()
    }

    strategy=strategy_map.get(
        payment_type
    )

    if not strategy:

        return {
            "error":"Invalid payment type"
        }

    payment=PaymentContext(
        strategy
    )

    result=payment.execute_payment(
        amount
    )

    return {
        "message":result
    }


@app.post("/event")
def create_event():

    manager=EventManager()

    manager.subscribe(
        EmailSubscriber()
    )

    manager.subscribe(
        SMSSubscriber()
    )

    manager.notify(
        "New Order Created"
    )

    return {
        "message":
        "Subscribers notified"
    }