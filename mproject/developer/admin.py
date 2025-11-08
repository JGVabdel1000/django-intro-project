from django.contrib import admin
from .models import Developer  # importe tes modèles
from task.models import Task
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin
from .forms import DeveloperForm, DeveloperChangeForm

class TaskInline(admin.TabularInline):
    model = Task
    extra = 1

class DeveloperAdmin(UserAdmin):
      add_form = DeveloperForm
      form = DeveloperChangeForm
      model = get_user_model()
      list_display = ('first_name', 'last_name', 'username', 'is_free')
      inlines = [TaskInline]
    #   fieldsets = (
    #     (None, {'fields': ('username', 'password')}),
    #     ('Personal info', {'fields': ('first_name', 'last_name', 'email')}),
    #     ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser')}),
    # )

      add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'first_name', 'last_name', 'email', 'password1', 'password2'),
        }),
    )

      
    

admin.site.register(Developer, DeveloperAdmin)  

        