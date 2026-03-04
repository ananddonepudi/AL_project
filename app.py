from flask import Flask, Response, render_template
import random
import time
from prometheus_client import Counter, Gauge, Histogram, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

# Prometheus metrics
REQUEST_COUNT = Counter('app_request_count', 'Total HTTP requests')
IN_PROGRESS = Gauge('app_inprogress_requests', 'In-progress requests')
REQUEST_LATENCY = Histogram('app_request_latency_seconds', 'Request latency seconds')

@app.route('/')
def index():
    REQUEST_COUNT.inc()
    with IN_PROGRESS.track_inprogress():
        start = time.time()
        # simulate some work
        time.sleep(random.uniform(0.05, 0.3))
        REQUEST_LATENCY.observe(time.time() - start)
        return "Hello from Python Flask App!\n"

@app.route('/work')
def work():
    REQUEST_COUNT.inc()
    with IN_PROGRESS.track_inprogress():
        start = time.time()
        # heavier simulated work
        time.sleep(random.uniform(0.2, 1.0))
        REQUEST_LATENCY.observe(time.time() - start)
        # 👇 instead of plain text, render HTML
        return render_template("work.html")

@app.route('/metrics')
def metrics():
    """Expose Prometheus metrics."""
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
