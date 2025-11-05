FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

# create log dir and set permissions
RUN mkdir -p /var/log && chown -R root:root /var/log && chmod 755 /var/log

EXPOSE 5000

CMD ["python", "app.py"]
