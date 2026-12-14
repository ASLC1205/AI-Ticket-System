from rest_framework import serializers


class AIChatSerializer(serializers.Serializer):
    prompt = serializers.CharField(
        required=True,
        max_length=2000,
        trim_whitespace=True
    )

    def validate_prompt(self, value):
        if not value.strip():
            raise serializers.ValidationError(
                "Please enter a question."
            )

        return value

class TicketClassificationSerializer(serializers.Serializer):
    complaint = serializers.CharField(
        required=True,
        max_length=2000,
        trim_whitespace=True
    )

    def validate_complaint(self, value):
        if not value.strip():
            raise serializers.ValidationError(
                "Please enter a complaint."
            )
        return value

class AISolutionSerializer(serializers.Serializer):
    complaint = serializers.CharField(
        required=True,
        max_length=2000,
        trim_whitespace=True
    )

    def validate_complaint(self, value):
        if not value.strip():
            raise serializers.ValidationError(
                "Please enter a complaint."
            )
        return value

class AIAgentReplySerializer(serializers.Serializer):
    complaint = serializers.CharField(
        required=True,
        max_length=2000,
        trim_whitespace=True
    )

    def validate_complaint(self, value):
        if not value.strip():
            raise serializers.ValidationError(
                "Please enter a complaint."
            )
        return value


