from django.shortcuts import render
from .forms import ContactUs
from .models import Contact

# Create your views here.
def contact_tab(request):
    if request.method == 'POST':
        fm = ContactUs(request.POST)
        if fm.is_valid():
            nm = fm.cleaned_data['name']
            em = fm.cleaned_data['email']
            ph = fm.cleaned_data['phono']
            re = fm.cleaned_data['reason']
            reg = Contact(name=nm, email=em, phono=ph, reason=re)
            reg.save()
            fm = ContactUs()
    else:
        fm = ContactUs()
    return render(request,'contact/contact-us.html', {'form':fm})