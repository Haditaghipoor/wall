from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializer import UserSerializer
from rest_framework import status
from rest_framework.authentication import TokenAuthentication

class UserView(APIView):
    serializer_class = UserSerializer

    def get(self,request):
        user = request.user
        serializer = UserSerializer(instance=user)
        return Response(serializer.data,status = status.HTTP_200_OK)


    def put(self,request):
        user = request.user
        serializer = UserSerializer(data=request.data,  instance=user)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status = status.HTTP_200_OK)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)




class CheckToken(APIView):
    authentication_classes = [TokenAuthentication]
    def get(self,request):
        user = request.user
        return Response({'user':user.full_name},status=status.HTTP_200_OK)
