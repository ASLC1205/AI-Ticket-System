from .models import AuditLog


def create_audit_log(
    user,
    action,
    description,
    ip_address=None
):
    return AuditLog.objects.create(
        user=user,
        action=action,
        description=description,
        ip_address=ip_address
    )