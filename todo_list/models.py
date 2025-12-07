from django.db import models

# Create your models here.
class TodoItem(models.Model):
    title = models.TextField(max_length=100)
    description = models.TextField()
    complete = models.BooleanField(default=False)