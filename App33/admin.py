from django.contrib import admin
from .models import *

# Register your models here.

class RoleAdmin(admin.ModelAdmin) : 
    list_display = ('name', 'create_level', 'read_level', 'update_level', 'delete_level')
admin.site.register(Role, RoleAdmin)

class UserAdmin(admin.ModelAdmin) : 
    list_display = ('first_name', 'last_name')
admin.site.register(User, UserAdmin)

class AccessAdmin(admin.ModelAdmin) : 
    list_display = ('login', 'user', 'role')
admin.site.register(Access, AccessAdmin)

class AccessLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'timestamp', 'status')
    ordering = ('-timestamp',)

admin.site.register(AccessLog, AccessLogAdmin)