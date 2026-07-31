from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)

    class Meta:
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.name


class Perfume(models.Model):
    # Fragrance Types/Notes for Luxury Perfumes
    FRAGRANCE_TYPES = (
        ('woody', 'Woody'),
        ('floral', 'Floral'),
        ('citrus', 'Citrus'),
        ('oriental', 'Oriental'),
        ('fresh', 'Fresh'),
    )

    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    title = models.CharField(max_length=200)
    brand = models.CharField(max_length=100, default='Aura Perfumes')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Perfume specific details
    fragrance_type = models.CharField(max_length=20, choices=FRAGRANCE_TYPES, default='fresh')
    top_notes = models.CharField(max_length=255, help_text="e.g., Bergamot, Lemon, Pepper")
    heart_notes = models.CharField(max_length=255, help_text="e.g., Lavender, Jasmine, Rose")
    base_notes = models.CharField(max_length=255, help_text="e.g., Amber, Cedarwood, Vanilla")
    volume_ml = models.IntegerField(default=100, help_text="Bottle volume in ml")
    
    description = models.TextField()
    image = models.ImageField(upload_to='perfumes/')
    stock = models.PositiveIntegerField(default=10)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} - {self.brand}"