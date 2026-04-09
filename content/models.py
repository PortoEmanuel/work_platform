from django.db import models
from django.utils.text import slugify

class Noticia(models.Model):
    titulo = models.CharField(max_length=200)
    slug = models.SlugField(max_length=255, unique=True, blank=True)
    conteudo_original = models.TextField(help_text="Texto bruto capturado pelo robô")
    conteudo_ia = models.TextField(help_text="Texto reescrito para evitar plágio")
    url_fonte = models.URLField(max_length=500)
    link_afiliado = models.URLField(max_length=500, blank=True, null=True)
    imagem_capa = models.ImageField(upload_to='noticias/', blank=True, null=True)
    data_criacao = models.DateTimeField(auto_now_add=True)
    publicado = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.titulo)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.titulo