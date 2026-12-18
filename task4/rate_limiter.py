from locust import HttpUser, task, constant_pacing


class WebUser(HttpUser):
    # Генерируем ~60 RPS на пользователя (выше лимита 50 r/s для web)
    wait_time = constant_pacing(1 / 60)

    @task
    def get_web_api(self):
        with self.client.get(
            "/api/",
            headers={"Client-Type": "web"},
            name="GET /api/ [web - limit 50 r/s]",
            catch_response=True,
        ) as response:
            if response.status_code == 200:
                response.success()
            elif response.status_code == 429:
                response.failure("Rate limit exceeded (429) for WEB")
            else:
                response.failure(f"Unexpected status: {response.status_code}")


class MobileUser(HttpUser):
    # Генерируем ~40 RPS на пользователя (выше лимита 30 r/s для mobile)
    wait_time = constant_pacing(1 / 40)

    @task
    def get_mobile_api(self):
        with self.client.get(
            "/api/",
            headers={"Client-Type": "mobile"},
            name="GET /api/ [mobile - limit 30 r/s]",
            catch_response=True,
        ) as response:
            if response.status_code == 200:
                response.success()
            elif response.status_code == 429:
                response.failure("Rate limit exceeded (429) for MOBILE")
            else:
                response.failure(f"Unexpected status: {response.status_code}")