from django.db import models
from django.core.validators import MinValueValidator,MaxValueValidator
from django.contrib.auth.models import User









class StreamPlatform(models.Model):
    name = models.CharField(max_length=30)
    about = models.CharField(max_length=200)
    website = models.URLField(max_length=100)


    def __str__(self):
        return self.name



class WhatchList(models.Model):
    title = models.CharField(max_length=100)
    storyline = models.TextField()
    platform = models.ForeignKey(StreamPlatform, related_name='watchlist', on_delete=models.CASCADE)
    active = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)
    avg_rating = models.FloatField(default=0)
    number_rating = models.IntegerField(default=0)


    def __str__(self):
        return self.title
    



class Review(models.Model):
    review_user = models.ForeignKey(User,on_delete=models.CASCADE,null=True,blank=True)
    rating = models.PositiveIntegerField(validators=[MinValueValidator(1),MaxValueValidator(10)]) 
    description = models.CharField(max_length=300,null=True,blank=True)  
    watchlist = models.ForeignKey(WhatchList,on_delete=models.CASCADE,related_name='reviews')
    is_active = models.BooleanField(default=True) 
    created = models.DateTimeField(auto_now_add=True)
    update = models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.rating.__str__() + " | " + str(self.watchlist.title) + " | " + "|" + str(self.review_user)
