# Imagem oficial e enxuta do Python
FROM python:3.10-slim

# Diretório de trabalho dentro do contêiner
WORKDIR /app

# Copiando apenas os arquivos necessários para o deploy
COPY ./6_deploy/main.py /app/
COPY ./5_models/weights/optimized_cnn1d_icc.tflite /app/models/

# Instalação das dependências estritas (Preservação de Hardware: usando tflite-runtime se possível, ou tf-cpu)
RUN pip install --no-cache-dir fastapi uvicorn numpy tensorflow-cpu

# Expondo a porta da aplicação
EXPOSE 8000

# Ajustando o caminho do modelo para o contexto do Docker
ENV MODEL_PATH="/app/models/optimized_cnn1d_icc.tflite"

# Comando de inicialização do servidor Uvicorn (Alta performance)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
