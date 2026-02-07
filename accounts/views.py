from django.shortcuts import render
from rest_framework import generics, status, permissions
from . models import *
from . serializers import *
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework.exceptions import ValidationError

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

class ProfileView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        serializers = ProfileSerializer(request.user.profile)
        return Response(serializers.data)
    
    def post(self, request):
        serializers = ProfileSerializer(
            request.user.profile, data=request.data, partial=True
        )
        serializers.save()
        return Response(serializers.data)
    
class PasswordChangeView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def post(self, request):
        try:
            serializer = PasswordChangeSerializer(data=request.data, context={"request":request})
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response(
                {"detail": "Password updated successfully"},
                status=status.HTTP_200_OK
            )
        except ValidationError as e:
            return Response({"errors": e.detail}, status=status.HTTP_400_BAD_REQUEST)

class LogoutView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        refresh_token = request.data.get('refresh')
        if not refresh_token:
            return Response({"detail":"Refresh Token is Required"})
        try:
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({"detail":"Logout Successfully"}, status=status.HTTP_205_RESET_CONTENT)
        
        except TokenError:
            return Response({"detail":"Invalid Token"}, status=status.HTTP_400_BAD_REQUEST)
