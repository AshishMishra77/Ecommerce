from django.shortcuts import render, get_object_or_404
from .models import Product
from category.models import Category

def store(request, category_slug=None):
    categories = None
    products = None

    if category_slug is not None:
        # ✅ Fetch the category that matches the slug
        categories = get_object_or_404(Category, slug=category_slug)
        # ✅ Filter products belonging to that category only
        products = Product.objects.filter(category=categories, is_available=True)
        product_count = products.count()
    else:
        # ✅ If no category is selected, show all available products
        products = Product.objects.filter(is_available=True)
        product_count = products.count()

    context = {
        'products': products,
        'product_count': product_count,
    }

    return render(request, 'store/store.html', context)
