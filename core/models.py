from django.db import models
from django.conf import settings


class Pessoal(models.Model):
    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='perfil',
        null=True,
        blank=True,
    )

    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    curso = models.CharField(max_length=100)
    periodo = models.CharField(max_length=20)
    email = models.EmailField()
    git = models.URLField()
    linkedin = models.URLField()
    imagem = models.URLField(blank=True)

    def __str__(self):
        return self.nome