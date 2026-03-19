from django.shortcuts import render,HttpResponse
from .models import Contact

# Create your views here.
def home(request):
    # return HttpResponse("This is my home page(/)")
    return render(request,'home/home.html')
def about(request):
    # return HttpResponse("This is my about(/)")
    return render(request,'home/about.html')
def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        Contact.objects.create(
            name=name,
            email=email,
            message=message
        )
    # return HttpResponse("This is my contact(/)")
    return render(request,'home/contact.html')
def projects(request):
    # return HttpResponse("This is my project(/)")
    return render(request,'home/projects.html')
    
