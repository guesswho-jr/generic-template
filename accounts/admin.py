from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as base
from .models import UserProfile

admin.site.register(UserProfile, base)