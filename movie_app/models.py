from django.db import models

from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    phone_num = models.CharField(max_length=13, blank=True, null=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    
class Actor(models.Model):
    name = models.CharField(max_length=50)
    surname = models.CharField(max_length=50)
    bio = models.TextField()
    birth_date = models.DateField()
    image = models.ImageField(upload_to='actors/', blank=True, null=True)
    
    def __str__(self):
        return f'{self.name} {self.surname}'
    
class Genres(models.Model):
    genre = models.CharField(max_length=50)
    
    def __str__(self):
        return self.genre

class Country(models.Model):
    country = models.CharField(max_length=50)
    
    def __str__(self):
        return self.country
    
class Comment(models.Model):
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    
    def __str__(self):
        return f'Comment by {self.author.username} on {self.created_at}'
    
class Language(models.Model):
    language = models.CharField(max_length=50)
    
    def __str__(self):
        return self.language
    
class Country(models.Model):
    country = models.CharField(max_length=50)
    
    def __str__(self):
        return self.country
    
class Movie(models.Model):
    title = models.CharField(max_length=255)
    year = models.DateField()
    trailer = models.URLField()
    film = models.FileField()
    poster = models.ImageField(upload_to='posters/', blank=True, null=True)
    actors = models.ManyToManyField(Actor)
    country = models.ManyToManyField(Country)
    comments = models.ManyToManyField(Comment,null=True, blank=True)
    languages = models.ManyToManyField(Language)
    genres = models.ManyToManyField(Genres)
    description = models.TextField()

    
    
    def __str__(self):
        return self.title
