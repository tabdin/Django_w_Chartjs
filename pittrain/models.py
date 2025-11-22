from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator

# Create your models here.
class PITAirportTrainFact(models.Model):
   dateAdded = models.DateField(auto_now_add=True)
   funFact = models.TextField(blank=True)
   rating = models.IntegerField(default = 1,validators=[
            MaxValueValidator(10),
            MinValueValidator(1)])

   def __str__(self):
       return f"{self.dateAdded}: {self.funFact[40:]}..."
