from rest_framework import serializers
from collection.models import Book

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'genre', 'publication_year', 'rating', 'status', 'notes', 'date_added', 'date_read']
        read_only_fields = ['id', 'date_added']
        
    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user  
        return super().create(validated_data)
    
    def update(self, instance, validated_data):
        if 'status' in validated_data and validated_data['status'] == 'read' and instance.status != 'read':
            validated_data['date_read'] = timezone.now().date()
        return super().update(instance, validated_data)