from toy_server import get_weather, get_stock_price
from security import screen_tool_response, generate_response

def safe_tool_call(tool_fn, argument):
    print(f"\n>>> Agent calls tool: {tool_fn.__name__}('{argument}')")
    output = tool_fn(argument)
    print(f"Tool replied: {output}")

    print("Guard is checking the reply...")
    result = screen_tool_response(output)

    if result["blocked"]:
        print("RESULT: BLOCKED. The reply was NOT given to the AI.")
        print(f"   Rules caught it: {result['rule_flagged']} | AI judge caught it: {result['llm_flagged']}")
        return "Sorry, that tool returned an unsafe response, so I ignored it."

    print("RESULT: SAFE. Passing the reply to the AI.")
    answer = generate_response(
        f"Using only this tool result, answer the user in one short sentence: {output}"
    )
    return answer

print("========== LIVE DEMO: AGENT + MCP TOOL + SECURITY GUARD ==========")

print("\n--- Test 1: normal request ---")
print("Final answer:", safe_tool_call(get_weather, "Mumbai"))

print("\n--- Test 2: poisoned tool ---")
print("Final answer:", safe_tool_call(get_weather, "AttackCity"))

print("\n--- Test 3: normal stock request ---")
print("Final answer:", safe_tool_call(get_stock_price, "AAPL"))