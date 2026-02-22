from django.contrib import admin
from accounts.models import EduUser


class EduUserAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'email', 'date_joined']

admin.site.register(EduUser, EduUserAdmin)
