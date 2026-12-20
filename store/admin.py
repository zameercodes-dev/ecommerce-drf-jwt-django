from django.contrib import admin
from .models import Category,Product,cart,cart_items,Orders,order_items,dummy

class product_admin(admin.ModelAdmin):
    list_display = ['name','slug','stock']

class cart_Admin(admin.ModelAdmin):
    list_display = ['user','created_at','updated_at',] 

class cart_itemAdmin(admin.ModelAdmin):
    list_display = ['name','products','quantity']


class orderAdmin(admin.ModelAdmin):
    list_display = ['user','status','created_at']  

class order_listAdmin(admin.ModelAdmin):
    list_display = ['name','product','quality','ordered_at']      



# Register your models here.
admin.site.register(Category)
admin.site.register(cart,cart_Admin)
admin.site.register(cart_items,cart_itemAdmin)
admin.site.register(Product,product_admin)
admin.site.register(Orders,orderAdmin)
admin.site.register(order_items,order_listAdmin)
admin.site.register(dummy)
