# 🚀 Work Platform - Automação B2B & IA

Plataforma inteligente de extração de dados e geração de conteúdo automatizado. O sistema monitora nichos específicos (como hardware), processa informações via IA (Groq/Llama 3) e publica em um portal web dinâmico.

## 🏗️ Arquitetura Técnica
- **Backend:** Django (Python) rodando em Docker.
- **Banco de Dados:** PostgreSQL (Persistência de notícias e logs).
- **Processamento de IA:** Groq Cloud API (Llama 3.3) para curadoria e redação.
- **Infraestrutura:** Servidor Linux (Mint/Debian) com acesso remoto via Tailscale.
- **Exposição:** Cloudflare Tunnel (Acesso seguro via work.groupporto.com.br).

## 📂 Organização do Projeto
- `content/`: App Django responsável pelo portal de notícias.
- `scripts/`: Motores de scraping (Selenium/Playwright) e integração com Groq.
- `templates/`: Interface do usuário focada em legibilidade e tecnologia.
- `check_projeto_total.sh`: Script de diagnóstico do ecossistema.

## 🚀 Como Executar
1. Configure as chaves no arquivo `.env`:
   \`\`\`env
   GROQ_API_KEY=sua_chave_aqui
   DATABASE_URL=postgres://user:pass@db:5432/work
   \`\`\`
2. Suba o ambiente:
   \`\`\`bash
   docker-compose up -d --build
   \`\`\`
3. Verifique a saúde do sistema:
   \`\`\`bash
   ./check_projeto_total.sh
   \`\`\`

## 🛠️ Pipeline de Conteúdo
O pipeline automatizado executa as seguintes etapas:
1. **Scraping:** Coleta de novidades em portais de tecnologia.
2. **IA Processing:** Resumo e tradução criativa com Groq.
3. **Publishing:** Inserção automática no banco de dados Django.

---
*Desenvolvido por **Emanuel Porto** - Foco em Automação e Sistemas Web.*
