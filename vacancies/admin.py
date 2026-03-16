from django.contrib import admin
from .models import Teacher

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "subject", "school", "created_at")
    list_filter = ("subject", "school")
    search_fields = ("first_name", "last_name", "subject", "school", "education")