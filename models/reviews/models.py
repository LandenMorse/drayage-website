from django.db import models
from utils.crop import crop

class Review(models.Model):
    company = models.CharField(max_length=50)
    text = models.TextField()
    representative = models.CharField(max_length=50)
    logo = models.ImageField(upload_to="logos")

    def clean(self):
        crop(self.logo.path, 300, 500)

    def __str__(self):
        return self.company
