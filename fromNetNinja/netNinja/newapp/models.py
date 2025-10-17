from django.db import models

# Create your models here.
class Tour(models.Model):
    origin_country=models.CharField(max_length=64)
    destination_country=models.CharField(max_length=100)
    number_of_nights=models.IntegerField()
    price = models.IntegerField()


    def __str__(self):
        return (F"Id:{self.id} .........{self.origin_country} {self.destination_country} {self.number_of_nights} {self.price}")