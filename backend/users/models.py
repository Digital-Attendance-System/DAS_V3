from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

ROLE_CHOICES = [
    ('ADMIN','Admin'),
    ('HEAD_TEACHER','HeadTeacher'),
    ('TEACHER','Teacher'),
    ('PARENT','Parent')

]

class UserProfile(User):
    role = models.CharField(max_length=30,choices=ROLE_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'User Profile'

    def __str__(self):
        return f"{self.get_full_name()} ({self.get_role_display()})" 

    