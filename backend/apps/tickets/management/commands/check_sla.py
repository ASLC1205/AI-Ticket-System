
from django.core.management.base import BaseCommand

from apps.tickets.sla_services import (
    check_sla_breaches,
    check_sla_warnings,
)


class Command(BaseCommand):
    help = "Check ticket SLA warnings and breaches"

    def handle(self, *args, **options):
        check_sla_warnings()
        check_sla_breaches()

        self.stdout.write(
            self.style.SUCCESS(
                "SLA warnings and breach checks completed successfully."
            )
        )
