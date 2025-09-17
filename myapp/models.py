from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    age = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return self.username

class Profil(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    bio = models.TextField()
    photo = models.ImageField(upload_to='images')

    def __str__(self):
        return str(self.user)
    

    
    


