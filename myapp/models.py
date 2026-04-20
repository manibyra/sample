from django.db import models

class school(models.Model):
    sch_id = models.IntegerField()
    sch_name = models.CharField(max_length=100)
