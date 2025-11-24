from django.shortcuts import render, get_object_or_404
from .models import Product, Contact, AboutUs
from .forms import ContactForm

# Home Page
def index(request):
    featured_products = Product.objects.all()  # Show all or top products
    return render(request, 'Jewellery/index.html', {'products': featured_products})

# About Page
def about(request):
    return render(request, 'Jewellery/about.html')

# Contact Page
def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            Contact.objects.create(
                name=form.cleaned_data['name'],
                email=form.cleaned_data['email'],
                message=form.cleaned_data['message']
            )
            success_message = 'Your message has been saved in the database!'
            return render(request, 'Jewellery/contact.html', {
                'form': ContactForm(),
                'success_message': success_message
            })
    else:
        form = ContactForm()
    return render(request, 'Jewellery/contact.html', {'form': form})

# Product Listing Page

def product(request):
    products = Product.objects.all()
    return render(request, 'Jewellery/product.html', {'products': products})
