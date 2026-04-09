import os
import django
import sys
import requests
import xml.etree.ElementTree as ET
from pathlib import Path
from bs4 import BeautifulSoup

# ==========================================
# 1. CONFIGURAÇÃO DO AMBIENTE DJANGO
# ==========================================
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
os.environ["DJANGO_ALLOW_ASYNC_UNSAFE"] = "true"

django.setup()

from content.models import Noticia
from playwright.sync_api import sync_playwright
# MUDANÇA AQUI: Importamos a nova classe Stealth da versão 2.0+
from playwright_stealth import Stealth

# ==========================================
# 2. MOTOR DE EXTRAÇÃO PROFUNDA
# ==========================================
def extrair_conteudo_completo(browser, url):
    """
    Navega até a URL, aguarda o carregamento e extrai apenas o texto.
    (A página já nasce indetectável graças à injeção no browser raiz)
    """
    page = browser.new_page()

    try:
        print(f"   [+] Acessando link: {url}")
        # domcontentloaded: espera o HTML, não trava em anúncios/imagens
        page.goto(url, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(3000)
        
        soup = BeautifulSoup(page.content(), 'html.parser')
        
        # Faxina pesada no HTML
        tags_para_remover = ['script', 'style', 'aside', 'nav', 'footer', 'header', 'ins', 'ad', 'iframe', 'form']
        for tag in soup(tags_para_remover):
            tag.decompose()
            
        corpo = soup.find('div', {'class': 'tec--article__body'}) or \
                soup.find('div', {'itemprop': 'articleBody'}) or \
                soup.find('article') or \
                soup.find('main')
        
        if corpo:
            return corpo.get_text(separator='\n\n', strip=True)
        
        return "Conteúdo principal não identificado."
        
    except Exception as e:
        return f"Erro na extração do texto: {e}"
    finally:
        page.close()

# ==========================================
# 3. LÓGICA PRINCIPAL (RSS + NAVEGADOR)
# ==========================================
def run_scraper():
    RSS_URL = "https://rss.tecmundo.com.br/feed"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }

    print("\n" + "="*50)
    print("🚀 INICIANDO MOTOR DE CAPTURA PARRUDO (STEALTH v2.0+)")
    print("="*50)
    
    try:
        response = requests.get(RSS_URL, headers=headers, timeout=20)
        root = ET.fromstring(response.content)
        items = root.findall(".//item")
    except Exception as e:
        print(f"❌ Erro crítico ao ler o Feed RSS: {e}")
        return

    novas_noticias = []
    for item in items[:10]:
        titulo = item.find("title").text.strip()
        link = item.find("link").text.strip()
        
        if not Noticia.objects.filter(url_fonte=link).exists():
            novas_noticias.append({'titulo': titulo, 'link': link})

    if not novas_noticias:
        print("✅ Banco atualizado! Nenhuma matéria nova no momento.")
        print("="*50 + "\n")
        return

    print(f"🔎 Detectadas {len(novas_noticias)} novidades. Ligando o motor de extração...")

    # A MÁGICA ACONTECE AQUI: Envelopamos o Playwright com a nova API do Stealth
    with Stealth().use_sync(sync_playwright()) as p:
        browser = p.chromium.launch(headless=True)
        
        count = 0
        for news in novas_noticias:
            print(f"\n📖 Lendo: {news['titulo'][:70]}...")
            
            texto_completo = extrair_conteudo_completo(browser, news['link'])
            
            # Salvando no PostgreSQL
            Noticia.objects.create(
                titulo=news['titulo'],
                url_fonte=news['link'],
                conteudo_original=texto_completo,
                conteudo_ia="Aguardando Processamento Gemini...",
                publicado=False
            )
            print("   ✅ Matéria extraída e salva com sucesso!")
            count += 1
            
        browser.close()
        
    print("\n" + "="*50)
    print(f"🎯 CICLO CONCLUÍDO! {count} matérias prontas para a IA.")
    print("="*50 + "\n")

if __name__ == "__main__":
    run_scraper()