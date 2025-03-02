from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from models.holidays.models import Holiday
from models.reviews.models import Review


class StaticViewSitemap(Sitemap):
    priority = 0.5
    changefreq = "monthly"

    def items(self):
        return ['home', 'about', 'services', 'portal', 'contact']

    def location(self, item):
        return reverse(item)

class InfoSiteMap(Sitemap):
    priority = 0.7
    changefreq = "monthly"

    def items(self):
        return Holiday.objects.all()

class ReviewSiteMap(Sitemap):
    priority = 0.5
    changefreq = "monthly"

    def items(self):
        return Review.objects.all()
