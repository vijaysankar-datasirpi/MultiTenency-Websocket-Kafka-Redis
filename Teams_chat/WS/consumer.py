import json
from channels.generic.websocket import AsyncWebsocketConsumer
from aiokafka import AIOKafkaProducer
import asyncio

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.user_id = self.scope['url_route']['kwargs']['user_id']
        host = dict(self.scope["headers"]).get(b"host", b"").decode()
        self.tenant = host.split(".")[0]
        self.group_name = f"{self.tenant}-{self.user_id}"

        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()

        loop = asyncio.get_event_loop()
        self.producer = AIOKafkaProducer(
            loop=loop, bootstrap_servers='localhost:9092'
        )
        await self.producer.start()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.group_name, self.channel_name)
        await self.producer.stop()

    async def receive(self, text_data):
        data = json.loads(text_data)
        message = {
            "tenant": self.tenant,
            "sender": f"{self.tenant}-{self.user_id}",
            "receiver": f"{self.tenant}-{data['receiver']}",
            "content": data['content'],
        }
        await self.producer.send_and_wait("private-messages", json.dumps(message).encode())

    async def chat_message(self, event):
        """Called when message comes from Redis group"""
        await self.send(text_data=event["message"])
