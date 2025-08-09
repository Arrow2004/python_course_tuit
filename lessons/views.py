from django.shortcuts import render
from django.http import HttpResponse,Http404
from django.template import loader
from .models import Lesson
def get_all_lesson(request):
    template = loader.get_template("lessons.html")
    lessons = Lesson.objects.all().values()
    context = {
        "lessons": lessons
    }
    return HttpResponse(template.render(context,request))
def get_one_lesson(request,id):
    try:
        lessons = Lesson.objects.all().values()
        template = loader.get_template("one_lesson.html")
        lesson = Lesson.objects.get(id=id)
    except Lesson.DoesNotExist:
        raise Http404("Bunday dars topilmadi")
    context = {
        "lesson": lesson,
        "lessons": lessons
    }
    return HttpResponse(template.render(context,request))

def main(request):
  template = loader.get_template('main.html')
  return HttpResponse(template.render())
# Create your views here.
