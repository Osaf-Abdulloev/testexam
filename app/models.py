from django.db import models

# Create your models here.


class Library(models.Model):
    title = models.CharField(max_length=25)
    author = models.CharField(max_length=25)
    price = models.IntegerField(default=0)
    quantity = models.IntegerField(default=0)
    photo = models.ImageField(upload_to='books/', null=True)
    
    def __str__(self):
        return f'{self.title} | {self.price}'
    