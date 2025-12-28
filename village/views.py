from django.shortcuts import render

# Create your views here.
def village(request):
    return render(request,'villageinfo/village.html')
