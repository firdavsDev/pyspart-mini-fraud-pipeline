from pyspark.sql import SparkSession
from pyspark.sql.functions import col, from_json
from pyspark.sql.types import (
    FloatType,
    IntegerType,
    StringType,
    StructField,
    StructType,
)

# Spark session
spark = SparkSession.builder.appName("kafka_to_minio_bronze").getOrCreate()

spark.sparkContext.setLogLevel("WARN")

# Schema for incoming events
schema = StructType(
    [
        StructField("user_id", IntegerType()),
        StructField("amount", FloatType()),
        StructField("country", StringType()),
        StructField("card_type", StringType()),
        StructField("ts", IntegerType()),
    ]
)

# Read from Kafka
df = (
    spark.readStream.format("kafka")
    .option("kafka.bootstrap.servers", "kafka:9092")
    .option("subscribe", "transactions")
    .option("startingOffsets", "latest")
    .load()
)

json_df = df.selectExpr("CAST(value AS STRING) as json")

parsed = json_df.select(from_json(col("json"), schema).alias("data")).select("data.*")

(
    parsed.writeStream.format("parquet")
    .option("path", "s3a://lake/bronze/transactions/")
    .option("checkpointLocation", "s3a://lake/checkpoints/transactions/")
    .outputMode("append")
    .start()
    .awaitTermination()
)
