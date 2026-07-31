from django.shortcuts import render, get_object_or_404
from .models import Category, Perfume

def home(request):
    # ૧. અવેલેબલ પર્ફ્યુમ્સ મેળવો
    try:
        featured_perfumes = Perfume.objects.filter(is_available=True)[:6]
    except Exception:
        featured_perfumes = Perfume.objects.all()[:6]
        
    categories = Category.objects.all()
    context = {
        'featured_perfumes': featured_perfumes,
        'categories': categories,
    }
    return render(request, 'home.html', context)


def perfume_list(request):
    try:
        perfumes = Perfume.objects.filter(is_available=True)
    except Exception:
        perfumes = Perfume.objects.all()
        
    categories = Category.objects.all()
    
    # Category & Fragrance Type ફિલ્ટરિંગ
    category_slug = request.GET.get('category')
    fragrance_type = request.GET.get('fragrance')

    if category_slug:
        perfumes = perfumes.filter(category__slug=category_slug)
    
    if fragrance_type:
        perfumes = perfumes.filter(fragrance_type=fragrance_type)

    context = {
        'perfumes': perfumes,
        'categories': categories,
    }
    return render(request, 'products/product_list.html', context)


def perfume_detail(request, pk):
    perfume = get_object_or_404(Perfume, pk=pk)
    
    # સંબંધિત પર્ફ્યુમ્સ
    if perfume.category:
        related_perfumes = Perfume.objects.filter(category=perfume.category).exclude(id=pk)[:4]
    else:
        related_perfumes = Perfume.objects.exclude(id=pk)[:4]
    
    context = {
        'perfume': perfume,
        'related_perfumes': related_perfumes,
    }

    return render(request, 'products/product_detail.html', context)


def about_page(request):
    return render(request, 'about.html')


def contact_page(request):
    return render(request, 'contact.html')