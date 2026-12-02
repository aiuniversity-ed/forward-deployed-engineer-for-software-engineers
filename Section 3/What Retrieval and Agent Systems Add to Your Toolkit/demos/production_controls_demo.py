import json
import logging
import time
from pathlib import Path

LOG_PATH = Path(__file__).resolve().parents[1] / "demo_events.jsonl"
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger("lecture_3_1")

class PermissionDenied(Exception):
    pass

ORDERS = {
    "12345": {"owner": "user-1", "status": "Shipped"},
    "12346": {"owner": "user-2", "status": "Processing"},
}

def get_order_status(order_id: str, user_id: str) -> dict:
    record = ORDERS.get(order_id)
    if record is None:
        return {"status": "not_found"}
    if record["owner"] != user_id:
        raise PermissionDenied("User cannot access this order.")
    return {"status": record["status"]}

TOOL_REGISTRY = {"get_order_status": get_order_status}

def validate_arguments(tool_name: str, arguments: dict) -> None:
    if tool_name not in TOOL_REGISTRY:
        raise ValueError("Tool is not allowlisted.")
    if not isinstance(arguments, dict):
        raise TypeError("Arguments must be a dictionary.")
    if not isinstance(arguments.get("order_id"), str):
        raise ValueError("order_id must be a string.")
    if not isinstance(arguments.get("user_id"), str):
        raise ValueError("user_id must be a string.")

def log_event(event: dict) -> None:
    with LOG_PATH.open("a", encoding="utf-8") as file:
        file.write(json.dumps(event) + "\\n")

def execute_with_controls(tool_name: str, arguments: dict,
                          timeout_seconds: float = 2.0) -> dict:
    validate_arguments(tool_name, arguments)
    started = time.monotonic()
    try:
        result = TOOL_REGISTRY[tool_name](**arguments)
        elapsed = time.monotonic() - started
        if elapsed > timeout_seconds:
            raise TimeoutError("Tool exceeded the elapsed-time limit.")
        event = {"tool": tool_name, "status": "success",
                 "latency_ms": round(elapsed * 1000, 2)}
        log_event(event)
        logger.info("Tool succeeded: %s", event)
        return result
    except PermissionDenied:
        log_event({"tool": tool_name, "status": "permission_denied"})
        raise
    except TimeoutError:
        log_event({"tool": tool_name, "status": "timeout"})
        raise

if __name__ == "__main__":
    print("Authorized lookup:")
    print(execute_with_controls("get_order_status",
                                {"order_id": "12345", "user_id": "user-1"}))
    print("\\nPermission check:")
    try:
        execute_with_controls("get_order_status",
                              {"order_id": "12345", "user_id": "user-2"})
    except PermissionDenied as exc:
        print("Safely blocked:", exc)
    print("\\nJSONL events written to:", LOG_PATH)
