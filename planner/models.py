from django.db import models
from django.contrib.auth.models import User

from django.db import models
from django.contrib.auth.models import User

class UserHealth(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    age = models.IntegerField()
    weight = models.FloatField()
    height = models.FloatField()
    goal = models.CharField(max_length=20)
    calories = models.IntegerField()
    bmi = models.FloatField()
    water_intake = models.FloatField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.calories} kcal - {self.goal}"