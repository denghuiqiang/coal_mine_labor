FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt
COPY . /app
WORKDIR /app/coal_mine_labor
ENV PYTHONUNBUFFERED=1
CMD ["gunicorn", "config.wsgi:application", "-b", "0.0.0.0:8000"]
