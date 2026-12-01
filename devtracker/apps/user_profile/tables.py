import django_tables2 as tables
from devtracker.apps.user_profile.models import Profile


class ProfileTable(tables.Table):
    class Meta:
        model = Profile
