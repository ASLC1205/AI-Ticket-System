from django.urls import path

from .views import (
    ConversationCreateAPIView,
    ConversationListAPIView,
    MessageListCreateAPIView,
    AttachmentListCreateAPIView,
    AttachmentDownloadAPIView,
)

urlpatterns = [
    path(
        'create/<int:ticket_id>/',
        ConversationCreateAPIView.as_view(),
        name='conversation-create'
    ),
    path(
        'my/',
        ConversationListAPIView.as_view(),
        name='conversation-list'
    ),
    path(
        '<int:conversation_id>/messages/',
        MessageListCreateAPIView.as_view(),
        name='message-list-create'
    ),
    path(
        '<int:conversation_id>/messages/<int:message_id>/attachments/',
        AttachmentListCreateAPIView.as_view(),
        name='attachment-list-create'
    ),
    path(
    'attachments/<int:attachment_id>/download/',
    AttachmentDownloadAPIView.as_view(),
    name='attachment-download'
),

]