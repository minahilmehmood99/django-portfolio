from django.db import models

class Education(models.Model):
    degree = models.CharField(max_length=200)
    institution = models.CharField(max_length=200)
    passing_year = models.CharField(max_length=10)
    gpa_or_percentage = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.degree} from {self.institution}"