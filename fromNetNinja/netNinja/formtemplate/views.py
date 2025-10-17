from django.shortcuts import render, redirect
from .forms import ContactForm
# Create your views here.

#Simple home view
def home_view(request):
    return render(request, 'form_app/home.html')

# to handle the contact form
def contact_view(request):
    # breakpoint()
    if request.method=='POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.send_email()
            return redirect('contact-success')
    else:
        form= ContactForm()
    return render(request, 'form_app/contact.html',{'form':form})



# after handle for success page
def contact_success_view(request):
    return render(request, 'form_app/contact_success.html')