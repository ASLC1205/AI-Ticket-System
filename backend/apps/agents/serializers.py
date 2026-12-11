from rest_framework import serializers
from apps.accounts.models import User


class AgentCreateSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        min_length=8
    )

    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'phone',
            'password'
        ]

    def create(self, validated_data):
        password = validated_data.pop('password')

        agent = User(**validated_data)
        agent.role = 'AGENT'
        agent.set_password(password)
        agent.save()

        return agent


class AgentSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'phone',
            'role',
            'is_active',
            'date_joined'
        ]

        read_only_fields = [
            'id',
            'role',
            'is_active',
            'date_joined'
        ]