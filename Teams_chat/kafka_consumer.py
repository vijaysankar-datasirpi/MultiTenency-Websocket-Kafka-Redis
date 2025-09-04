import asyncio
import json
from aiokafka import AIOKafkaConsumer
from channels.layers import get_channel_layer
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Teams_chat.settings")
django.setup()

async def consume():
    consumer = AIOKafkaConsumer(
        "private-messages",
        bootstrap_servers="localhost:9092",
        group_id="chat-consumers"
    )
    await consumer.start()
    channel_layer = get_channel_layer()

    try:
        async for msg in consumer:
            data = json.loads(msg.value.decode())
            receiver_group = data["receiver"]

            await channel_layer.group_send(
                receiver_group,
                {"type": "chat_message", "message": json.dumps(data)}
            )
    finally:
        await consumer.stop()

if __name__ == "__main__":
    asyncio.run(consume())