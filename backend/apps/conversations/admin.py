from django.contrib import admin
from .models import Conversation, Message, Attachment


@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display = ('id', 'ticket', 'customer', 'agent', 'created_at')
    search_fields = ('ticket__ticket_id', 'customer__username', 'agent__username')


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('id', 'conversation', 'sender', 'created_at')
    search_fields = ('sender__username', 'message')


@admin.register(Attachment)
class AttachmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'message', 'uploaded_by', 'uploaded_at')