from django.db import models

# Create your models here.
from django.db import models


class ContactMessage(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    topic = models.CharField(max_length=100)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    consent = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.subject