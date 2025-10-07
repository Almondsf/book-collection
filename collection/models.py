from django.db import models
from django.utils import timezone
from authentication.models import CustomUser  

class Book(models.Model):
    STATUS_CHOICES = [
        ('wishlist', 'Wishlist'),
        ('reading', 'Currently Reading'),
        ('read', 'Read'),
        ('dropped', 'Dropped'),
    ]
    
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    genre = models.CharField(max_length=50, blank=True)
    publication_year = models.PositiveIntegerField(blank=True, null=True)
    rating = models.PositiveIntegerField(choices=[(i, str(i)) for i in range(1, 5)], blank=True, null=True) 
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='wishlist')
    notes = models.TextField(blank=True)
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='books')
    date_added = models.DateTimeField(default=timezone.now)
    date_read = models.DateField(blank=True, null=True)
    
    class Meta:
        ordering = ['-date_added']
        unique_together = ['user', 'title']
    
    def __str__(self):
        return f"{self.title} by {self.author}"