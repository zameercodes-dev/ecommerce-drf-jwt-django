from rest_framework import serializers
from store.models import Product,Orders

class productserializer(serializers.ModelSerializer):
    class Meta :
        model = Product
        fields = ['name','slug','description','price',]
class orderserializer(serializers.ModelSerializer):
    class Meta : 
        model = Orders
        fields = '__all__'        