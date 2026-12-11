from django.urls import path
from .views import (
    ComplaintCreateAPIView,
    CustomerComplaintListAPIView,
    AgentComplaintListAPIView,
    GenerateTicketAPIView,
    AgentTicketListAPIView,
    CustomerTicketListAPIView,
    TicketStatusUpdateAPIView,
)

urlpatterns = [
    path('complaints/create/', ComplaintCreateAPIView.as_view()),
    path('complaints/my/', CustomerComplaintListAPIView.as_view()),
    path('complaints/new/', AgentComplaintListAPIView.as_view()),
    path(
        'complaints/<int:complaint_id>/generate-ticket/',
        GenerateTicketAPIView.as_view()
    ),
    path('agent/my-tickets/', AgentTicketListAPIView.as_view()),
    path('my-tickets/', CustomerTicketListAPIView.as_view()),
    path(
    '<int:ticket_id>/status/',
    TicketStatusUpdateAPIView.as_view(),
    name='ticket-status-update'
),
]