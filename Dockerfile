# orIAntation : image Docker de l'application Streamlit.
#
# La clé OpenRouter n'est JAMAIS copiée dans l'image : elle est donnée au lancement avec
#   docker run --env-file .env ...
# (.env est aussi exclu par .dockerignore).
#
# Modèle BGE-M3 (environ 2,3 Go) :
# - par défaut, il est téléchargé depuis Hugging Face PENDANT LA CONSTRUCTION (connexion externe),
#   puis l'index des 118 professions est calculé ; au lancement, l'application reste hors ligne ;
# - avec --build-arg TELECHARGER_MODELE=0, rien n'est téléchargé : il faut monter une copie locale
#   du modèle au lancement (voir README.md), et l'index est calculé au premier lancement.

FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    HF_HOME=/app/.hf \
    HF_HUB_DISABLE_TELEMETRY=1

WORKDIR /app

# 1. Bibliothèques : torch pour processeur seulement (évite plusieurs Go de fichiers CUDA), puis le reste.
COPY requirements.txt .
RUN pip install --index-url https://download.pytorch.org/whl/cpu torch==2.15.0 \
 && pip install -r requirements.txt

# 2. Modèle BGE-M3 : seulement les fichiers utiles à sentence-transformers.
ARG TELECHARGER_MODELE=1
RUN if [ "$TELECHARGER_MODELE" = "1" ]; then \
      python -c "from huggingface_hub import snapshot_download; snapshot_download('BAAI/bge-m3', allow_patterns=['modules.json', 'config.json', 'config_sentence_transformers.json', 'sentence_bert_config.json', 'model.safetensors',  'pytorch_model.bin', 'tokenizer.json', 'tokenizer_config.json', 'special_tokens_map.json', 'sentencepiece.bpe.model', '1_Pooling/*', '2_Normalize/*'])"; \
    fi

# 3. Code et données (voir .dockerignore : ni .env, ni assets/, ni .venv, ni résultats d'évaluation).
COPY . .

# 4. Index des professions, calculé hors ligne si le modèle est présent.
RUN if [ "$TELECHARGER_MODELE" = "1" ]; then python recherche.py; fi

# 5. Utilisateur sans droits d'administration.
RUN useradd --create-home --uid 1000 oriantation \
 && mkdir -p /app/evaluation /app/.hf \
 && chown -R oriantation:oriantation /app
USER oriantation

EXPOSE 8501
HEALTHCHECK --interval=30s --timeout=5s --start-period=90s \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8501/_stcore/health', timeout=4)"

CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0", "--server.port=8501", "--server.headless=true"]
