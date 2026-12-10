FROM python:3.13-slim
WORKDIR /flask-app

# Copy requirements file first
COPY requirements.txt .

#Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

#Copy app code
COPY flask-app.py .

RUN useradd -m appuser && chown -R appuser:appuser /flask-app
USER appuser

CMD ["gunicorn" , "--bind" , "0.0.0.0:5000" , "--workers" , "2" , "flask-app:app"]






