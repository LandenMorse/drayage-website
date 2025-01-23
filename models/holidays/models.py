from django.db import models

class Holiday(models.Model):
    name = models.CharField(max_length=100)
    date = models.DateField()
    acme_drayage_hours = models.CharField(max_length=250, default='TBD')
    everport_hours = models.CharField(max_length=250, default='TBD')
    matson_hours = models.CharField(max_length=250, default='TBD')
    ssa_hours = models.CharField(max_length=250, default='TBD')
    trapac_hours = models.CharField(max_length=250, default='TBD')
    bnsf_hours = models.CharField(max_length=250, default='TBD')
    uprr_hours = models.CharField(max_length=250, default='TBD')
    image = models.ImageField(upload_to='image', null=True, blank=True, help_text="Optionally, add a picture to encapsulate the holiday.")

    def __str__(self):
        return self.name + ' ' + str(self.date.year)


