from rest_framework import status
from rest_framework.views import APIView
from rest_framework.generics import CreateAPIView
from rest_framework.response import Response
from .serializers import UserRegistrationSerializer, UserLoginSerializer

class UserRegistrationView(CreateAPIView):
    
    serializer_class = UserRegistrationSerializer


class UserLoginView(APIView):
  
    def post(self, request):
        serializer = UserLoginSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            return Response(serializer.validated_data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)