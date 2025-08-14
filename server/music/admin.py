from django.contrib import admin

# Register your models here.
from .models import *

admin.site.register(Article)
admin.site.register(Album)
admin.site.register(Band)
admin.site.register(Category)
admin.site.register(Song)




