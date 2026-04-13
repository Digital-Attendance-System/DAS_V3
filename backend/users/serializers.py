from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import UserProfile,User
from django.db import models
from django.contrib import auth
from rest_framework.exceptions import AuthenticationFailed
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.contrib.auth.signals import user_logged_in


class RegisterSerializer(serializers.ModelSerializer):
    User = get_user_model()

    class Meta:
       # model = UserSession
        fields = ['first_name','last_name','email','password','role']



class LoginSerializer(TokenObtainPairSerializer):

    
    def validate(self, attrs):

        try:
            data = super().validate(attrs)
        except Exception:
            raise AuthenticationFailed('Invalid credentials. Please try again.')

        user = self.user

        if not user.is_active:
            raise AuthenticationFailed('Invalid credentials. Please try again.')

        try:
            profile = UserProfile.objects.get(pk=user.pk)
        except UserProfile.DoesNotExist:
            raise AuthenticationFailed('Invalid credentials. Please try again.')

        # signal after token generation
        user_logged_in.send(
            sender=user.__class__,  
            request=self.context.get('request'),
            user=user,
        )

        data['user'] = {
            'id': str(user.id),
            'email': user.email,
            'name': user.get_full_name(),
            'role': profile.role,
            'role_display': profile.get_role_display(),
        }

        return data
            
            

