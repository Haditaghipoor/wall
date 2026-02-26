from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Ad
from .serializers import AdSerializer

class AdListView(APIView):
    def get(self,request):
        queryset = Ad.objects.filter(is_public=True)
        serializer = AdSerializer(instance=queryset,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
