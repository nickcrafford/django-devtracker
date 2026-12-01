from django.contrib.auth.decorators import login_required
from django.http import HttpResponseBadRequest
from django.http import HttpResponseForbidden
from django.http import HttpResponseRedirect
from django.shortcuts import render

import django.contrib.auth as auth

from devtracker.apps.main.models import Dashboard
from devtracker.apps.user_profile.models import Profile


def index(request):
    if request.user.is_authenticated:
        return HttpResponseRedirect("/home/")

    return HttpResponseRedirect("/login/")


def login(request):
    if request.method not in ('POST', 'GET'):
        return HttpResponseForbidden("")

    errorMsg = ""
    if request.method == 'POST':

        if "username" not in request.POST or "password" not in request.POST:
            return HttpResponseBadRequest("")

        username = request.POST["username"]
        password = request.POST["password"]
        user = auth.authenticate(username=username, password=password)

        if user is not None:
            if user.is_active:
                auth.login(request, user)
                next_page = request.GET.get("next") or "/time-entries/"
                return HttpResponseRedirect(next_page)
            else:
                errorMsg = "Your account is not active"
        else:
            errorMsg = "Your credentials are incorrect"

    return render(request, 'login.html', {"errorMsg": errorMsg})


def logout(request):
    auth.logout(request)
    return HttpResponseRedirect("/login/")


@login_required
def home(request):
    dash = Dashboard()
    profile = Profile.objects.get(user__id=request.user.id)
    total_paid = dash.getTotalPaid(request.user.id)
    total_invoiced = dash.getTotalInvoiced(request.user.id)
    tax_exposure = float(total_paid) * (float(profile.tax_bracket) / 100.0)

    return render(request, 'dashboard.html', {
        "total_invoiced": total_invoiced,
        "total_paid": total_paid,
        "tax_exposure": tax_exposure,
    })
