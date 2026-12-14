from rest_framework import serializers
from .models import Feedback


class FeedbackSerializer(serializers.ModelSerializer):

    ticket_number = serializers.CharField(
        source='ticket.ticket_id',
        read_only=True
    )

    class Meta:
        model = Feedback
        fields = [
            'id',
            'ticket',
            'ticket_number',
            'rating',
            'comment',
            'created_at'
        ]

        read_only_fields = [
            'id',
            'ticket_number',
            'created_at'
        ]