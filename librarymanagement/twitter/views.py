from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Q
from rest_framework.pagination import PageNumberPagination

from .models import Library, BookShelf, Author, Book
from .serializers import LibrarySerializer, BookShelfSerializer, AuthorSerializer, BookSerializer



class StandardResultsSetPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'



def create_or_update(instance, serializer_class, request):
    serializer = serializer_class(instance=instance, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LibraryView(APIView):
    def post(self, request):  # Create or Update
        instance = Library.objects.filter(id=request.data.get('id')).first()
        return create_or_update(instance, LibrarySerializer, request)

    def get(self, request, pk=None):
        if pk:
            try:
                library = Library.objects.get(pk=pk)
                return Response(LibrarySerializer(library).data)
            except Library.DoesNotExist:
                return Response({'error': 'Library not found'}, status=404)
        libraries = Library.objects.all()
        return Response(LibrarySerializer(libraries, many=True).data)

    def delete(self, request, pk):
        try:
            Library.objects.get(pk=pk).delete()
            return Response(status=204)
        except Library.DoesNotExist:
            return Response({'error': 'Library not found'}, status=404)


class BookShelfView(APIView):
    def post(self, request):  # Create or Update
        instance = BookShelf.objects.filter(id=request.data.get('id')).first()
        return create_or_update(instance, BookShelfSerializer, request)

    def get(self, request, pk=None):
        if pk:
            try:
                shelf = BookShelf.objects.get(pk=pk)
                return Response(BookShelfSerializer(shelf).data)
            except BookShelf.DoesNotExist:
                return Response({'error': 'Shelf not found'}, status=404)
        shelves = BookShelf.objects.all()
        return Response(BookShelfSerializer(shelves, many=True).data)

    def delete(self, request, pk):
        try:
            BookShelf.objects.get(pk=pk).delete()
            return Response(status=204)
        except BookShelf.DoesNotExist:
            return Response({'error': 'Shelf not found'}, status=404)


class AuthorView(APIView):
    def post(self, request):
        instance = Author.objects.filter(id=request.data.get('id')).first()
        return create_or_update(instance, AuthorSerializer, request)

    def get(self, request, pk=None):
        if pk:
            try:
                author = Author.objects.get(pk=pk)
                return Response(AuthorSerializer(author).data)
            except Author.DoesNotExist:
                return Response({'error': 'Author not found'}, status=404)
        authors = Author.objects.all()
        return Response(AuthorSerializer(authors, many=True).data)

    def delete(self, request, pk):
        try:
            Author.objects.get(pk=pk).delete()
            return Response(status=204)
        except Author.DoesNotExist:
            return Response({'error': 'Author not found'}, status=404)


class BookView(APIView):
    pagination_class = StandardResultsSetPagination()

    def post(self, request):
        instance = Book.objects.filter(id=request.data.get('id')).first()
        return create_or_update(instance, BookSerializer, request)

    def get(self, request, pk=None):
        if pk:
            try:
                book = Book.objects.get(pk=pk)
                return Response(BookSerializer(book).data)
            except Book.DoesNotExist:
                return Response({'error': 'Book not found'}, status=404)

        books = Book.objects.all()


        name = request.GET.get('name')
        author = request.GET.get('author')
        shelf = request.GET.get('shelf')
        publisher = request.GET.get('publisher')
        ordering = request.GET.get('ordering')

        if name:
            books = books.filter(name__icontains=name)
        if author:
            books = books.filter(authors__name__icontains=author)
        if shelf:
            books = books.filter(shelf__name__icontains=shelf)
        if publisher:
            books = books.filter(publisher__icontains=publisher)

        if ordering in ['name', 'created_at', 'authors__name']:
            books = books.order_by(ordering)


        paginator = self.pagination_class()
        result_page = paginator.paginate_queryset(books, request)
        serializer = BookSerializer(result_page, many=True)
        return paginator.get_paginated_response(serializer.data)

    def delete(self, request, pk):
        try:
            Book.objects.get(pk=pk).delete()
            return Response(status=204)
        except Book.DoesNotExist:
            return Response({'error': 'Book not found'}, status=404)



# Create your views here.

