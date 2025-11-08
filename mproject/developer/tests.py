from django.test import TestCase
from .models import Developer, Task  
from django.urls import reverse

class DeveloperModelTests(TestCase):
    def setUp(self):
      Developer.objects.create(first_name="Sébastien", last_name="Drobisz")

    def test_is_free_with_no_tasks(self):
        """
        is_free() returns True for a developer with no tasks.
        """
        dev = Developer.objects.get(first_name="Sébastien")
        self.assertIs(dev.is_free(), True)

    def test_is_free_with_one_task(self):
        """
        is_free() returns False for a developer with at least one task.
        """
        dev = Developer.objects.get(first_name="Sébastien")
        dev.tasks.create(title="cours Django", description="Faire le cours sur Django")
        self.assertIs(dev.is_free(), False)


class DeveloperIndexViewTests(TestCase):
    def test_no_developers(self):
        """
        If no developers exist, an appropriate message is displayed.
        """
        response = self.client.get(reverse('developer:index'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Il n'y a aucun développeur enregistré !")
        self.assertQuerySetEqual(response.context['developers'], [])

    def test_one_developer(self):
    
        dev = Developer.objects.create(
            first_name="Jonathan",
            last_name="Lechien")
        response = self.client.get(reverse('developer:index'))
        self.assertEqual(response.status_code, 200)
        self.assertQuerySetEqual(response.context['developers'],
            [dev])
        self.assertContains(response, dev.first_name)


class DevDetailView(TestCase):
    def test_existing_developer(self):
        """
        The detail view of a developer displays the developer's text.
        """
        dev = Developer.objects.create(
            first_name="Jonathan",
            last_name="Lechien")
        url = reverse('developer:detail', args=(dev.id,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['developer'], dev)
        self.assertContains(response, dev.first_name)
        self.assertContains(response, dev.last_name)

    def test_non_existing_developer(self):
        """
        The detail view of a non existing developer should return 404 status_code response.
        """
        url = reverse('developer:detail', args=(1,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)
        
        
        
class DeveloperDeleteViewTests(TestCase):
    def setUp(self):
        self.dev = Developer.objects.create(first_name="Alice", last_name="Dupont")

    def test_delete_existing_developer(self):
        url = reverse('developer:delete', args=(self.dev.id,))
        # On envoie une requête POST pour supprimer
        response = self.client.post(url)
        # Après suppression, redirection vers l'index
        self.assertRedirects(response, reverse('developer:index'))
        # Vérifie que le développeur a bien été supprimé
        self.assertFalse(Developer.objects.filter(id=self.dev.id).exists())

    def test_delete_non_existing_developer(self):
        url = reverse('developer:delete', args=(999,))
        response = self.client.post(url)
        # Comme l'objet n'existe pas, Django renvoie 404
        self.assertEqual(response.status_code, 404)
