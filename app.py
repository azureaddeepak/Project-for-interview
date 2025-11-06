from flask import Flask, jsonify
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import time
import random

app = Flask(__name__)

# Prometheus metrics
REQUEST_COUNT = Counter('app_requests_total', 'Total number of requests', ['method', 'endpoint', 'status'])
REQUEST_LATENCY = Histogram('app_request_duration_seconds', 'Request duration in seconds', ['method', 'endpoint'])

@app.route('/')
@REQUEST_LATENCY.time()
def home():
    REQUEST_COUNT.labels(method='GET', endpoint='/', status='200').inc()
    return jsonify({"message": "Welcome to the Microservice API", "status": "healthy"})

@app.route('/health')
@REQUEST_LATENCY.time()
def health():
    REQUEST_COUNT.labels(method='GET', endpoint='/health', status='200').inc()
    return jsonify({"status": "healthy"})

@app.route('/api/data')
@REQUEST_LATENCY.time()
def get_data():
    # Simulate some processing time
    time.sleep(random.uniform(0.1, 0.5))
    REQUEST_COUNT.labels(method='GET', endpoint='/api/data', status='200').inc()
    return jsonify({"data": "Sample microservice data", "timestamp": time.time()})

@app.route('/metrics')
def metrics():
    return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)