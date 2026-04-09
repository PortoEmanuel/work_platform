#!/bin/bash
echo "--- INICIANDO PIPELINE DE NOTÍCIAS ($(date)) ---"

# 1. Captura as notícias (Scraper)
docker exec -it work_django_app python scripts/hardware_scraper.py

# 2. Processa com a IA (Groq/Llama)
docker exec -it work_django_app python scripts/processador_ia_groq.py

echo "--- PIPELINE CONCLUÍDO ---"