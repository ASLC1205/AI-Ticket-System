from rest_framework import serializers

from .models import Conversation, Message, Attachment


class ConversationSerializer(serializers.ModelSerializer):

    ticket_id = serializers.CharField(
        source='ticket.ticket_id',
        read_only=True
    )

    customer_name = serializers.CharField(
        source='customer.username',
        read_only=True
    )

    agent_name = serializers.CharField(
        source='agent.username',
        read_only=True
    )

    class Meta:
        model = Conversation
        fields = [
            'id',
            'ticket',
            'ticket_id',
            'customer',
            'customer_name',
            'agent',
            'agent_name',
            'created_at',
            'updated_at'
        ]

        read_only_fields = fields


class MessageSerializer(serializers.ModelSerializer):

    sender_name = serializers.CharField(
        source='sender.username',
        read_only=True
    )

    class Meta:
        model = Message
        fields = [
            'id',
            'conversation',
            'sender',
            'sender_name',
            'message',
            'created_at',
            'updated_at'
        ]

        read_only_fields = [
            'id',
            'conversation',
            'sender',
            'sender_name',
            'created_at',
            'updated_at'
        ]
class AttachmentSerializer(serializers.ModelSerializer):
    uploaded_by_name = serializers.CharField(
        source='uploaded_by.username',
        read_only=True
    )

    class Meta:
        model = Attachment
        fields = [
            'id',
            'message',
            'uploaded_by',
            'uploaded_by_name',
            'file',
            'uploaded_at'
        ]
        read_only_fields = [
            'id',
            'message',
            'uploaded_by',
            'uploaded_by_name',
            'uploaded_at'
        ]