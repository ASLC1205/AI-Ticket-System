from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from apps.tickets.models import Ticket
from apps.audit_logs.services import create_audit_log

from .models import Feedback
from .serializers import FeedbackSerializer


class FeedbackCreateAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        if request.user.role != 'CUSTOMER':
            return Response(
                {'error': 'Only customers can submit feedback.'},
                status=status.HTTP_403_FORBIDDEN
            )

        ticket_id = request.data.get('ticket')

        try:
            ticket = Ticket.objects.get(
                pk=ticket_id,
                complaint__customer=request.user
            )
        except Ticket.DoesNotExist:
            return Response(
                {'error': 'Ticket not found.'},
                status=status.HTTP_404_NOT_FOUND
            )

        if ticket.status not in ['RESOLVED', 'CLOSED']:
            return Response(
                {'error': 'Feedback can only be submitted for resolved or closed tickets.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if Feedback.objects.filter(ticket=ticket).exists():
            return Response(
                {'error': 'Feedback has already been submitted for this ticket.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = FeedbackSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(ticket=ticket)

            create_audit_log(
                user=request.user,
                action='CREATE',
                description=f"Submitted feedback for ticket {ticket.ticket_id}",
                ip_address=request.META.get('REMOTE_ADDR')
            )

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class MyFeedbackListAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        if request.user.role != 'CUSTOMER':
            return Response(
                {'error': 'Only customers can view their feedback.'},
                status=status.HTTP_403_FORBIDDEN
            )

        feedback = Feedback.objects.filter(
            ticket__complaint__customer=request.user
        ).order_by('-created_at')

        serializer = FeedbackSerializer(
            feedback,
            many=True
        )

        return Response(serializer.data)