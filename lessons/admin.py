from django.contrib import admin
from .models import Lesson


class LessonAdmin(admin.ModelAdmin):
    list_display = ("theme","problems_url")

admin.site.register(Lesson,LessonAdmin)
# Register your models here.
