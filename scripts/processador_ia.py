import os
import django
import sys
from pathlib import Path
from groq import Groq

# ==========================================
# 1. CONFIGURAÇÃO DO AMBIENTE DJANGO
# ==========================================
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
os.environ["DJANGO_ALLOW_ASYNC_UNSAFE"] = "true"
django.setup()

from content.models import Noticia

# ==========================================
# 2. CONFIGURAÇÃO DA GROQ (MOTOR LLAMA 3)
# ==========================================
CHAVE_GROQ = os.getenv("GROQ_API_KEY")
client = Groq(api_key=CHAVE_GROQ)

def processar_noticias_pendentes():
    # Filtra notícias que ainda estão com o texto padrão de aguardando
    pendentes = Noticia.objects.filter(
        conteudo_ia__icontains="Aguardando"
    ).exclude(conteudo_original="")

    if not pendentes:
        print("\n☕ Sem notícias pendentes para o Llama 3.")
        return

    print(f"\n🚀 --- INICIANDO MOTOR GROQ (LLAMA 3 70B) ---")
    print(f"📦 Processando {pendentes.count()} matérias...")

    for noticia in pendentes:
        print(f"\n✍️  Reescrevendo: {noticia.titulo[:60]}...")
        
        prompt = f"""
        Você é um redator sênior de tecnologia. 
        Sua tarefa é reescrever a notícia abaixo para um portal de notícias moderno.
        
        REQUISITOS:
        1. Crie um título magnético (H1).
        2. Organize o conteúdo com subtítulos (H2).
        3. Use listas (bullets) se houver dados técnicos.
        4. O tom deve ser profissional e informativo.
        5. Saída estritamente em Markdown.

        CONTEÚDO ORIGINAL:
        {noticia.conteudo_original}
        """

        try:
            # ATUALIZADO: Usando Llama 3.3 70B (O padrão atual da Groq em 2026)
            completion = client.chat.completions.create(
                model="llama-3.3-70b-versatile", # O novo nome do modelo estável
                messages=[
                    {"role": "system", "content": "Você é um assistente que escreve em Português do Brasil."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=2048,
            )
            
            texto_gerado = completion.choices[0].message.content
            
            if texto_gerado:
                noticia.conteudo_ia = texto_gerado
                noticia.publicado = True
                noticia.save()
                print(f"   ✅ Sucesso! Artigo gerado com Llama 3.3.")
            
        except Exception as e:
            print(f"   ❌ Erro na Groq: {e}")

    print("\n" + "="*50)
    print("🎯 PROCESSAMENTO FINALIZADO!")
    print("="*50 + "\n")

if __name__ == "__main__":
    processar_noticias_pendentes()