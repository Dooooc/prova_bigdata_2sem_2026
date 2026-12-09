FROM python:3.10-slim-bookworm

ENV DEBIAN_FRONTEND=noninteractive
ENV JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
ENV PATH="${JAVA_HOME}/bin:${PATH}"
ENV PYTHONUNBUFFERED=1

# Instala o JDK 17 necessário para o Spark.
RUN apt-get update && \
    apt-get install -y --no-install-recommends openjdk-17-jdk-headless bash && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Instala as dependências fixadas.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia o projeto.
COPY . .

# Permite executar o script de entrada.
RUN chmod +x run.sh

ENTRYPOINT ["bash", "./run.sh"]
