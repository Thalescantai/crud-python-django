from django.db import models

class Livro(models.Model):
    nome = models.CharField(max_length=200)
    autor = models.CharField(max_length=200)
    qr_code = models.CharField(max_length=300, blank=True, null=True)

    def __str__(self):
        return self.nome