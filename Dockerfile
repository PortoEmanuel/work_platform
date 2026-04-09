FROM python:3.11-slim 

# 1. Variáveis de ambiente
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# 2. Instalar dependências do sistema para Postgres e Playwright
RUN apt-get update && apt-get install -y \
    libpq-dev \
    gcc \
    curl \
    # Dependências mínimas para o Playwright rodar o Chromium em modo headless
    libnss3 \
    libnspr4 \
    libgbm1 \
    libasound2 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /code

# 3. Instalar dependências do Python
COPY requirements.txt /code/
RUN pip install --no-cache-dir -r requirements.txt

# 4. Instalar os navegadores do Playwright (Essencial!)
RUN playwright install chromium --with-deps

COPY . /code/