
from datetime import timedelta

from django.utils import timezone

from apps.notifications.services import create_notification
from apps.tickets.models import Ticket


RESPONSE_SLA_HOURS = 2
RESOLUTION_SLA_HOURS = 24


def set_ticket_sla_deadlines(ticket):
    """
    Set response and resolution deadlines for a ticket.
    """

    current_time = timezone.now()

    ticket.response_due_at = current_time + timedelta(
        hours=RESPONSE_SLA_HOURS
    )

    ticket.resolution_due_at = current_time + timedelta(
        hours=RESOLUTION_SLA_HOURS
    )

    ticket.save(
        update_fields=[
            'response_due_at',
            'resolution_due_at',
            'updated_at'
        ]
    )

    return ticket


def check_sla_breaches():
    """
    Detect SLA breaches and notify the customer.
    """

    current_time = timezone.now()

    # Check response SLA breaches
    overdue_responses = Ticket.objects.filter(
        first_response_at__isnull=True,
        response_due_at__lt=current_time,
        response_sla_breached=False
    ).select_related('complaint__customer')

    for ticket in overdue_responses:

        updated = Ticket.objects.filter(
            id=ticket.id,
            response_sla_breached=False
        ).update(response_sla_breached=True)

        if updated:
            create_notification(
                recipient=ticket.complaint.customer,
                title="Response SLA Breached",
                message=(
                    f"The first response deadline for ticket "
                    f"{ticket.ticket_id} has been exceeded."
                ),
                notification_type="SLA_BREACHED"
            )

    # Check resolution SLA breaches
    overdue_resolutions = Ticket.objects.filter(
        resolved_at__isnull=True,
        resolution_due_at__lt=current_time,
        resolution_sla_breached=False
    ).select_related('complaint__customer')

    for ticket in overdue_resolutions:

        updated = Ticket.objects.filter(
            id=ticket.id,
            resolution_sla_breached=False
        ).update(resolution_sla_breached=True)

        if updated:
            create_notification(
                recipient=ticket.complaint.customer,
                title="Resolution SLA Breached",
                message=(
                    f"The resolution deadline for ticket "
                    f"{ticket.ticket_id} has been exceeded."
                ),
                notification_type="SLA_BREACHED"
            )


def check_sla_warnings():
    """
    Notify customers before SLA deadlines expire.
    """

    current_time = timezone.now()

    # Response deadline warning: 30 minutes remaining
    response_tickets = Ticket.objects.filter(
        first_response_at__isnull=True,
        response_due_at__gt=current_time,
        response_due_at__lte=current_time + timedelta(minutes=30),
        response_sla_breached=False
    ).select_related('complaint__customer')

    for ticket in response_tickets:

        already_notified = ticket.complaint.customer.notifications.filter(
            notification_type="SLA_WARNING",
            message__contains=ticket.ticket_id
        ).exists()

        if not already_notified:
            create_notification(
                recipient=ticket.complaint.customer,
                title="Response SLA Warning",
                message=(
                    f"The response deadline for ticket "
                    f"{ticket.ticket_id} is approaching."
                ),
                notification_type="SLA_WARNING"
            )

    # Resolution deadline warning: 2 hours remaining
    resolution_tickets = Ticket.objects.filter(
        resolved_at__isnull=True,
        resolution_due_at__gt=current_time,
        resolution_due_at__lte=current_time + timedelta(hours=2),
        resolution_sla_breached=False
    ).select_related('complaint__customer')

    for ticket in resolution_tickets:

        already_notified = ticket.complaint.customer.notifications.filter(
            notification_type="SLA_WARNING",
            message__contains=ticket.ticket_id
        ).exists()

        if not already_notified:
            create_notification(
                recipient=ticket.complaint.customer,
                title="Resolution SLA Warning",
                message=(
                    f"The resolution deadline for ticket "
                    f"{ticket.ticket_id} is approaching."
                ),
                notification_type="SLA_WARNING"
            )
