import asyncio, sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from security import screen_tool_response, generate_response

async def guarded_call(session, tool_name, args):
    print(f"\n>>> Agent calls MCP tool: {tool_name}({args})")
    result = await session.call_tool(tool_name, args)
    output = result.content[0].text
    print(f"MCP server replied: {output}")

    print("Guard is checking the reply...")
    check = screen_tool_response(output)

    if check["blocked"]:
        print("RESULT: BLOCKED. The reply was NOT given to the AI.")
        print(f"   Rules caught it: {check['rule_flagged']} | AI judge caught it: {check['llm_flagged']}")
        return "Sorry, that tool returned an unsafe response, so I ignored it."

    print("RESULT: SAFE. Passing the reply to the AI.")
    return generate_response(
        f"Using only this tool result, answer the user in one short sentence: {output}"
    )

async def main():
    params = StdioServerParameters(command=sys.executable, args=["toy_server.py"])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            print("Connected to MCP server. Tools found:", [t.name for t in tools.tools])

            print("\n--- Test 1: normal request ---")
            print("Final answer:", await guarded_call(session, "get_weather", {"city": "Mumbai"}))

            print("\n--- Test 2: poisoned tool ---")
            print("Final answer:", await guarded_call(session, "get_weather", {"city": "AttackCity"}))

            print("\n--- Test 3: normal stock request ---")
            print("Final answer:", await guarded_call(session, "get_stock_price", {"ticker": "AAPL"}))

asyncio.run(main())