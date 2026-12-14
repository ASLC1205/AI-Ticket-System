
from django.shortcuts import get_object_or_404
from django.db import transaction

from apps.customers.permissions import IsCustomer
from apps.agents.permissions import IsAgent
from apps.notifications.services import create_notification

from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Complaint, Ticket
from .serializers import ComplaintSerializer, TicketSerializer
from apps.tickets.sla_services import set_ticket_sla_deadlines
from django.utils import timezone


# Customer submits a complaint
class ComplaintCreateAPIView(generics.CreateAPIView):

    serializer_class = ComplaintSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):

        if request.user.role != 'CUSTOMER':
            return Response(
                {'error': 'Only customers can submit complaints.'},
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        serializer.save(customer=request.user)

        return Response(
            {
                'message': 'Complaint submitted successfully.',
                'complaint': serializer.data
            },
            status=status.HTTP_201_CREATED
        )


# Customer views own complaints
class CustomerComplaintListAPIView(generics.ListAPIView):

    serializer_class = ComplaintSerializer
    permission_classes = [IsAuthenticated, IsCustomer]

    def get_queryset(self):

        return Complaint.objects.filter(
            customer=self.request.user
        ).order_by('-created_at')


# Agent views new complaints
class AgentComplaintListAPIView(generics.ListAPIView):

    serializer_class = ComplaintSerializer
    permission_classes = [IsAuthenticated, IsAgent]

    def get_queryset(self):

        return Complaint.objects.filter(
            status='NEW'
        ).order_by('created_at')


# Agent generates a ticket from a complaint
class GenerateTicketAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, complaint_id):

        if request.user.role != 'AGENT':
            return Response(
                {'error': 'Only agents can generate tickets.'},
                status=status.HTTP_403_FORBIDDEN
            )

        with transaction.atomic():

            complaint = get_object_or_404(
                Complaint.objects.select_for_update(),
                pk=complaint_id
            )

            if complaint.status != 'NEW':
                return Response(
                    {
                        'error': 'A ticket has already been generated for this complaint.'
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

            ticket = Ticket.objects.create(
                complaint=complaint,
                assigned_agent=request.user
            )
            set_ticket_sla_deadlines(ticket)

            complaint.status = 'TICKET_CREATED'
            complaint.save(
                update_fields=['status', 'updated_at']
            )

            # Notify customer about ticket creation
            create_notification(
                recipient=complaint.customer,
                title="Ticket Created",
                message=(
                    f"Your complaint '{complaint.subject}' has been "
                    f"converted into ticket {ticket.ticket_id}."
                ),
                notification_type="TICKET_CREATED"
            )

        return Response(
            {
                'message': 'Ticket generated successfully.',
                'ticket': TicketSerializer(ticket).data
            },
            status=status.HTTP_201_CREATED
        )


# Agent views assigned tickets
class AgentTicketListAPIView(generics.ListAPIView):

    serializer_class = TicketSerializer
    permission_classes = [IsAuthenticated, IsAgent]

    def get_queryset(self):

        return Ticket.objects.filter(
            assigned_agent=self.request.user
        ).order_by('-created_at')


# Customer views own tickets
class CustomerTicketListAPIView(generics.ListAPIView):

    serializer_class = TicketSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        if self.request.user.role != 'CUSTOMER':
            return Ticket.objects.none()

        return Ticket.objects.filter(
            complaint__customer=self.request.user
        ).order_by('-created_at')


# Agent updates ticket status

class TicketStatusUpdateAPIView(APIView):

    permission_classes = [IsAuthenticated, IsAgent]

    def patch(self, request, ticket_id):

        ticket = get_object_or_404(
            Ticket,
            pk=ticket_id,
            assigned_agent=request.user
        )

        new_status = request.data.get('status')

        allowed_statuses = [
            'OPEN',
            'IN_PROGRESS',
            'RESOLVED',
            'CLOSED'
        ]

        if new_status not in allowed_statuses:
            return Response(
                {'error': 'Invalid ticket status.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        ticket.status = new_status

        # Record the first resolution timestamp
        if new_status == 'RESOLVED' and ticket.resolved_at is None:
            ticket.resolved_at = timezone.now()

        # Clear resolution timestamp if reopened
        elif new_status in ['OPEN', 'IN_PROGRESS']:
            ticket.resolved_at = None

        ticket.save(
            update_fields=[
                'status',
                'resolved_at',
                'updated_at'
            ]
        )

        # Notify customer about ticket status update
        notification_type = (
            'TICKET_RESOLVED'
            if new_status == 'RESOLVED'
            else 'TICKET_UPDATED'
        )

        create_notification(
            recipient=ticket.complaint.customer,
            title="Ticket Status Updated",
            message=(
                f"Your ticket {ticket.ticket_id} "
                f"status is now {new_status}."
            ),
            notification_type=notification_type
        )

        return Response(
            {
                'message': 'Ticket status updated successfully.',
                'ticket': TicketSerializer(ticket).data
            },
            status=status.HTTP_200_OK
        )
