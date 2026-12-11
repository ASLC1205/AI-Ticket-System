from django.urls import path

from .views import (
    AgentCreateAPIView,
    AgentListAPIView,
    AgentDetailAPIView,
    AgentStatusAPIView,
    AgentProfileAPIView
)

urlpatterns = [
    path('create/', AgentCreateAPIView.as_view()),
    path('admin/', AgentListAPIView.as_view()),
    path('admin/<int:pk>/', AgentDetailAPIView.as_view()),
    path('admin/<int:pk>/status/', AgentStatusAPIView.as_view()),
    path('profile/', AgentProfileAPIView.as_view()),
]