import uuid
from apps.categories.models import Category

from django.db import models
from django.conf import settings
from django.utils import timezone


class Complaint(models.Model):

    STATUS_CHOICES = [
        ('NEW', 'New'),
        ('TICKET_CREATED', 'Ticket Created'),
    ]

    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='complaints'
    )

    subject = models.CharField(max_length=255)

    description = models.TextField()

  
    category = models.ForeignKey(
    Category,
    on_delete=models.PROTECT,
    related_name='complaints'
)

    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='NEW'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.subject


class Ticket(models.Model):

    STATUS_CHOICES = [
        ('OPEN', 'Open'),
        ('IN_PROGRESS', 'In Progress'),
        ('RESOLVED', 'Resolved'),
        ('CLOSED', 'Closed'),
    ]

    complaint = models.OneToOneField(
        Complaint,
        on_delete=models.CASCADE,
        related_name='ticket'
    )

    ticket_id = models.CharField(
        max_length=30,
        unique=True,
        blank=True
    )

    assigned_agent = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='assigned_tickets'
    )

    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='OPEN'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):

        if not self.ticket_id:
            category_name = self.complaint.category.name

            category_part = ''.join(
                char for char in category_name.upper()
                if char.isalnum() or char.isspace()
            ).split()[0][:4]

            date_part = timezone.now().strftime('%Y%m%d')
            unique_part = uuid.uuid4().hex[:8].upper()

            self.ticket_id = (
                f"TKT-{category_part}-{date_part}-{unique_part}"
            )

        super().save(*args, **kwargs)