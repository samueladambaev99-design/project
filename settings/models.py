from django.db import models

class Settings(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    logo = models.ImageField(upload_to='logo/')
    icon = models.ImageField(upload_to='icon/')
    email = models.EmailField()
    phone = models.CharField(max_length=50)
    locate = models.CharField(max_length=255)

    def __str__(self):
        return self.title
