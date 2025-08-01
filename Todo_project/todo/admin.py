from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from .models import Todo
# Unregister default User admin
admin.site.unregister(User)

# Extend UserAdmin to customize list display
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff')

# Register the updated UserAdmin
admin.site.register(User, CustomUserAdmin)


@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    list_display = ['title', 'user', 'status', 'date', 'priority']
    list_filter = ['status', 'priority', 'date']
    search_fields = ['title', 'user__username', 'date']


