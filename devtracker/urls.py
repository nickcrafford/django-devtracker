from django.urls import re_path

from devtracker.apps.export import views as export_views
from devtracker.apps.main import views as main_views
from devtracker.apps.time_tracking import views as time_tracking_views
from devtracker.apps.user_profile import views as profile_views

urlpatterns = [
    re_path(r'^login/?$', main_views.login),
    re_path(r'^logout/?$', main_views.logout),
    re_path(r'^home/?$', main_views.home),
    re_path(r'^businesses/?$', time_tracking_views.listBusinesses),
    re_path(r'^businesses/(\d+)/?$', time_tracking_views.business),
    re_path(r'^businesses/new/?$', time_tracking_views.business),
    re_path(r'^businesses/delete/(\d+)/?$', time_tracking_views.delBusiness),
    re_path(r'^clients/?$', time_tracking_views.listClients),
    re_path(r'^clients/(\d+)/?$', time_tracking_views.client),
    re_path(r'^clients/new/?$', time_tracking_views.client),
    re_path(r'^clients/delete/(\d+)/?$', time_tracking_views.delClient),
    re_path(r'^projects/?$', time_tracking_views.listProjects),
    re_path(r'^projects/(\d+)/?$', time_tracking_views.project),
    re_path(r'^projects/new/?$', time_tracking_views.project),
    re_path(r'^projects/delete/(\d+)/?$', time_tracking_views.delProject),
    re_path(r'^rates/?$', time_tracking_views.listRates),
    re_path(r'^rates/(\d+)/?$', time_tracking_views.rate),
    re_path(r'^rates/new/?$', time_tracking_views.rate),
    re_path(r'^rates/delete/(\d+)/?$', time_tracking_views.delRate),
    re_path(r'^time-entries/?$', time_tracking_views.listRecentTimeEntries),
    re_path(r'^time-entries/all/?$', time_tracking_views.listTimeEntries),
    re_path(r'^time-entries/(\d+)/?$', time_tracking_views.timeEntry),
    re_path(r'^time-entries/new/?$', time_tracking_views.timeEntry),
    re_path(r'^time-entries/delete/(\d+)/?$', time_tracking_views.delTimeEntry),
    re_path(r'^fixed-entries/?$', time_tracking_views.listRecentFixedEntries),
    re_path(r'^fixed-entries/all/?$', time_tracking_views.listFixedEntries),
    re_path(r'^fixed-entries/(\d+)/?$', time_tracking_views.fixedEntry),
    re_path(r'^fixed-entries/new/?$', time_tracking_views.fixedEntry),
    re_path(r'^fixed-entries/delete/(\d+)/?$', time_tracking_views.delFixedEntry),
    re_path(r'^invoices/?$', time_tracking_views.listRecentInvoices),
    re_path(r'^invoices/all/?$', time_tracking_views.listInvoices),
    re_path(r'^invoices/(\d+)/?$', time_tracking_views.invoice),
    re_path(r'^invoices/new/?$', time_tracking_views.invoice),
    re_path(r'^invoices/delete/(\d+)/?$', time_tracking_views.delInvoice),
    re_path(r'^invoices/export/(\d+)/(.+)/?$', export_views.exportInvoice),
    re_path(r'^profile/?$', profile_views.profile),
    re_path(r'^profile/new/?$', profile_views.new_profile),
    re_path(r'^$', main_views.index),
]
