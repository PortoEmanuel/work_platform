from django.contrib import admin
from .models import Noticia

@admin.register(Noticia)
class NoticiaAdmin(admin.ModelAdmin):
    # Colunas que vão aparecer na listagem
    list_display = ('titulo', 'data_criacao', 'publicado')
    
    # Filtros na lateral direita
    list_filter = ('publicado', 'data_criacao')
    
    # Campo de busca
    search_fields = ('titulo', 'conteudo_original')
    
    # Cria o slug automaticamente enquanto você digita o título (opcional, mas ajuda)
    prepopulated_fields = {'slug': ('titulo',)}