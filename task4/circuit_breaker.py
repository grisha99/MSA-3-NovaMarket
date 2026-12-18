import time
import logging
from locust import HttpUser, task, between


class CircuitBreakerUser(HttpUser):
    wait_time = between(0.5, 1.0)

    @task
    def test_circuit_breaker_flow(self):
        # Шаг 1: Имитируем серию из 6 ошибок подряд для размыкания Circuit Breaker (max_fails=5)
        logging.info("--- Шаг 1: Отправка 6 ошибочных запросов для срабатывания Circuit Breaker ---")
        for i in range(1, 7):
            with self.client.get(
                "/logistics/error",
                name="1. Trigger failures (/logistics/error)",
                catch_response=True,
            ) as resp:
                logging.info(f"Ошибка #{i}: HTTP {resp.status_code} | Body: {resp.text}")
                if resp.status_code == 503:
                    resp.success()

        # Шаг 2: Проверяем, что цепь разомкнута (запрос на /fast вернет fallback вместо 200)
        logging.info("--- Шаг 2: Проверка разомкнутого состояния (запрос на /logistics/fast) ---")
        with self.client.get(
            "/logistics/fast",
            name="2. Check Open State (/logistics/fast -> fallback)",
            catch_response=True,
        ) as resp:
            if "fallback" in resp.text:
                logging.info(f"Circuit Breaker OPEN подтверждён! Получен fallback: {resp.text}")
                resp.success()
            else:
                logging.warning(f"Ожидался fallback, но получен ответ: {resp.status_code} {resp.text}")
                resp.failure("Circuit breaker did not open")

        # Шаг 3: Ждём 31 секунду (fail_timeout=30s) и проверяем восстановление
        logging.info("--- Шаг 3: Ожидание 31 сек (fail_timeout=30s) для восстановления ---")
        time.sleep(31)

        with self.client.get(
            "/logistics/fast",
            name="3. Check Recovery (/logistics/fast -> 200 OK)",
            catch_response=True,
        ) as resp:
            if resp.status_code == 200:
                logging.info(f"Circuit Breaker CLOSED (восстановлен)! Ответ: {resp.text}")
                resp.success()
            else:
                resp.failure(f"Service did not recover: {resp.status_code}")