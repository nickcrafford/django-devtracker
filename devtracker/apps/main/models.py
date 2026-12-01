from decimal import Decimal


class Dashboard(object):
    def _invoice_total(self, **filters):
        from devtracker.apps.time_tracking.models import Invoice

        total = Decimal("0.00")
        for invoice in Invoice.objects.filter(**filters):
            total += invoice.raw_amount()
        return total

    def getTotalInvoiced(self, userId):
        return self._invoice_total(user_id=userId, sent_date__isnull=False)

    def getTotalPaid(self, userId):
        return self._invoice_total(user_id=userId, paid_date__isnull=False)
