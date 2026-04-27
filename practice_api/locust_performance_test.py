from locust import task, HttpUser, User, between, SequentialTaskSet

class UserFlow(SequentialTaskSet):

    def on_start(self):
        self.client.post("/login", json={"username": "test", "password": "password"})

    @task(3)
    def view_profile(self):
        self.client.get("/profile")

    def on_stop(self):
        self.client.get("/logout")

class ScriptedUser(HttpUser):
    tasks = [UserFlow]
    wait_time = between(1, 5)


# Running test

# locust -f locust_performance_test.py --headless -u 100 -r 10 --run-time 5m --host http://example.com



