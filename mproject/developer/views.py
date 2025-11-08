from django.shortcuts import render , get_object_or_404
from .models import Developer
from django.http import HttpResponseRedirect
from django.urls import reverse
from .forms import ShortDeveloperForm
from task.forms import TaskForm
from django.views.generic import DetailView , ListView
from django.contrib.auth.mixins import LoginRequiredMixin
 


class IndexView(LoginRequiredMixin ,ListView):
      model = Developer
      template_name = "developer/index.html"
      context_object_name = 'developers'
      def get_context_data(self, **kwargs):
          context = super(IndexView, self).get_context_data(**kwargs)
          context['form'] = ShortDeveloperForm
          return context

class DevDetailVue(LoginRequiredMixin,DetailView):
      model = Developer
      template_name = 'developer/detail.html'
      def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Crée le formulaire pour la tâche, pré-rempli avec le développeur courant
        form = TaskForm(initial={'assignee': self.object})
        # Désactive le champ assignee pour que l'utilisateur ne puisse pas le modifier
        form.fields['assignee'].disabled = True
        context['task_form'] = form
        return context


def create(request):
      form = ShortDeveloperForm(request.POST)

      if form.is_valid():
          Developer.objects.create(
              first_name=form.cleaned_data['first_name'],
              last_name=form.cleaned_data['last_name'],
              username=form.cleaned_data['username'],

          )
      # Toujours renvoyer une HTTPResponseRedirect après avoir géré correctement
      # les données de la requête POST. Cela empêche les données d'être postée deux
      # fois si l'utilisateur clique sur le bouton précédent.
      return HttpResponseRedirect(reverse('developer:index'))


def delete(request, pk):
    developer = get_object_or_404(Developer, pk=pk)
    if request.method == "POST":
        developer.delete()
    return HttpResponseRedirect(reverse('developer:index'))
