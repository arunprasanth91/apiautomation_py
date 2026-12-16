from locust import task, HttpUser, User, between, SequentialTaskSet

class UserFlow(SequentialTaskSet):

    def on_start(self):
        response = self.client.post("/login", json={"username": "test", "password": "password"})
        self.token = response.json()["token"]

    @task(3)
    def view_profile(self):
        self.client.get("/profile")

    @task(1)
    def update_profile(self):
        headers = {
            "Authorization": f"Bearer {self.token}",
            "X-Custom-Header": "locust-test"
        }
        self.client.post("/profile", json={"name": "test user", "email": "test@example.com"}, headers=headers)

    def on_stop(self):
        self.client.get("/logout")

class ScriptedUser(HttpUser):
    tasks = [UserFlow]
    wait_time = between(1, 5)


# Running test

# locust -f locust_performance_test.py --headless -u 100 -r 10 --run-time 5m --host http://example.com



