# collections/filters.py
import django_filters
from .models import Book

class BookFilter(django_filters.FilterSet):
    status = django_filters.ChoiceFilter(choices=Book.STATUS_CHOICES)
    genre = django_filters.CharFilter(lookup_expr='icontains')  # Partial match
    rating = django_filters.NumberFilter()  # Exact match; add range if needed
    min_rating = django_filters.NumberFilter(field_name='rating', lookup_expr='gte')  # >= rating
    max_rating = django_filters.NumberFilter(field_name='rating', lookup_expr='lte')  # <= rating
    title = django_filters.CharFilter(lookup_expr='icontains')
    
    class Meta:
        model = Book
        fields = ['status', 'genre', 'rating', 'title']