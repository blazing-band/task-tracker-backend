"""Entrypoint for kafka consumer"""

from backend.celery_app import create_celery
from backend.kafka import KafkaConsumer
from backend.settings import load_settings

if __name__ == "__main__":
    settings = load_settings()
    celery = create_celery(settings)
    celery.set_current()
    consumer = KafkaConsumer(settings)
    consumer.consume()
