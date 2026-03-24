FROM almalinux:10-kitten-20260227

WORKDIR /app

RUN python3 -m venv venv

COPY requirements.txt .

RUN venv/bin/pip install --no-cache-dir --upgrade pip && \
    venv/bin/pip install --no-cache-dir -r requirements.txt

COPY app.py .

USER nobody

EXPOSE 8080

CMD ["venv/bin/python", "app.py"]
