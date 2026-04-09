#!/bin/bash

# Cores para o relatório
AZUL='\033[1;34m'
VERDE='\033[1;32m'
AMARELO='\033[1;33m'
RESET='\033[0m'

clear
echo -e "${AZUL}======================================================${RESET}"
echo -e "${AZUL}   🔍 DIAGNÓSTICO DO PROJETO: WORK PLATFORM          ${RESET}"
echo -e "${AZUL}======================================================${RESET}"

echo -e "\n${VERDE}[1] CONTAINERS DOCKER ATIVOS:${RESET}"
docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"

echo -e "\n${VERDE}[2] ESTRUTURA DE PASTAS (RESUMO):${RESET}"
ls -R | grep ":$" | sed -e 's/:$//' -e 's/[^-][^\/]*\//--/g' -e 's/^/   /'

echo -e "\n${VERDE}[3] ARQUIVOS CRÍTICOS DO PROJETO:${RESET}"
# Verifica se os arquivos essenciais existem
files=("core/settings.py" "content/views.py" "scripts/processador_ia_groq.py" "executar_pipeline.sh" "docker-compose.yml")
for f in "${files[@]}"; do
    if [ -f "$f" ]; then
        echo -e "   ✅ $f - OK"
    else
        echo -e "   ❌ $f - NÃO ENCONTRADO!"
    fi
done

echo -e "\n${VERDE}[4] PERMISSÕES DE EXECUÇÃO (.sh):${RESET}"
ls -lh *.sh | awk '{print "   " $9 " -> " $1}'

echo -e "\n${VERDE}[5] DEPENDÊNCIAS NO REQUIREMENTS.TXT:${RESET}"
if [ -f requirements.txt ]; then
    cat requirements.txt | sed 's/^/   /'
else
    echo -e "   ⚠️ Alerta: requirements.txt não encontrado!"
fi

echo -e "\n${VERDE}[6] STATUS DO DJANGO (ÚLTIMOS LOGS):${RESET}"
docker logs --tail 8 work_django_app | sed 's/^/   /'

echo -e "\n${AZUL}======================================================${RESET}"
echo -e "Relatório finalizado às: $(date)"
