from django.shortcuts import render
from django.contrib.auth import authenticate,get_user_model
from rest_framework.views import APIView
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from django.contrib.auth import get_user

# Create your views here.
User = get_user_model()  

class loginApiview(APIView):
    def post(self,request):
        username = request.data.get('username')
        password = request.data.get('password')
        if not username or not password:
            return Response({'errors':'username and password required'},status=status.HTTP_400_BAD_REQUEST)
        user = authenticate(request=request,username=username,password=password)
        if user is not None:
            token,create = Token.objects.get_or_create(user=user)
            return Response({'token':token.key},status=status.HTTP_201_CREATED)
        return Response({'errors':'invalid credentials'},status=status.HTTP_401_UNAUTHORIZED)



class registerview(APIView):
    
    permission_classes = [AllowAny]
    def post(self,request):
        username = request.data.get('username')
        password = request.data.get('password')
        if not username or not password:
            return Response({'errors':'username and password required'},status=status.HTTP_400_BAD_REQUEST)
        if User.objects.filter(username=username).exists():
            return Response({'errors':'user already exists '},status=status.HTTP_400_BAD_REQUEST)
        user = User.objects.create_user(username=username,password=password)
      
        return Response({'message':'user created'},status=status.HTTP_201_CREATED)
        

        

