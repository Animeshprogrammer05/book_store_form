from django.shortcuts import render,get_object_or_404,redirect

from django.http import HttpResponse
from django.views.generic import ListView,DetailView #for the class based view 

from .models import Book,Author,Publisher
from .forms import BookForm

#Function based view
#for book list 
def book_list(request):
    books=Book.objects.all()
    return render(request,'library/booklist.html',{'books':books})

#for book detail FBV
def book_detail(request,book_id):
    book=get_object_or_404(Book,id=book_id)
    total_publisher=book.publisher.count()
    context={'book':book,'total_publisher':total_publisher} #this is my dictionary
    return render(request,'library/bookdetail.html',context)

def add_book(request):
    if request.method=="POST":
        form=BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('book_list_fbv')
    else:
        form=BookForm()
    return render(request,'library/add_book.html',{'form':form})

#class based view for the book list
class BookListView(ListView):
    model=Book
    template_name='library/booklist.html'
    context_object_name='books'

#class based biew for the book detail
class BookDetailView(DetailView):
    model=Book
    template_name='library/bookdetail.html'
    context_object_name='book'
    def get_object(self):
        book_id = self.kwargs.get('book_id')
        return get_object_or_404(Book, pk=book_id)  # or use id=book_id






"""
def index(request):
    return render(request,'library/index.html')
    #return HttpResponse('<h1> welcome to the library ...!</h1>')"""
