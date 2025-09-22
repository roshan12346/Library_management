from rest_framework import serializers
from .models import Library, BookShelf, Author, Book


class LibrarySerializer(serializers.ModelSerializer):
    class Meta:
        model = Library
        fields = '__all__'

    def validate_name(self, value):
        if Library.objects.filter(name=value).exists():
            raise serializers.ValidationError(" This library name already exists.")
        return value


class BookShelfSerializer(serializers.ModelSerializer):
    class Meta:
        model = BookShelf
        fields = '__all__'

    def validate(self, data):
        library = data.get('library')
        name = data.get('name')
        if not Library.objects.exists():
            raise serializers.ValidationError("No libraries exist. Create a library first.")
        if BookShelf.objects.filter(name=name, library=library).exists():
            raise serializers.ValidationError("Shelf name already exists in this library.")
        return data


class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = '__all__'


class BookSerializer(serializers.ModelSerializer):
    authors = serializers.PrimaryKeyRelatedField(queryset=Author.objects.all(), many=True)

    class Meta:
        model = Book
        fields = '__all__'

    def validate(self, data):
        name = data.get('name')
        publisher = data.get('publisher')
        shelf = data.get('shelf')

        if not BookShelf.objects.filter(id=shelf.id).exists():
            raise serializers.ValidationError("Invalid Book Shelf.")

        if Book.objects.filter(name=name, publisher=publisher).exists():
            raise serializers.ValidationError("This book already exists with same name and publisher.")
        return data
