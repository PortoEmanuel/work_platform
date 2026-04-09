import os
import django
import sys
from pathlib import Path
from groq import Groq

# 1. Configuração Django
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
os.environ["DJANGO_ALLOW_ASYNC_UNSAFE"] = "true"
django.setup()

from content.models import Noticia

# 2. Configuração Groq
CHAVE_GROQ = os.getenv("GROQ_API_KEY")
client = Groq(api_key=CHAVE_GROQ)

def processar_noticias_pendentes():
    # Filtra o que está aguardando
    pendentes = Noticia.objects.filter(
        conteudo_ia__icontains="Aguardando"
    ).exclude(conteudo_original="")

    if not pendentes:
        print("\n☕ Sem notícias pendentes para a IA.")
        return

    print(f"\n🚀 --- INICIANDO MOTOR GROQ (LLAMA 3.3 70B) ---")

    for noticia in pendentes:
        print(f"\n✍️  Reescrevendo: {noticia.titulo[:60]}...")
        
        prompt = f"""
        Você é um redator sênior de tecnologia. 
        Reescreva a notícia abaixo para um portal moderno.
        Use H1 para título, H2 para subtítulos e Markdown.
        Linguagem: Português do Brasil.

        CONTEÚDO ORIGINAL:
        {noticia.conteudo_original}
        """

        try:
            completion = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": "Você é um assistente que escreve em Português do Brasil."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
            )
            
            texto_gerado = completion.choices[0].message.content
            
            if texto_gerado:
                noticia.conteudo_ia = texto_gerado
                noticia.publicado = True
                noticia.save()
                print(f"   ✅ Sucesso! Artigo salvo no banco.")
            
        except Exception as e:
            print(f"   ❌ Erro na Groq: {e}")

if __name__ == "__main__":
    processar_noticias_pendentes()