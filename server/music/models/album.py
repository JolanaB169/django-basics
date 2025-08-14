

from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

from .band import Band


class Album(models.Model):
    STAR_CHOICES = (
        (0, '0 Stars'),
        (1, '1 Star'),
        (2, '2 Star'),
        (3, '3 Star'),
        (4, '4 Star'),
        (5, '5 Star')
    )
    title = models.CharField(max_length=100)
    release_year = models.IntegerField(validators=[MinValueValidator(1800), MaxValueValidator(2025)])
    rating = models.IntegerField(choices=STAR_CHOICES, default=0)
    band = models.ForeignKey(Band, on_delete=models.CASCADE)

    def __str__(self):
        return self.title