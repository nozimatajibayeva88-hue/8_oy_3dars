from django.contrib import admin
from .models import Courses, Students

admin.site.register([Courses, Students])
