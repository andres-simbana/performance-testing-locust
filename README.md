# Performance Testing with Locust

Load and performance test suite using Locust with step load shapes, spike scenarios and response time threshold validation.

## Stack

| Tool | Purpose |
|------|---------|
| Locust | Load and performance testing |
| Pytest | Response time threshold tests |
| GitHub Actions | CI/CD |

## Test Scenarios

| Scenario | Description |
|----------|-------------|
| Load test | Gradual step increase up to 40 users |
| Spike test | Sudden burst of concurrent users |
| Threshold tests | Assert response times under defined limits |

## Run locally

```bash
pip install -r requirements.txt

# Interactive UI at http://localhost:8089
locust -f locustfile.py

# Headless
locust -f locustfile.py --headless --users 20 --spawn-rate 5 --run-time 60s --host https://jsonplaceholder.typicode.com

# Threshold tests
pytest tests/ -v
```
