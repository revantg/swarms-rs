#!/bin/bash

# Test MCP server with a simple initialization request
echo "Testing Binance MCP server via stdio..."

# Start the server and send an init request
{
    echo '{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2024-11-05", "capabilities": {}}}'
    sleep 1
    echo '{"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}'
} | cargo run --package binance-tools --quiet