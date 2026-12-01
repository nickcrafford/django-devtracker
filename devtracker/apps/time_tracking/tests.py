from datetime import datetime
from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from django.utils import timezone

from devtracker.apps.main.models import Dashboard
from devtracker.apps.time_tracking.models import (
    Business,
    Client,
    FixedEntry,
    Invoice,
    Project,
    Rate,
    TimeEntry,
)
from devtracker.apps.user_profile.models import Profile


class InvoiceTotalsTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('tracker', 'tracker@example.com', 'secret')
        Profile.objects.create(
            user=self.user,
            billing_name='Ada Lovelace',
            billing_address='1 Analytical Engine',
            billing_city='London',
            billing_state='LN',
            billing_postal='00000',
            tax_bracket=25,
        )
        self.business = Business.objects.create(
            user=self.user,
            name='Analytical Engines',
            address='1 Engine Row',
            city='London',
            state='LN',
            postal='00000',
        )
        self.client_obj = Client.objects.create(
            user=self.user,
            business=self.business,
            email='client@example.com',
            name='Babbage Co',
            address='2 Difference St',
            city='London',
            state='LN',
            postal='00001',
        )
        self.project = Project.objects.create(
            user=self.user,
            client=self.client_obj,
            name='Difference Engine',
            budget=Decimal('1000.00'),
            description='Build it',
        )
        self.rate = Rate.objects.create(
            user=self.user,
            name='Standard',
            description='Hourly',
            moneys_per_hour=Decimal('100.00'),
        )
        self.invoice = Invoice.objects.create(
            user=self.user,
            client=self.client_obj,
            name='January',
            sent_date=timezone.make_aware(datetime(2026, 1, 31, 12, 0)),
            paid_date=timezone.make_aware(datetime(2026, 2, 2, 12, 0)),
            create_date=timezone.make_aware(datetime(2026, 1, 15, 12, 0)),
        )
        TimeEntry.objects.create(
            user=self.user,
            project=self.project,
            rate=self.rate,
            invoice=self.invoice,
            num_hours=Decimal('2.00'),
            date=timezone.make_aware(datetime(2026, 1, 10, 9, 0)),
            is_billable=True,
            description='Design',
        )
        FixedEntry.objects.create(
            user=self.user,
            project=self.project,
            invoice=self.invoice,
            moneys=Decimal('50.00'),
            date=timezone.make_aware(datetime(2026, 1, 12, 9, 0)),
            is_billable=True,
            description='Materials',
        )

    def test_invoice_and_project_totals_use_postgresql(self):
        self.assertEqual(self.invoice.raw_amount(), Decimal('250.00'))
        self.assertEqual(self.invoice.amount().replace('\xa0', ''), '$250.00')
        self.assertIn('January', self.invoice.first_entry_date())
        self.assertIn('January', self.invoice.last_entry_date())
        self.assertNotEqual(self.project.running_cost(), 'N/A')

        dash = Dashboard()
        self.assertEqual(dash.getTotalInvoiced(self.user.id), Decimal('250.00'))
        self.assertEqual(dash.getTotalPaid(self.user.id), Decimal('250.00'))

    def test_login_and_invoice_list(self):
        login_page = self.client.get('/login/')
        self.assertEqual(login_page.status_code, 200)
        self.assertContains(login_page, 'csrfmiddlewaretoken')

        self.client.force_login(self.user)
        home = self.client.get('/home/')
        self.assertEqual(home.status_code, 200)
        self.assertContains(home, '250.00')

        invoices = self.client.get('/invoices/')
        self.assertEqual(invoices.status_code, 200)
        self.assertContains(invoices, 'January')
        self.assertContains(invoices, 'csrfmiddlewaretoken')

        exported = self.client.get(f'/invoices/export/{self.invoice.id}/January.pdf')
        self.assertEqual(exported.status_code, 200)
        self.assertEqual(exported['Content-Type'], 'application/pdf')
        self.assertTrue(exported.content.startswith(b'%PDF'))
