from django.db import models

# Create your models here.


class comic(models.Model):
    title=models.CharField(max_length=100)
    writer=models.CharField(max_length=50)
    image=models.ImageField()
    artist=models.CharField(max_length=50)
    release_date=models.DateField()
    def __str__(self):
       return self.title
   
class marvel_comic(models.Model):
     title=models.CharField(max_length=100)
     writer=models.CharField(max_length=50)
     image=models.ImageField()
     cover_artist=models.CharField(max_length=50)
     penciler=models.CharField(max_length=50)
     release_date=models.DateField()
     def __str__(self):
       return self.title
     
class games(models.Model):
  name=models.CharField(max_length=100)
  developer=models.CharField(max_length=50)
  publisher=models.CharField(max_length=50)
  rating=models.CharField(max_length=50)
  available=models.CharField(max_length=50)
  release=models.DateField()
  img=models.ImageField()
  url=models.URLField()
  def __str__(self):
     return self.name
    
    
