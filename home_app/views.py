

# # # Create your views here.
# # from django.shortcuts import render


# # def home(request):
# #   return render(request, "index.html")
# from django.shortcuts import render

# def home(request):
#     return render(request, 'index.html')
# def home(request):
#     return render(request, 'services.html')

# def home(request):
#     return render(request, 'about.html')

# def home(request):
#     return render(request, 'contact.html')
from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return render(request, "home.html")  # or HttpResponse("Home page")

def about(request):
    return HttpResponse("About page")

def services(request):
    return HttpResponse("Services page")

def contact(request):
    return HttpResponse("Contact page")