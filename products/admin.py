from django.contrib import admin
from .models import Category, Perfume

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    pass

@admin.register(Perfume)
class PerfumeAdmin(admin.ModelAdmin):
    # 'name' ની જગ્યાએ માત્ર 'id' અને 'price' રાખીએ જેથી એરર જતી રહે
    list_display = ('id', 'price', 'stock') if hasattr(Perfume, 'stock') else ('id', 'price')