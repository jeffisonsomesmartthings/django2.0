from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'index.html')

def rec(request):
    return render(request, 'rec.html')

def nav(request):
    return render(request, 'nav.html')