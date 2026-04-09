#!/bin/bash

echo "--- 1. VERIFICANDO CONTAINERS ---"
docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}" | grep -E "work_django_app|nginx-proxy-manager"

echo -e "\n--- 2. TESTE INTERNO (DJANGO DIRETO) ---"
# Testa se o Django responde na porta que mapeamos
curl -I -s http://localhost:8001 | grep "HTTP/" || echo "FALHA: Django não responde na 8001"

echo -e "\n--- 3. TESTE NGINX PROXY MANAGER (INTERNO) ---"
# Testa se o NPM está ouvindo na porta 80 localmente
curl -I -s -H "Host: work.groupporto.com.br" http://localhost:80 | grep "HTTP/" || echo "FALHA: NPM não responde pelo domínio"

echo -e "\n--- 4. TESTE DE REDE LOCAL (IP DO SERVIDOR) ---"
IP_LOCAL=$(hostname -I | awk '{print $1}')
curl -I -s http://$IP_LOCAL:8001 | grep "HTTP/" || echo "FALHA: Porta 8001 bloqueada no Firewall ou fechada"

echo -e "\n--- 5. VERIFICANDO PORTAS ABERTAS (NETSTAT) ---"
sudo netstat -tpln | grep -E "80|8001|443"

echo -e "\n--- 6. TESTE DE CONEXÃO EXTERNA (IP PÚBLICO) ---"
IP_EXTERNO=$(curl -s -4 icanhazip.com)
echo "Seu IP externo: $IP_EXTERNO"
curl -I -s --connect-timeout 5 http://$IP_EXTERNO | grep "HTTP/" || echo "FALHA: IP externo inacessível (Roteador ou CGNAT)"

