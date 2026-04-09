from django.shortcuts import render, get_object_or_404
from .models import Noticia
import markdown

def lista_noticias(request):
    # Pega apenas as que a IA já processou e marcou como publicado
    noticias = Noticia.objects.filter(publicado=True).order_by('-data_criacao')
    return render(request, 'content/lista.html', {'noticias': noticias})

def detalhe_noticia(request, pk):
    noticia = get_object_or_404(Noticia, pk=pk)
    
    # Converte o Markdown da IA para HTML
    noticia.conteudo_ia = markdown.markdown(noticia.conteudo_ia)
    
    return render(request, 'content/detalhe.html', {'noticia': noticia})