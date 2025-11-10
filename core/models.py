from django.db import models
from django.urls import reverse

class Author(models.Model):
    nome = models.CharField(max_length=120)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Book(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.ForeignKey(Author, on_delete=models.CASCADE)
    publicacao = models.DateField(null=True, blank=True)
    isbn = models.CharField(max_length=20, unique=True)
    paginas = models.PositiveIntegerField(null=True, blank=True)
    sumario = models.TextField(blank=True)

    def __str__(self):
        return f"{self.titulo} ({self.autor})"

# Função reverse: https://docs.djangoproject.com/pt-br/5.2/ref/urlresolvers/
    def get_absolute_url(self):
        return reverse('book-detail', args=[self.id])
