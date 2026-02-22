from django.contrib import admin

from cours.models import PrincipalBranche, Course, VideoCourse

admin.site.register(PrincipalBranche)
admin.site.register(Course)
admin.site.register(VideoCourse)
