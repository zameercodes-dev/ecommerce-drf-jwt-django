from django import forms
from .models import feedbackform,Product

class feed_backform(forms.ModelForm):
    class Meta :
        model = feedbackform
        fields = '__all__'
class addproduct(forms.ModelForm):
    class Meta :
        model = Product
        fields = ['name','slug','description','price','image']  