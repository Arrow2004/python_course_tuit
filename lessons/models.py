from django.db import models
from ckeditor.fields import RichTextField  # yoki ckeditor_uploader.fields import RichTextUploadingField

class Lesson(models.Model):

    theme = models.CharField(max_length=255)
    problems_url = models.CharField(max_length=255)
    lesson_order = models.IntegerField()
    video = models.CharField(max_length=255)
    content = RichTextField()  # CKEditor oynasi bilan matn
    problems = RichTextField()
    def __str__(self):
        return self.theme
