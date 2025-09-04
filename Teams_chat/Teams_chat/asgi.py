import os
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
import Teams_chat.routing

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Teams_chat.settings")

application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "websocket": AuthMiddlewareStack(
        URLRouter(
            Teams_chat.routing.websocket_urlpatterns
        )
    ),
})