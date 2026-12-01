import html
from io import BytesIO

import xhtml2pdf.pisa as pisa
from django import http
from django.contrib.auth.decorators import login_required
from django.template.loader import get_template

from devtracker.apps.time_tracking.models import FixedEntry, Invoice, TimeEntry
from devtracker.apps.user_profile.models import Profile


@login_required
def exportInvoice(request, invoiceId, filename):
    invoice = Invoice.objects.get(id=invoiceId, user=request.user)
    time_entries = TimeEntry.objects.filter(invoice__id=invoiceId, user=request.user)
    fixed_entries = FixedEntry.objects.filter(invoice__id=invoiceId, user=request.user)
    profile = Profile.objects.get(user__id=request.user.id)

    return render_to_pdf("exports/invoice.html", {
        "time_entries": time_entries,
        "fixed_entries": fixed_entries,
        "invoice": invoice,
        "profile": profile,
    })


def render_to_pdf(template_src, context_dict):
    template = get_template(template_src)
    html_doc = template.render(context_dict)
    result = BytesIO()
    pdf = pisa.pisaDocument(BytesIO(html_doc.encode("ISO-8859-1")), result)

    if not pdf.err:
        return http.HttpResponse(result.getvalue(), content_type='application/pdf')

    return http.HttpResponse('<b>Error:</b><pre>%s</pre>' % html.escape(html_doc))
