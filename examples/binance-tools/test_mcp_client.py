#!/usr/bin/env python3
"""
Sample MCP client to test Binance tools via stdio
"""
import json
import subprocess
import sys

def send_mcp_request(process, request):
    """Send a JSON-RPC request to the MCP server"""
    request_json = json.dumps(request) + "\n"
    process.stdin.write(request_json)
    process.stdin.flush()
    
    # Read response
    response_line = process.stdout.readline()
    if response_line:
        return json.loads(response_line.strip())
    return None

def test_binance_mcp():
    # Start the Binance MCP server
    server_process = subprocess.Popen(
        ["cargo", "run", "--package", "binance-tools", "--quiet"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        cwd="/Users/revant.gupta/gh-repos/swarms/swarms-rs/examples/binance-tools"
    )
    
    try:
        # 1. Initialize the MCP session
        init_request = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {
                    "tools": {}
                },
                "clientInfo": {
                    "name": "test-client",
                    "version": "1.0.0"
                }
            }
        }
        
        print("Sending initialize request...")
        response = send_mcp_request(server_process, init_request)
        print("Initialize response:", json.dumps(response, indent=2))
        
        # 2. List available tools
        tools_request = {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/list",
            "params": {}
        }
        
        print("\nSending tools/list request...")
        response = send_mcp_request(server_process, tools_request)
        print("Available tools:", json.dumps(response, indent=2))
        
        # 3. Call a sample tool - get BTC price
        price_request = {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {
                "name": "ticker_price",
                "arguments": {
                    "symbol": "BTCUSDT"
                }
            }
        }
        
        print("\nSending ticker_price request for BTCUSDT...")
        response = send_mcp_request(server_process, price_request)
        print("BTC Price response:", json.dumps(response, indent=2))
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        server_process.terminate()
        server_process.wait()

if __name__ == "__main__":
    test_binance_mcp()