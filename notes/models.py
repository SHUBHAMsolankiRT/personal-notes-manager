from django.contrib.auth.models import User
from django.db import models


class AddNotes(models.Model):
    CATEGORY_CHOICES = [
        ('Study', 'Study'),
        ('Work', 'Work'),
        ('Personal', 'Personal'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=60)
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES, default='Personal')
    content = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-updated_at']

    def __str__(self):
        return self.title
