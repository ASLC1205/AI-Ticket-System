from django.shortcuts import get_object_or_404

from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Notification
from .serializers import NotificationSerializer
from .permissions import IsNotificationRecipient


# List all notifications for the logged-in user
class NotificationListAPIView(generics.ListAPIView):
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(
            recipient=self.request.user
        )


# View a single notification
class NotificationDetailAPIView(generics.RetrieveAPIView):
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated, IsNotificationRecipient]

    def get_queryset(self):
        return Notification.objects.filter(
            recipient=self.request.user
        )


# Mark one notification as read
class MarkNotificationReadAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, notification_id):
        notification = get_object_or_404(
            Notification,
            id=notification_id,
            recipient=request.user
        )

        notification.is_read = True
        notification.save(update_fields=['is_read'])

        return Response(
            {
                'success': True,
                'message': 'Notification marked as read.'
            },
            status=status.HTTP_200_OK
        )


# Mark all notifications as read
class MarkAllNotificationsReadAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request):
        Notification.objects.filter(
            recipient=request.user,
            is_read=False
        ).update(is_read=True)

        return Response(
            {
                'success': True,
                'message': 'All notifications marked as read.'
            },
            status=status.HTTP_200_OK
        )