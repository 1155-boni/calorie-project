from django.db import models
from django.utils import timezone

# Create your models here.
class Food_item(models.Model):
    name = models.CharField()
    calories = models.IntegerField()
    date = models.DateField(default=timezone.now().date())

    def __str__(self):
        return f"{self.name} has {self.calories}"
