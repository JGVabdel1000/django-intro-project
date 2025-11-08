from django.contrib import admin
from .models import Task
@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'description')
    actions =['unsign_selected_tasks']
    
    def unsign_selected_tasks(self, request, queryset):
        updated_count = queryset.update(assignee=None)
        self.message_user(request, f"{updated_count} tasks were unsigned.")
