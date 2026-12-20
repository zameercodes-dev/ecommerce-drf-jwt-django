from django.db import models
from django.conf import settings


# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100,unique=True)
    slug = models.SlugField(max_length=100,unique=True)
    description = models.CharField(max_length=100,blank=True)
    class Meta :
            verbose_name_plural = "Categories"
    def __str__(self):
        return f'{self.name}'   

class Product(models.Model):
    category = models.ForeignKey(Category,on_delete=models.SET_NULL,null=True,blank=True,related_name="products")
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.SET_NULL,blank=True,null=True)    
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10,decimal_places=2,)
    stock = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to='products/',blank=True,null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return f'{self.name}      |               {self.slug}'


class cart(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='carts')
    created_at = models.DateTimeField(auto_now_add=True)  
    updated_at = models.DateTimeField(auto_now=True)  
    def __str__(self):
        return f'{self.user}'

class cart_items(models.Model):
   name = models.ForeignKey(cart,on_delete=models.CASCADE,related_name='items')
   products = models.ForeignKey(Product,on_delete=models.CASCADE)
   quantity = models.PositiveIntegerField(default=1)
   def __str__(self):
       return f'{self.products} {self.quantity}'
   class Meta:
        verbose_name_plural = 'cart_items'

class Orders(models.Model):   
    STATUS_CHOICES=   [
            ("pending", "Pending"),
            ("paid", "Paid"),
            ("shipped", "Shipped"),
            ("delivered", "Delivered"),
            ("cancelled", "Cancelled"),
            ("returned","returned"),
        ]
  
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='orders')
    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default='pending')
    total_amount = models.DecimalField(max_digits=10,decimal_places=2,default=0)
    shipping_address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        verbose_name_plural = 'orders'
    def __str__(self):
             
             return f'{self.user} // {self.status}'
       
        
    


class order_items(models.Model):
    name = models.ForeignKey(Orders,on_delete=models.CASCADE,related_name='items')
    product = models.ForeignKey(Product,on_delete=models.SET_NULL,null=True)
    unit_price = models.DecimalField(max_digits=10,decimal_places=2)
    quality = models.PositiveIntegerField(default=1)
    ordered_at = models.DateTimeField(auto_now_add=True)
    class Meta:
            verbose_name_plural = 'order_items'

class dummy (models.Model):
     ok = models.TextField()
     
     class Meta :
                 verbose_name_plural = "dummy"


class feedbackform(models.Model):
    username = models.CharField(max_length=100)
    phone = models.PositiveIntegerField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
         return self.username

            

    
        