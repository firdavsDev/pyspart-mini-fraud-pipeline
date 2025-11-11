#!/usr/bin/env bash
set -euo pipefail

echo "Creating Kafka topic: ${KAFKA_TOPIC:-transactions}"

kafka-topics.sh --create \
  --if-not-exists \
  --topic "${KAFKA_TOPIC:-transactions}" \
  --bootstrap-server kafka:9092 \
  --replication-factor 1 \
  --partitions 3

echo "Topics list:"
kafka-topics.sh --list --bootstrap-server kafka:9092

# block a bit to keep container alive shortly (optional)
sleep 5
