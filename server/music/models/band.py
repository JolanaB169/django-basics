from django.db import models

# Create your models here.
class Band(models.Model):
    GENRES = (
        (-1, 'not defined'),
        (0, 'rock'),
        (1, 'metal'),
        (2, 'pop'),
        (3, 'hip-hop'),
        (4, 'electronic'),
        (5, 'reggae'),
        (6, 'other')
    )

    name = models.CharField(max_length=100)
    year = models.IntegerField()
    genre = models.IntegerField(choices=GENRES, default=-1)
    still_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} - {self.get_genre_display()}"