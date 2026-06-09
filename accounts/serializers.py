from rest_framework import serializers
from .models import User

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only = True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def create(self, obj):
        user = User.objects.create_user(
            username = obj['username'],
            password = obj['password'],
            email = obj['email']
        )

        return user