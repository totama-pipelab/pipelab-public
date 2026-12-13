# Naive image on purpose (lab baseline): full base image, mutable tag, runs as root,
# unlocked transitive dependencies. Hardened in module 10.
FROM python:3.15
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY app/ app/
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
