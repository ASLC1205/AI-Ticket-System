from django.urls import path

from .views import (
    TicketStatisticsAPIView,
    AgentPerformanceAPIView,
    CategoryStatisticsAPIView,
    MonthlyTicketStatisticsAPIView,
)

urlpatterns = [
    path(
        'tickets/',
        TicketStatisticsAPIView.as_view(),
        name='ticket-statistics'
    ),

    path(
        'agents/',
        AgentPerformanceAPIView.as_view(),
        name='agent-performance'
    ),

    path(
        'categories/',
        CategoryStatisticsAPIView.as_view(),
        name='category-statistics'
    ),

    path(
        'monthly/',
        MonthlyTicketStatisticsAPIView.as_view(),
        name='monthly-ticket-statistics'
    ),
]