from django.shortcuts import get_object_or_404, render

from django.contrib.auth.mixins import LoginRequiredMixin , PermissionRequiredMixin

from .forms import TaskForm
from .models import Task , Developer
from django.views.generic import DetailView , ListView
from django.http import HttpResponseRedirect
from django.urls import reverse

# Create your views here.
class IndexView(LoginRequiredMixin,PermissionRequiredMixin,ListView):
      model = Task
      template_name = "task/index.html"
      context_object_name = 'tasks'
      permission_required = 'task.task_management'

      def get_context_data(self, **kwargs):
          context = super(IndexView, self).get_context_data(**kwargs)
          context['form'] = TaskForm
          return context


def create(request, developer_id=None):
    form = TaskForm(request.POST)
    if form.is_valid():
        task = form.save(commit=False)
        # Si un developer_id est passé, assigner la tâche à ce développeur
        if developer_id:
            task.assignee = get_object_or_404(Developer, id=developer_id)
        task.save()
    return HttpResponseRedirect(reverse('task:index'))
def delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        task.delete()
    return HttpResponseRedirect(reverse('task:index'))
