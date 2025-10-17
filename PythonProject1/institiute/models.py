from django.db import models

# Create your models here.
class Institute(models.Model):
    name=models.CharField(max_length=100)
    total_Students=models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name 

class Board(models.Model):
    name=models.CharField(max_length=100)
    total_Students=models.PositiveIntegerField(default=0)
    created_date=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
