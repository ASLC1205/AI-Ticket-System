from rest_framework import serializers
from .models import Complaint, Ticket
from apps.accounts.models import User
from apps.categories.models import Category


class ComplaintSerializer(serializers.ModelSerializer):

    customer_name = serializers.CharField(
        source='customer.username',
        read_only=True
    )

    category_name = serializers.CharField(
        source='category.name',
        read_only=True
    )
    def validate_category(self, value):
        if not value.is_active:
            raise serializers.ValidationError(
            "This category is currently inactive."
           )
        return value

    class Meta:
        model = Complaint
        fields = [
            'id',
            'customer',
            'customer_name',
            'subject',
            'description',
            'category',
            'category_name',
            'status',
            'created_at'
        ]

        read_only_fields = [
            'id',
            'customer',
            'customer_name',
            'category_name',
            'status',
            'created_at'
        ]

class TicketSerializer(serializers.ModelSerializer):

    complaint_subject = serializers.CharField(
        source='complaint.subject',
        read_only=True
    )

    customer_name = serializers.CharField(
        source='complaint.customer.username',
        read_only=True
    )

    agent_name = serializers.CharField(
        source='assigned_agent.username',
        read_only=True
    )

    class Meta:
        model = Ticket
        fields = [
            'id',
            'ticket_id',
            'complaint',
            'complaint_subject',
            'customer_name',
            'assigned_agent',
            'agent_name',
            'status',
            'created_at'
        ]

        read_only_fields = [
            'id',
            'ticket_id',
            'complaint_subject',
            'customer_name',
            'agent_name',
            'status',
            'created_at'
        ]