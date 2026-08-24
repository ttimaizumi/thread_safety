from locust import HttpUser, task
import itertools
import threading

USER_DATA = [f"user_{i}@example.com" for i in range(1, 1001)]
data_pool = itertools.cycle(USER_DATA)
lock = threading.Lock()

def get_next_param():
    with lock:
        return next(data_pool)

class HelloWorldUser(HttpUser):

    def on_start(self):
        # Assigned once when this virtual user starts
        self.param = get_next_param()

    @task
    def hello_world(self):
        self.param = get_next_param()
        response = self.client.get(f"/{self.param}")
        print(f"Response: {response.content}")
        expected = f"Hello, {self.param}!"
        assert response.text == expected, f"MISMATCH: expected {expected!r}, got {response.text!r}"
        