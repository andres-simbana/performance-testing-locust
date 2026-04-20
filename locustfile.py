from locust import HttpUser, task, between, constant
from locust import LoadTestShape


class APIUser(HttpUser):
    wait_time = between(1, 3)
    host = "https://jsonplaceholder.typicode.com"

    @task(3)
    def get_posts(self):
        self.client.get("/posts", name="GET /posts")

    @task(2)
    def get_single_post(self):
        self.client.get("/posts/1", name="GET /posts/:id")

    @task(1)
    def create_post(self):
        payload = {"title": "Load Test", "body": "Locust test", "userId": 1}
        self.client.post("/posts", json=payload, name="POST /posts")

    @task(1)
    def get_users(self):
        self.client.get("/users", name="GET /users")


class SpikeTestUser(HttpUser):
    wait_time = constant(0)
    host = "https://jsonplaceholder.typicode.com"

    @task
    def spike_posts(self):
        self.client.get("/posts", name="SPIKE /posts")


class StepLoadShape(LoadTestShape):
    """Gradually increases load in steps."""
    step_time = 30
    step_load = 10
    spawn_rate = 10
    time_limit = 120

    def tick(self):
        run_time = self.get_run_time()
        if run_time > self.time_limit:
            return None
        current_step = round(run_time // self.step_time)
        return (current_step * self.step_load, self.spawn_rate)
