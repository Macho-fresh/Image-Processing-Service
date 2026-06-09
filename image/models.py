from django.db import models

class Images(models.Model):
    image = models.ImageField(upload_to='media/')
    upoaded_at = models.DateTimeField(auto_now=True)
    last_edited_at = models.DateTimeField(auto_now_add=True)
