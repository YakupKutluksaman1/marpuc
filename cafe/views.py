from django.shortcuts import render, get_object_or_404
from .models import Category, Product, HookahSubcategory, GalleryImage


def home(request):
    """Ana sayfa view'ı"""
    featured_products = Product.objects.filter(is_featured=True, is_available=True)[:6]
    categories = Category.objects.filter(is_active=True).prefetch_related('product_set')
    gallery_images = GalleryImage.objects.filter(is_active=True)
    
    context = {
        'featured_products': featured_products,
        'categories': categories,
        'gallery_images': gallery_images,
    }
    return render(request, 'cafe/home.html', context)


def menu(request):
    """Menü sayfası view'ı - Kategoriler ve ürünlerle birlikte"""
    categories = Category.objects.filter(is_active=True).prefetch_related('product_set', 'hookah_subcategories__flavors')
    # Nargile kategorisini hızlı erişim için de ayrıca çekmek istersek:
    hookah_category = categories.filter(name='Nargile').first()
    
    context = {
        'categories': categories,
        'hookah_category': hookah_category,
    }
    return render(request, 'cafe/menu.html', context)


def category_detail(request, category_id):
    """Kategori detay sayfası view'ı"""
    category = get_object_or_404(Category, id=category_id, is_active=True)
    products = Product.objects.filter(category=category, is_available=True)
    
    context = {
        'category': category,
        'products': products,
    }
    return render(request, 'cafe/category_detail.html', context)


def location(request):
    """Konum sayfası view'ı"""
    return render(request, 'cafe/location.html')
