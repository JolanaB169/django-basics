from django.db import models




class Article(models.Model):
    STATUS_CHOICES = (
        ('draft', 'In writing'),
        ('pending', 'Pending editor approval'),
        ('published', 'Published')
    )


    title = models.CharField(max_length=128)
    author = models.CharField(max_length=64, null=True)
    content = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)

    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft')
    publish_date = models.DateTimeField(null=True, blank=True)
    removal_date = models.DateTimeField(null=True, blank=True)
    category = models.ManyToManyField("Category", related_name='articles')

    def __str__(self):
        return self.title

