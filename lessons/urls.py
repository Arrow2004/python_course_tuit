from django.urls import path
from django.contrib import admin
from . import views
urlpatterns = [
    path('', views.get_all_lesson, name="Lessons"),
    path('lessons/',views.get_all_lesson, name="Lessons"),
    path('lessons/lesson/<int:id>',views.get_one_lesson, name="one_lesson"),
    path('admin/', admin.site.urls),
]
