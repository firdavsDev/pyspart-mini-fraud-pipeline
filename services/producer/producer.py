import json
import random
import time

from faker import Faker
from kafka import KafkaProducer

fake = Faker()

KAFKA_BROKER = "kafka:9092"
TOPIC = "transactions"

producer = KafkaProducer(
    bootstrap_servers=KAFKA_BROKER,
    value_serializer=lambda v: json.dumps(v).encode("utf-8"),
)


def generate_transaction():
    return {
        "user_id": random.randint(1, 5000),
        "amount": round(random.uniform(5, 2000), 2),
        "country": fake.country_code(),
        "card_type": random.choice(["VISA", "MASTERCARD", "UNIONPAY"]),
        "ts": int(time.time()),
    }


print(f"[producer] sending events to {TOPIC} ...")

while True:
    event = generate_transaction()
    producer.send(TOPIC, event)
    print("sent:", event)
    time.sleep(0.5)  # har 0.5 sekunda bitta event
