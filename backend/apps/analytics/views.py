
from django.db.models import Count
from django.db.models.functions import TruncMonth
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from apps.tickets.models import Ticket
from rest_framework.permissions import BasePermission
class IsAdminRole(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.role == 'ADMIN'
        )


class TicketStatisticsAPIView(APIView):

    permission_classes = [IsAuthenticated, IsAdminRole]
    def get(self, request):

        total_tickets = Ticket.objects.count()

        open_tickets = Ticket.objects.filter(
            status='OPEN'
        ).count()

        in_progress_tickets = Ticket.objects.filter(
            status='IN_PROGRESS'
        ).count()

        resolved_tickets = Ticket.objects.filter(
            status='RESOLVED'
        ).count()

        closed_tickets = Ticket.objects.filter(
            status='CLOSED'
        ).count()

        return Response({
            'total_tickets': total_tickets,
            'open_tickets': open_tickets,
            'in_progress_tickets': in_progress_tickets,
            'resolved_tickets': resolved_tickets,
            'closed_tickets': closed_tickets
        })

from apps.accounts.models import User


class AgentPerformanceAPIView(APIView):

    permission_classes = [IsAuthenticated, IsAdminRole]
    def get(self, request):

        agents = User.objects.filter(role='AGENT')

        performance = []

        for agent in agents:

            total_assigned = Ticket.objects.filter(
                assigned_agent=agent
            ).count()

            total_resolved = Ticket.objects.filter(
                assigned_agent=agent,
                status='RESOLVED'
            ).count()

            performance.append({
                'agent_id': agent.id,
                'agent_name': agent.username,
                'total_assigned': total_assigned,
                'total_resolved': total_resolved
            })

        return Response({
            'agent_performance': performance
        })
class CategoryStatisticsAPIView(APIView):

    permission_classes = [IsAuthenticated, IsAdminRole]

    def get(self, request):

        category_statistics = (
            Ticket.objects
            .values('complaint__category__name')
            .annotate(total_tickets=Count('id'))
            .order_by('-total_tickets')
        )

        return Response({
            'category_statistics': list(category_statistics)
        })
class MonthlyTicketStatisticsAPIView(APIView):

    permission_classes = [IsAuthenticated, IsAdminRole]

    def get(self, request):

        monthly_statistics = (
            Ticket.objects
            .annotate(month=TruncMonth('created_at'))
            .values('month')
            .annotate(total_tickets=Count('id'))
            .order_by('month')
        )

        return Response({
            'monthly_statistics': list(monthly_statistics)
        })