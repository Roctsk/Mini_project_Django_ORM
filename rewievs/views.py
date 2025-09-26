from django.shortcuts import render ,get_object_or_404, redirect
from .models import Product
from .forms import ReviewsForm

def product_list(request):
    products = Product.objects.all()
    return render(request,"products_list.html",{"products" :products })

def products_details(request,pk):
    product = get_object_or_404(Product,pk=pk)
    reviews = product.reviews.all()
    if request.method == "POST":
        form = ReviewsForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.product = product
            review.save()
            return redirect("products_detail", pk = product.pk)
    else:
        form = ReviewsForm()


    return render(request, 'product_detail.html', {
        'product': product,
        'reviews': reviews,
        'form': form
    })

