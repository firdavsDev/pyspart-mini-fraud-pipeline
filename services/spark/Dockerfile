FROM bitnami/spark:latest

USER root
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

RUN echo "spark.hadoop.fs.s3a.endpoint=http://minio:9000" >> /opt/bitnami/spark/conf/spark-defaults.conf \
    && echo "spark.hadoop.fs.s3a.path.style.access=true" >> /opt/bitnami/spark/conf/spark-defaults.conf \
    && echo "spark.hadoop.fs.s3a.connection.ssl.enabled=false" >> /opt/bitnami/spark/conf/spark-defaults.conf


CMD ["spark-submit", "--master", "local[*]", "app.py"]
