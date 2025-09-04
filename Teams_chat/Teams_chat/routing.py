from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
import WS.routing

websocket_urlpatterns = [
    *WS.routing.websocket_urlpatterns,
]