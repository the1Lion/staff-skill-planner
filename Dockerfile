# 1. Basis-Image: schlankes Linux mit Python 3.12            
FROM python:3.12-slim
# 2. uv aus dem offiziellen uv-Image in dein Image kopieren  
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv
# 3. Arbeitsordner im Container festlegen (/app)             
WORKDIR /app
# 4. Nur pyproject.toml und uv.lock kopieren                 
COPY pyproject.toml uv.lock ./
# 5. Pakete exakt nach der Lock-Datei installieren,
#    ohne Dev-Pakete                                         
RUN uv sync --frozen --no-dev --no-install-project
# 6. Den App-Ordner kopieren                                 
COPY app ./app
# 7. Port 8000 dokumentieren                                 
EXPOSE 8000
# 8. Startbefehl: Uvicorn mit app.main:app,
#    Host 0.0.0.0, Port 8000                                 
CMD ["uv", "run", "--no-dev", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]