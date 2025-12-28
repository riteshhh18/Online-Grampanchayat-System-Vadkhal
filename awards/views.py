from django.shortcuts import render

# Create your views here.

def awards_tab(request):
    return render(request,'awards/awards.html')