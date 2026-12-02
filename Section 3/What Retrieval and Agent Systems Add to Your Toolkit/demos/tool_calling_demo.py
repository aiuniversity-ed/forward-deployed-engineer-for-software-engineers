ORDERS = {"12345": "Shipped", "12346": "Processing"}

def get_order_status(order_id: str) -> str:
    return ORDERS.get(order_id, "Order not found")

TOOLS = {"get_order_status": get_order_status}

def dispatch_tool(tool_name: str, arguments: dict) -> str:
    if tool_name not in TOOLS:
        raise ValueError(f"Tool is not allowed: {tool_name}")
    if not isinstance(arguments, dict):
        raise TypeError("Arguments must be a dictionary.")
    if tool_name == "get_order_status":
        order_id = arguments.get("order_id")
        if not isinstance(order_id, str) or not order_id.strip():
            raise ValueError("order_id must be a non-empty string.")
    return TOOLS[tool_name](**arguments)

if __name__ == "__main__":
    name = "get_order_status"
    args = {"order_id": "12345"}
    print("Requested tool:", name)
    print("Arguments:", args)
    print("Tool result:", dispatch_tool(name, args))
