from django.db import models

from .album import Album

class Song(models.Model):
    title = models.CharField(max_length=128)
    duration = models.TimeField(null=True, blank=True)
    album = models.ForeignKey(Album, on_delete=models.CASCADE)

    def __str__(self):
        return self.title