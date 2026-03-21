from django.db import models
from django.contrib.auth.models import User


class Diretor(models.Model):
    nome = models.CharField(max_length=200)

    def __str__(self):
        return self.nome


class Filme(models.Model):
    titulo = models.CharField(max_length=200)
    ano = models.CharField(max_length=20)
    poster_url = models.URLField(blank=True, null=True)
    diretor = models.ForeignKey(Diretor, on_delete=models.CASCADE)

    usuario = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)