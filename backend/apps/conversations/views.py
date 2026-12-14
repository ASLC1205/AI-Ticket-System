
from pathlib import Path

from django.db.models import Q
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404
from django.utils import timezone

from rest_framework import generics
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.tickets.models import Ticket

from .models import Conversation, Message, Attachment
from .serializers import (
    ConversationSerializer,
    MessageSerializer,
    AttachmentSerializer,
)


# 1. Create Conversation
class ConversationCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, ticket_id):
        ticket = get_object_or_404(Ticket, pk=ticket_id)

        if (
            request.user != ticket.complaint.customer
            and request.user != ticket.assigned_agent
        ):
            return Response(
                {
                    'error': 'You are not authorized to create this conversation.'
                },
                status=403
            )

        conversation, created = Conversation.objects.get_or_create(
            ticket=ticket,
            defaults={
                'customer': ticket.complaint.customer,
                'agent': ticket.assigned_agent
            }
        )

        return Response(
            {
                'message': (
                    'Conversation created successfully.'
                    if created
                    else 'Conversation already exists.'
                ),
                'conversation': ConversationSerializer(
                    conversation
                ).data
            },
            status=201 if created else 200
        )


# 2. List Conversations
class ConversationListAPIView(generics.ListAPIView):
    serializer_class = ConversationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Conversation.objects.filter(
            Q(customer=self.request.user)
            | Q(agent=self.request.user)
        ).order_by('-created_at')


# 3. List and Create Messages
class MessageListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, conversation_id):
        conversation = get_object_or_404(
            Conversation,
            pk=conversation_id
        )

        if request.user not in [
            conversation.customer,
            conversation.agent
        ]:
            return Response(
                {'error': 'You are not authorized.'},
                status=403
            )

        messages = Message.objects.filter(
            conversation=conversation
        ).order_by('created_at')

        serializer = MessageSerializer(
            messages,
            many=True
        )

        return Response(serializer.data, status=200)

    def post(self, request, conversation_id):
        conversation = get_object_or_404(
            Conversation,
            pk=conversation_id
        )

        if request.user not in [
            conversation.customer,
            conversation.agent
        ]:
            return Response(
                {'error': 'You are not authorized.'},
                status=403
            )

        serializer = MessageSerializer(data=request.data)

        if serializer.is_valid():
            message = serializer.save(
                conversation=conversation,
                sender=request.user
            )

            # Record the first response from the agent
            if request.user == conversation.agent:
                Ticket.objects.filter(
                    pk=conversation.ticket_id,
                    first_response_at__isnull=True
                ).update(
                    first_response_at=timezone.now()
                )

            return Response(
                serializer.data,
                status=201
            )

        return Response(
            serializer.errors,
            status=400
        )


# 4. List and Upload Attachments
class AttachmentListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_conversation(self, conversation_id):
        conversation = get_object_or_404(
            Conversation,
            pk=conversation_id
        )

        if self.request.user not in [
            conversation.customer,
            conversation.agent
        ]:
            return None

        return conversation

    def get(self, request, conversation_id, message_id):
        conversation = self.get_conversation(
            conversation_id
        )

        if conversation is None:
            return Response(
                {'error': 'You are not authorized.'},
                status=403
            )

        message = get_object_or_404(
            Message,
            pk=message_id,
            conversation=conversation
        )

        attachments = Attachment.objects.filter(
            message=message
        )

        serializer = AttachmentSerializer(
            attachments,
            many=True
        )

        return Response(
            serializer.data,
            status=200
        )

    def post(self, request, conversation_id, message_id):
        conversation = self.get_conversation(
            conversation_id
        )

        if conversation is None:
            return Response(
                {'error': 'You are not authorized.'},
                status=403
            )

        message = get_object_or_404(
            Message,
            pk=message_id,
            conversation=conversation
        )

        serializer = AttachmentSerializer(
            data=request.data
        )

        if serializer.is_valid():
            serializer.save(
                message=message,
                uploaded_by=request.user
            )

            return Response(
                serializer.data,
                status=201
            )

        return Response(
            serializer.errors,
            status=400
        )


# 5. Secure Attachment Download
class AttachmentDownloadAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, attachment_id):
        attachment = get_object_or_404(
            Attachment.objects.select_related(
                'message__conversation'
            ),
            pk=attachment_id
        )

        conversation = attachment.message.conversation

        if request.user.pk not in (
            conversation.customer_id,
            conversation.agent_id
        ):
            raise PermissionDenied(
                'You are not authorized to download this attachment.'
            )

        try:
            file = attachment.file.open('rb')
        except (FileNotFoundError, OSError):
            raise Http404('File not found.')

        return FileResponse(
            file,
            as_attachment=True,
            filename=Path(
                attachment.file.name
            ).name
        )
