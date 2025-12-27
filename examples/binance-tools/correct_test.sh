#!/bin/bash

# Test with correct MCP protocol flow
export BINANCE_MCP_SSE_ADDR=127.0.0.1:8002

# Send complete MCP initialization sequence
{
    # 1. Initialize request
    echo '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{"tools":{}},"clientInfo":{"name":"test-client","version":"1.0.0"}}}'
    sleep 0.5
    # 2. Initialized notification (no id, no result expected)
    echo '{"jsonrpc":"2.0","method":"notifications/initialized"}'
    sleep 0.5
    # 3. List tools request
    echo '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}'
    sleep 0.5
    # 4. Call a tool - get BTC price
    echo '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"ticker_price","arguments":{"symbol":"BTCUSDT"}}}'
} | cargo run --package binance-tools --quiet