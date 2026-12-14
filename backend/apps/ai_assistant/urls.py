
from django.urls import path
from .views import (
    AIChatAPIView,
    AITicketClassificationAPIView,
    AISolutionAPIView,
    AIAgentReplyAPIView
)

urlpatterns = [
    path('chat/', AIChatAPIView.as_view(), name='ai-chat'),

    path(
        'classify-ticket/',
        AITicketClassificationAPIView.as_view(),
        name='ai-classify-ticket'
    ),

    path(
        'suggest-solutions/',
        AISolutionAPIView.as_view(),
        name='ai-suggest-solutions'
    ),

    path(
        'agent-reply/',
        AIAgentReplyAPIView.as_view(),
        name='ai-agent-reply'
    ),
]
