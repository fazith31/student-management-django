from django.db import models
class students(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    attendance = models.IntegerField(default=0)

    def __str__(self):
        return self.name
