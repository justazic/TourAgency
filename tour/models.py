from django.db import models
from django.urls import reverse  

# Create your models here.

class Tour(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    manzil = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    davomiyligi = models.IntegerField() 
    start_date = models.DateField() 
    image = models.ImageField(upload_to='tours/')
    created_at = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} ({self.description})"