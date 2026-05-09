from django.urls import path
from . import views
from .views import BookListView,BookDetailView

urlpatterns=[
    #function based views
    #path('books/',views.book_list,name="books"),
    path('books/',views.book_list,name="book_list_fbv"),
    path('books/<str:book_id>/',views.book_detail,name='book_detail_fbv'),
    path('books/add',views.add_book,name='add_book'),

    #class based views
    path('cbv/books/',BookListView.as_view(),name='book_list_cbv'),
    path('cbv/books/<str:pk>/',BookDetailView.as_view(),name='book_detail_cbv'),
    
]

"""path('',views.index,name='index'),"""