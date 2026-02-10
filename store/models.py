from django.db import models
from category.models import Category
from django.urls import reverse

# Create your models here.
class Product(models.Model):
    product_name    = models.CharField(max_length=200, unique=True)
    slug            = models.SlugField(max_length=200, unique=True, allow_unicode=True)
    description     = models.TextField(max_length=500, blank=True)
    price           = models.DecimalField(max_digits=10, decimal_places=2)
    images          = models.ImageField(upload_to='photos/products')
    stock           = models.PositiveIntegerField()
    is_available    = models.BooleanField(default=True)
    created_date    = models.DateTimeField(auto_now_add=True)
    modified_date   = models.DateTimeField(auto_now=True)   
    
    category        = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="products")
    
    
    class Meta:
        ordering = ['-created_date']
        verbose_name = "Product"
        verbose_name_plural = "Products"
        
        
    def get_url(self):
        return reverse('product_detail', args=[self.category.slug, self.slug])
    
    
    def __str__(self):
        return self.product_name