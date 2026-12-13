from django.db import models
# Create your models here.
from django.db import models


class Medical(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    weight = models.FloatField()
    mobile = models.IntegerField()

    def __str__(self):
        return self.name
from django.db import models

# Create your models here.
