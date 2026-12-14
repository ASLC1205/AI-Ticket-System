from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from .models import AuditLog
from .serializers import AuditLogSerializer



class AuditLogListAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        if request.user.role != 'ADMIN':
            return Response(
                {'error': 'Only administrators can view audit logs.'},
                status=status.HTTP_403_FORBIDDEN
            )

        logs = AuditLog.objects.all()

        serializer = AuditLogSerializer(
            logs,
            many=True
        )

        return Response(serializer.data)