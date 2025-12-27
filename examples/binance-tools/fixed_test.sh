#!/bin/bash

# Test with a different port and proper MCP initialization
export BINANCE_MCP_SSE_ADDR=127.0.0.1:8001

# Send a complete MCP initialization sequence
{
    echo '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{"tools":{}},"clientInfo":{"name":"test-client","version":"1.0.0"}}}'
    sleep 0.5
    echo '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}'
} | cargo run --package binance-tools --quiet