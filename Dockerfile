FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY clean.py load.py fetch.py data.json ./
CMD ["sh", "-c", "python fetch.py && python clean.py && python load.py"]
