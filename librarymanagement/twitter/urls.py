from django.urls import path
from .import views
from .views import LibraryView, BookShelfView, AuthorView, BookView
urlpatterns=[

    path('libraries/', LibraryView.as_view()),
    path('libraries/<int:pk>/', LibraryView.as_view()),

    path('shelves/', BookShelfView.as_view()),
    path('shelves/<int:pk>/', BookShelfView.as_view()),

    path('authors/', AuthorView.as_view()),
    path('authors/<int:pk>/', AuthorView.as_view()),

    path('books/', BookView.as_view()),
    path('books/<int:pk>/', BookView.as_view()),
]






