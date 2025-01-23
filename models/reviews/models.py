from django.db import models
from django.db.models.functions import Length

from utils.crop import crop


def get_reviews_under_length(length, amount):
    return Review.objects.annotate(
        review_length=Length('text')
    ).filter(review_length__lte=length)[:amount]

class Review(models.Model):
    company = models.CharField(max_length=50)
    text = models.TextField()
    representative = models.CharField(max_length=50)
    logo = models.ImageField(upload_to="logos")

    def clean(self):
        crop(self.logo.path, 300, 500)

    def __str__(self):
        return self.company


