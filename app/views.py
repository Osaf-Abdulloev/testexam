from django.shortcuts import render, redirect, get_object_or_404
from .models import Library

# Create your views here.




def home(request):
    context = Library.objects.all()
    return render(request, 'home.html', context={"book" : context})



def create(request):
    if request.method == "POST":
        Library.objects.create(
            title = request.POST['title'],
            author = request.POST['author'],
            price = request.POST['price'],
            quantity = request.POST['quantity'],
            photo = request.FILES.get('photo')
        )
        return redirect('home')
    return render(request, 'create.html')



def update(request, pk):
    product = get_object_or_404(Library, pk=pk)
    context = {
        "book" : product
    }
    if request.method == "POST":
        product.title = request.POST['title']
        product.author = request.POST['author']
        product.price = request.POST['price']
        product.quantity = request.POST['quantity']
        product.photo = request.FILES.get('photo')
        
        product.save()
        return redirect('home')
    
    return render(request, 'update.html', context = context)



def delete(request, pk):
    product = get_object_or_404(Library, pk=pk)
    if request.method == 'POST':
        product.delete()
        return redirect('home')
    return render(request, 'delete.html')
