from django.shortcuts import render,get_object_or_404
from store.models import Product,Orders
from .serializer import productserializer,orderserializer
from rest_framework.response import Response
from rest_framework import status,mixins,generics,viewsets
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.pagination import PageNumberPagination,LimitOffsetPagination
from rest_framework.permissions import IsAuthenticated

# Create your views here.
# @api_view(['GET','POST'])
# def productviews(request):
#     if request.method == 'GET':
#         product = Product.objects.all()
#         serializer = productserializer(product,many = True )
#         return Response(serializer.data,status=status.HTTP_200_OK)
#     elif request.method == 'POST':
#         serializer = productserializer(data = request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=status.HTTP_201_CREATED)
#         else:
#             return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET','POST','DELETE','PUT'])
def orderviews(request,pk):
    if request.method == 'GET':
            ordered = get_object_or_404(Orders,pk=pk)
            serializer = orderserializer(ordered)
            return Response(serializer.data,status=status.HTTP_200_OK)
    elif request.method == 'POST':
         serializer = orderserializer(data = request.data)
         if serializer.is_valid():
              serializer.save()
              return Response(serializer.data,status=status.HTTP_201_CREATED)
         else:
              return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
         ordered.delete()
         return Response(status=status.HTTP_204_NO_CONTENT)  
    elif request.method == 'PUT':
         serializer = orderserializer(data = request.data)
         if serializer.is_valid():
              serializer.save()
              return Response(serializer.data,status=status.HTTP_200_OK)


#API view Class
# class productviews(APIView):     
#      def get(self,request):
#           product = Product.objects.all()
#           serializer = productserializer(product,many=True)
#           return Response(serializer.data,status=status.HTTP_200_OK)
#      def post(self,request):
#           serializer = productserializer(data = request.data)
#           if serializer.is_valid():
#                serializer.save()
#                return Response(serializer.data,status=status.HTTP_201_CREATED)
#           return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
     
# class productviews(APIView):
#      def dummy(self,pk):
#           return get_object_or_404(Product,pk=pk)
#      def get(self,request,pk):
#           pro = self.dummy(pk)
#           serializer = productserializer(pro)
#           return Response(serializer.data,status=status.HTTP_200_OK)
#      def post(self,request,pk=None):
         
#           serializer = productserializer(data = request.data)
#           if serializer.is_valid():
#                serializer.save()
#                return Response(serializer.data,status=status.HTTP_201_CREATED)
#      def put(self,request,pk):
#           pro = self.dummy(pk)
#           serializer = productserializer(instance = pro,data = request.data)
#           if serializer.is_valid():
#                serializer.save()
#                return Response(serializer.data,status=status.HTTP_200_OK) 
#           return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)   
#      def delete (self,request,pk):
#           pro = self.dummy(pk)
#           pro.delete()
#           return Response(status=status.HTTP_204_NO_CONTENT)
          



# class product(APIView):
#      def get(self,request):
#           product = Product.objects.all()
#           Serializer = productserializer(product,many = True)
#           return Response(Serializer.data,status=status.HTTP_200_OK)   
    #  def post(self,request):
    #       serializer = productserializer(data = request.data)
    #       if serializer.is_valid():
    #            serializer.save()
    #            return Response(serializer.data,status=status.HTTP_201_CREATED)  

#mixins
# class product(mixins.CreateModelMixin,mixins.ListModelMixin,generics.GenericAPIView):
#      queryset = Product.objects.all()
#      serializer_class = productserializer
#      def get(self,request):
#           return self.list(request)
#      def post(self,request):
#           return self.create(request)

# class productviews(mixins.CreateModelMixin,mixins.ListModelMixin,mixins.RetrieveModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView,mixins.UpdateModelMixin):
#      queryset = Product.objects.all()
#      serializer_class = productserializer
#      def get(self,request,pk):
#           return self.retrieve(request,pk)
#      def post(self,request,pk):
#           return self.create(request,pk)
#      def put(self,request,pk):
#           return self.update(request,pk)
#      def delete(self,request,pk):
#           return self.destroy(request,pk)
#generics
# class product(generics.ListCreateAPIView,):
#      queryset = Product.objects.all()
#      serializer_class = productserializer

# class productviews(generics.RetrieveUpdateDestroyAPIView,generics.CreateAPIView):
#      queryset = Product.objects.all()
#      serializer_class = productserializer


#viewsets.viewset
# class productviews(viewsets.ViewSet):
#      def list(self,request):
#           product = Product.objects.all()
#           serializer = productserializer(product,many = True)
#           return Response(serializer.data)
#      def create(self,request):
#           serializer = productserializer(data = request.data)
#           if serializer.is_valid():
#                serializer.save()
#                return Response(serializer.data,status=status.HTTP_201_CREATED)
#           return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
#      def retrieve(self,request,pk):
#           product = get_object_or_404(Product,pk=pk)
#           serializer = productserializer(product)   
#           return Response(serializer.data,status=status.HTTP_200_OK)
#      def update(self,request,pk):
#           product = get_object_or_404(Product,pk=pk)
#           serializer = productserializer(product,data = request.data)
#           if serializer.is_valid():
#                serializer.save()
#                return Response(serializer.data,status=status.HTTP_200_OK)

          

#      def delete(self,request,pk):
#           product = get_object_or_404(Product,pk=pk)
#           product.delete()
#           return Response(status=status.HTTP_204_NO_CONTENT)

class productviews(viewsets.ModelViewSet):
     permission_classes = [IsAuthenticated]
     queryset = Product.objects.all()
     serializer_class = productserializer
     filter_backends = [SearchFilter,DjangoFilterBackend]
     search_fields = ['name']
     filterset_fields = ['price']
     pagination_class = LimitOffsetPagination



    






