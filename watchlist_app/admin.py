from django.contrib import admin
from .models import WhatchList, StreamPlatform,Review

# Register your models here.

admin.site.register(WhatchList)
admin.site.register(StreamPlatform)
admin.site.register(Review)