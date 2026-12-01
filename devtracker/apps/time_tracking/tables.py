import django_tables2 as tables
from devtracker.apps.time_tracking.models import (
    Business,
    Client,
    FixedEntry,
    Invoice,
    Project,
    Rate,
    TimeEntry,
)


class BusinessTable(tables.Table):
    class Meta:
        model = Business
        fields = ('name', 'address', 'city', 'state', 'postal')


class ClientTable(tables.Table):
    class Meta:
        model = Client
        fields = ('business', 'name', 'address', 'city', 'state', 'postal')


class ProjectTable(tables.Table):
    budget_amount = tables.Column(default="$0.00", empty_values=())
    running_cost = tables.Column(default="$0.00", empty_values=())

    class Meta:
        model = Project
        fields = ('client', 'name', 'budget_amount', 'running_cost')


class RateTable(tables.Table):
    dollars_per_hour = tables.Column(default="$0.00", empty_values=())

    class Meta:
        model = Rate
        fields = ('name', 'dollars_per_hour')


class InvoiceTable(tables.Table):
    amount = tables.Column(default="", empty_values=())
    date_created = tables.Column(default="", empty_values=())
    date_sent = tables.Column(default="", empty_values=())
    date_paid = tables.Column(default="", empty_values=())

    class Meta:
        model = Invoice
        fields = ('client', 'name', 'amount', 'date_created', 'date_sent', 'date_paid')


class TimeEntryTable(tables.Table):
    client = tables.Column(default="", empty_values=())
    hours = tables.Column(default="", empty_values=())
    hourly_rate = tables.Column(default="", empty_values=())
    cost = tables.Column(default="$0.00", empty_values=())
    work_date = tables.Column(default="", empty_values=())
    invoiced = tables.Column(default="", empty_values=())

    class Meta:
        model = TimeEntry
        fields = ('project', 'client', 'hours', 'hourly_rate', 'cost', 'work_date', 'invoiced')


class FixedEntryTable(tables.Table):
    cost = tables.Column(default="$0.00", empty_values=())
    work_date = tables.Column(default="", empty_values=())
    invoiced = tables.Column(default="", empty_values=())

    class Meta:
        model = FixedEntry
        fields = ('project', 'cost', 'work_date', 'invoiced')
