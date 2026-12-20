from django.shortcuts import render,get_object_or_404,redirect
from .models import Product,Category,Orders,order_items,cart,cart_items,dummy,feedbackform
from .form import feed_backform,addproduct
from django.contrib.auth import login,logout
from django.contrib.auth.forms import AuthenticationForm,UserCreationForm
from django.contrib import auth
from django.contrib.auth.decorators import login_required,permission_required
from rest_framework.permissions import IsAuthenticated

# Create your views here.

def product(request):
    if request.method == 'GET':
        app = Product.objects.all()
        context ={
            'app':app
        }
        return render(request,'product.html',context)
def homepage(request):
    if request.method == 'POST':  
                form = feed_backform(request.POST)
                if form.is_valid():
                    form.save()
                    return redirect('homepage')
                else:
                     print(form.errors)
    else:
        form = feed_backform()

    context = {
                'form':form
            }
    return render(request,'homepage.html',context)


def cateogry(request):
    
    cat = Category.objects.all()
    context = {
                'cateogry':cat
            }

    
    return render(request,'category.html',context)

def dummyViews(request):
    drum = dummy.objects.all()
    context = {
        'drum':drum
    }
    return render(request,'dummy.html',context)


def cartViews(request):
    my_cart = cart.objects.all()
    my_items = cart_items.objects.all()

    context = {
        'my_cart':my_cart,
        'my_items':my_items
        
        
    }
    return render(request,'cart.html',context)


def cartitemviews(request):
    items = cart_items.objects.all()
  
    
    context = {
        'items':items,
        
    }
    return render (request,'cartitem.html',context)

@login_required
def orderviews(request):
    if request.method =='GET':
        order = Orders.objects.all()
        context = {
            'order':order
        }
        return render(request,'order.html',context)

@login_required
@permission_required('store.view_order_items',raise_exception=True)
def orderedviews(request):
    views = order_items.objects.all()
    context = {
        'views':views
    }    
    return render(request,'orderedviews.html',context)


def home(request):
    if request.method == 'POST':
        form = feed_backform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('homepage')
        else:
             print(form.errors)
    else:
        form = feed_backform()
    context = {
        'form':form
    }
    return render(request,'form.html',context)


def login_views(request):
     if request.method == 'POST':
          form = AuthenticationForm(request,request.POST)
          if form.is_valid():
               login(request,form.get_user())
               next_url = request.GET.get('next') or 'homepage'
               return redirect(next_url)
     else:
          form = AuthenticationForm(request)    

     context = {
          'form':form 
     }      
     return render(request,'loggin.html',context)



def loggout_views(request):
     if request.method =='POST':
          logout(request)
          return redirect('homepage')

def registeruser(request):
     if request.method =='POST':
          form = UserCreationForm(request.POST)
          if form.is_valid():
               form.save()
               return redirect('homepage')
     form = UserCreationForm()


     context ={
          'form':form
     }    
     return render(request,'register.html',context)    


def add_product(request):
     if request.method == 'POST':
          form = addproduct(request.POST)
          if form.is_valid():
               form.save()
               redirect('product')
     else:  
          if request.method =='GET':
                form = addproduct()
                
         
                
     
     context = {
          'addproduct':form
     }         
     return render(request,'productform.html',context)
     

def delete_product(request,pk):
     if request.method == 'POST':
          product = get_object_or_404(Product,pk=pk)
          product.delete()
          return redirect('product')
                    
       
               

       