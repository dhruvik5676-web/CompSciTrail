
from rest_framework import generics
from rest_framework.permissions import AllowAny
from apps.accounts.serializers import StudentRegistrationSerializer
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.generics import RetrieveAPIView
from rest_framework.permissions import IsAuthenticated
from apps.accounts.serializers import StudentProfileSerializer
from rest_framework.authentication import TokenAuthentication
from rest_framework.views import APIView
from rest_framework.authtoken.models import Token
from rest_framework import generics
from apps.accounts.models import Enrollment
from apps.accounts.serializers import EnrollmentSerializer



class StudentRegistrationAPIView(generics.CreateAPIView):

    serializer_class = StudentRegistrationSerializer
    permission_classes = [AllowAny]
class StudentLoginAPIView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        username = request.data.get('username')
        password = request.data.get('password')

        user = authenticate(
            username=username,
            password=password
        )

        if user is not None:

            token, created = Token.objects.get_or_create(
                user=user
            )

            return Response({
                'message': 'Login successful',
                'token': token.key,
                'username': user.username
            }, status=status.HTTP_200_OK)

        return Response({
            'error': 'Invalid username or password'
        }, status=status.HTTP_400_BAD_REQUEST)
class StudentProfileAPIView(RetrieveAPIView):

    serializer_class = StudentProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user
    
class StudentLogoutAPIView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        request.user.auth_token.delete()

        return Response({
            'message': 'Logout successful'
        }, status=status.HTTP_200_OK)
class StudentEnrolledCoursesAPIView(generics.ListAPIView):
    serializer_class = EnrollmentSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Enrollment.objects.filter(
            student=self.request.user
        ).select_related('course')    

