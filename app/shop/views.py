from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Category, Product, WishlistItem, Review
from .cart import Cart
from .forms import CartAddProductForm, ReviewForm

def product_list(request, category_slug=None):
    category = None
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)
    
    # Search functionality
    query = request.GET.get('search')
    if query:
        products = products.filter(name__icontains=query)
        
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        # Inclusion: Show all products in the selected category AND its subcategories
        subcategory_ids = category.children.values_list('id', flat=True)
        products = products.filter(Q(category=category) | Q(category_id__in=subcategory_ids))
        
    # Check wishlist items if user is authenticated
    wishlisted_product_ids = []
    if request.user.is_authenticated:
        wishlisted_product_ids = WishlistItem.objects.filter(user=request.user).values_list('product_id', flat=True)
        
    return render(request, 'shop/index.html', {
        'category': category,
        'categories': categories,
        'products': products,
        'search_query': query,
        'wishlisted_product_ids': wishlisted_product_ids
    })

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, available=True)
    cart_product_form = CartAddProductForm(product=product)
    review_form = ReviewForm()
    
    # Check if product is in wishlist
    is_in_wishlist = False
    if request.user.is_authenticated:
        is_in_wishlist = WishlistItem.objects.filter(user=request.user, product=product).exists()
        
    return render(request, 'shop/detail.html', {
        'product': product,
        'cart_product_form': cart_product_form,
        'is_in_wishlist': is_in_wishlist,
        'review_form': review_form
    })

@require_POST
def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    form = CartAddProductForm(request.POST, product=product)
    if form.is_valid():
        cd = form.cleaned_data
        cart.add(product=product,
                 size=cd['size'],
                 quantity=cd['quantity'],
                 override_quantity=cd['override'])
        messages.success(request, f"Added {product.name} ({cd['size']}) to your cart.")
    return redirect('shop:cart_detail')

def cart_add_quick(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    # Pick the first available size
    size_obj = product.sizes.first()
    size = size_obj.name if size_obj else "M"
    cart.add(product=product, size=size, quantity=1)
    messages.success(request, f"Added {product.name} ({size}) to your cart.")
    return redirect('shop:cart_detail')

def cart_remove(request, product_id, size):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product, size)
    return redirect('shop:cart_detail')

def cart_detail(request):
    cart = Cart(request)
    for item in cart:
        # For update updates, we don't display size selector (size is locked for that item)
        item['update_quantity_form'] = CartAddProductForm(initial={
                            'quantity': item['quantity'],
                            'override': True})
    return render(request, 'shop/cart.html', {'cart': cart})

@login_required
def wishlist_toggle(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    wishlist_item, created = WishlistItem.objects.get_or_create(user=request.user, product=product)
    if not created:
        wishlist_item.delete()
        messages.info(request, f"{product.name} removed from wishlist.")
    else:
        messages.success(request, f"{product.name} added to wishlist.")
    return redirect(request.META.get('HTTP_REFERER', 'shop:product_list'))

@login_required
def wishlist_detail(request):
    wishlist_items = WishlistItem.objects.filter(user=request.user)
    return render(request, 'shop/wishlist.html', {'wishlist_items': wishlist_items})

@login_required
@require_POST
def add_review(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    form = ReviewForm(request.POST)
    if form.is_valid():
        review = form.save(commit=False)
        review.product = product
        review.user = request.user
        review.save()
        messages.success(request, "Your review has been added!")
    return redirect('shop:product_detail', slug=product.slug)

def about_us(request):
    return render(request, 'shop/about.html')
