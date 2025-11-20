from django.db import models

# Create your models here.
class data(models.Model):
    city = models.CharField(max_length=20)
    temperature = models.DecimalField
    