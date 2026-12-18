from django.db import models
from django.core.validators import RegexValidator


class EMP(models.Model):
    Name = models.CharField(max_length=50)
    Age = models.PositiveIntegerField()
    Role = models.CharField(max_length=100)
    Gender = models.CharField(
        max_length=10,
        validators=[
            RegexValidator(
                regex=r'^(Male|Female|Other|male|female|other)$',
                message='Enter a valid gender (Male, Female, or Other).',
            )
        ],
    )
    Phone_number = models.PositiveBigIntegerField()
    Email = models.EmailField()
    Adress = models.TextField()
    Nationality = models.CharField(max_length=100)
    Govt_id = models.FileField(upload_to='govt_ids/')
    Languages = models.TextField()

    def __str__(self):
        return f"{self.Name} ({self.Role})"
