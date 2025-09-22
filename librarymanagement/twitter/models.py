from django.db import models
from django.db import models

class Library(models.Model):
    name = models.CharField(max_length=255, unique=True)
    location = models.CharField(max_length=155)
    pincode = models.CharField(max_length=10)
    contact_info = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class BookShelf(models.Model):
    name = models.CharField(max_length=205)
    library = models.ForeignKey(Library, on_delete=models.CASCADE, related_name='shelves')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('name', 'library')

    def __str__(self):
        return f"{self.name} ({self.library.name})"


class Author(models.Model):
    name = models.CharField(max_length=255)
    biography = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Book(models.Model):
    name = models.CharField(max_length=255)
    publisher = models.CharField(max_length=255)
    shelf = models.ForeignKey(BookShelf, on_delete=models.CASCADE, related_name='books')
    authors = models.ManyToManyField(Author, related_name='books')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('name', 'publisher')

    def __str__(self):
        return self.name

# Create your models here.
