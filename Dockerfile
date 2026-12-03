# 1. Basic image: small Linux with Python 3.12            
FROM python:3.12-slim
# 2. uv from official uv-Image copy to my image   
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv
# 3. workdir in container (/app)             
WORKDIR /app
# 4. Just copy pyproject.toml and uv.lock                 
COPY pyproject.toml uv.lock ./
# 5. Install package exact after Lock-file,
#    without dev-package                                         
RUN uv sync --frozen --no-dev --no-install-project
# 6. Copy the App-Dir                                  
COPY app ./app
# 7. Port 8000                                  
EXPOSE 8000
# 8. Startcommand: Uvicorn with app.main:app,
#    Host 0.0.0.0, Port 8000                                 
CMD ["uv", "run", "--no-dev", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]