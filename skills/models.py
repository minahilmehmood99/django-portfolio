from django.db import models

class Skill(models.Model):
    name = models.CharField(max_length=50)
    proficiency_percentage = models.IntegerField(default=80)

    def __str__(self):
        return self.name