# from django.contrib import admin
# from rest_framework_simplejwt.token_blacklist.models import BlacklistedToken, OutstandingToken
# from authication.models import User

# @admin.register(User)
# class UserAdmin(admin.ModelAdmin):
#     list_display = ('id', 'name', 'lastname', 'email', 'country', 'is_active', 'is_staff')

# admin.site.register(BlacklistedToken)
# admin.site.register(OutstandingToken)
# accounts/admin.py

from django.contrib import admin
from authication.models import User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'lastname', 'email', 'country', 'is_active', 'is_staff')


# 👇 Import AFTER registering your own models
try:
    from rest_framework_simplejwt.token_blacklist.models import BlacklistedToken, OutstandingToken
    admin.site.register(OutstandingToken)
    admin.site.register(BlacklistedToken)
except Exception:
    pass
