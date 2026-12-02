ORDERS = {"12345": "Shipped", "12346": "Processing"}

def choose_next_action(step: int) -> dict:
    # Hardcoded planner: illustrates the loop, not an LLM decision.
    if step == 1:
        return {"type": "tool_call", "tool": "get_order_status",
                "args": {"order_id": "12345"}}
    return {"type": "final", "answer": "Your order has been shipped."}

def run_tool(action: dict) -> str:
    if action.get("tool") != "get_order_status":
        raise ValueError("Unsupported tool.")
    order_id = action.get("args", {}).get("order_id")
    if not isinstance(order_id, str) or not order_id:
        raise ValueError("A valid order_id is required.")
    return ORDERS.get(order_id, "Order not found")

def run_agent(max_steps: int = 3) -> str:
    if max_steps < 1:
        raise ValueError("max_steps must be at least 1")
    last_result = None
    for step in range(1, max_steps + 1):
        print(f"Step {step}: deciding next action")
        action = choose_next_action(step)
        if action["type"] == "tool_call":
            last_result = run_tool(action)
            print("Tool result:", last_result)
        elif action["type"] == "final":
            print("Final answer:", action["answer"])
            return action["answer"]
        else:
            raise ValueError(f"Unknown action type: {action['type']}")
    message = f"Stopped: maximum steps reached. Last tool result: {last_result}"
    print(message)
    return message

if __name__ == "__main__":
    run_agent()
