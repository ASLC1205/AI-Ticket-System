from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404

from apps.accounts.models import User
from .serializers import AgentSerializer
from .permissions import IsAdmin, IsAgent
from .serializers import AgentSerializer, AgentCreateSerializer


# Admin creates an agent
class AgentCreateAPIView(generics.CreateAPIView):

    serializer_class = AgentCreateSerializer
    permission_classes = [IsAuthenticated, IsAdmin]


# Admin views all agents
class AgentListAPIView(generics.ListAPIView):

    serializer_class = AgentSerializer
    permission_classes = [IsAuthenticated, IsAdmin]

    def get_queryset(self):
        queryset = User.objects.filter(role='AGENT')

        search = self.request.query_params.get('q')

        if search:
            queryset = queryset.filter(username__icontains=search) | queryset.filter(email__icontains=search)

        return queryset.order_by('-date_joined')


# Admin views one agent
class AgentDetailAPIView(generics.RetrieveAPIView):

    serializer_class = AgentSerializer
    permission_classes = [IsAuthenticated, IsAdmin]

    def get_queryset(self):
        return User.objects.filter(role='AGENT')


# Admin activates or deactivates agent
class AgentStatusAPIView(APIView):

    permission_classes = [IsAuthenticated, IsAdmin]

    def patch(self, request, pk):

        agent = get_object_or_404(
            User,
            pk=pk,
            role='AGENT'
        )

        is_active = request.data.get('is_active')

        if not isinstance(is_active, bool):
            return Response(
                {'error': 'is_active must be true or false.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        agent.is_active = is_active
        agent.save(update_fields=['is_active'])

        return Response({
            'message': 'Agent account status updated.',
            'agent_id': agent.id,
            'is_active': agent.is_active
        })


# Agent views own profile
class AgentProfileAPIView(generics.RetrieveAPIView):

    serializer_class = AgentSerializer
    permission_classes = [IsAuthenticated, IsAgent]

    def get_object(self):
        return self.request.user