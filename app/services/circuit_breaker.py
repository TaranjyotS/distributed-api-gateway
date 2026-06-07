import time
from dataclasses import dataclass
from app.core.metrics import CIRCUIT_OPEN

@dataclass
class CircuitState:
    failures: int = 0
    opened_until: float = 0.0

class CircuitBreaker:
    def __init__(self):
        self.states: dict[str, CircuitState] = {}
        self.cooldown_seconds = 20

    def allow(self, service_name: str) -> bool:
        state = self.states.setdefault(service_name, CircuitState())
        is_open = state.opened_until > time.time()
        CIRCUIT_OPEN.labels(service=service_name).set(1 if is_open else 0)
        return not is_open

    def record_success(self, service_name: str) -> None:
        self.states[service_name] = CircuitState()
        CIRCUIT_OPEN.labels(service=service_name).set(0)

    def record_failure(self, service_name: str, threshold: int) -> None:
        state = self.states.setdefault(service_name, CircuitState())
        state.failures += 1
        if state.failures >= threshold:
            state.opened_until = time.time() + self.cooldown_seconds
            CIRCUIT_OPEN.labels(service=service_name).set(1)

circuit_breaker = CircuitBreaker()
