"""
使用者模型
"""
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """擴展的使用者模型"""
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name='電話')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='建立時間')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新時間')
    
    class Meta:
        verbose_name = '使用者'
        verbose_name_plural = '使用者'
        db_table = 'users'
    
    def __str__(self):
        return self.username





















