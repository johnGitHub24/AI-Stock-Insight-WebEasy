"""
使用者序列化器
"""
from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from .models import User


class UserSerializer(serializers.ModelSerializer):
    """使用者序列化器"""
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'phone', 'date_joined', 'is_staff')
        read_only_fields = ('id', 'date_joined', 'is_staff')


class UserCreateSerializer(serializers.ModelSerializer):
    """使用者建立序列化器"""
    password = serializers.CharField(write_only=True, validators=[validate_password])
    password_confirm = serializers.CharField(write_only=True)
    
    class Meta:
        model = User
        fields = ('username', 'email', 'password', 'password_confirm', 'phone')
    
    def validate(self, attrs):
        if attrs['password'] != attrs['password_confirm']:
            raise serializers.ValidationError({'password': '密碼不一致'})
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('password_confirm')
        password = validated_data.pop('password')
        user = User.objects.create_user(**validated_data)
        user.set_password(password)
        user.save()
        return user





















