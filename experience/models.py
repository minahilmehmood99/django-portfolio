from django.db import models

class Experience(models.Model):
    title = models.CharField(max_length=100)
    organization = models.CharField(max_length=100)
    duration = models.CharField(max_length=50)
    is_project = models.BooleanField(default=False) # True = Project, False = Job Experience
    description = models.TextField()

    def __str__(self):
        return self.title
