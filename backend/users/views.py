from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError, InvalidToken
from .serializers import LoginSerializer
import logging

logger = logging.getLogger(__name__)


class LoginView(TokenObtainPairView):
    permission_classes = [AllowAny]
    serializer_class = LoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)

        try:
            serializer.is_valid(raise_exception=True)
        except TokenError as e:
            raise InvalidToken(e.args[0])
        except Exception:
            logger.info(
                'Failed login attempt | IP: %s | email: %s',
                request.META.get('REMOTE_ADDR'),
                request.data.get('email', 'unknown'),
            )
            return Response(
                {'error': 'Invalid credentials. Please try again.'},
                status=status.HTTP_401_UNAUTHORIZED,
            )

        data = serializer.validated_data

        logger.info(
            'Successful login | IP: %s | user: %s',
            request.META.get('REMOTE_ADDR'),
            data.get('user', {}).get('email', 'unknown'),
        )

        return Response(
            {
                'access': data['access'],
                'refresh': data['refresh'],
                'user': data['user'],
            },
            status=status.HTTP_200_OK,
        )


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):
        refresh_token = request.data.get('refresh')

        if not refresh_token:
            return Response(
                {'error': 'Refresh token is required.'},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            token = RefreshToken(refresh_token)
            token.blacklist()  
        except TokenError:
            return Response(
                {'error': 'Token is invalid or already expired.'},
                status=status.HTTP_400_BAD_REQUEST,
            )

        logger.info(
            'User logged out | IP: %s | user_id: %s',
            request.META.get('REMOTE_ADDR'),
            request.user.id,
        )

        return Response(
            {'message': 'Logout successful.'},
            status=status.HTTP_200_OK,
        )