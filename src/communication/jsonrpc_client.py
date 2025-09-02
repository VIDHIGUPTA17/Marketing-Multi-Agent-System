import json, asyncio, websockets, http.client

class JSONRPCClient:
    def __init__(self, http_host="localhost", http_port=8080, ws_url="ws://localhost:8080/ws"):
        self.http_host = http_host
        self.http_port = http_port
        self.ws_url = ws_url

    def call_http(self, method: str, params: dict, id: int = 1):
        conn = http.client.HTTPConnection(self.http_host, self.http_port, timeout=5)
        payload = json.dumps({"jsonrpc":"2.0","method":method,"params":params,"id":id})
        conn.request("POST", "/rpc", body=payload, headers={"Content-Type":"application/json"})
        resp = conn.getresponse()
        data = resp.read().decode()
        conn.close()
        return json.loads(data)

    async def call_ws(self, method: str, params: dict, id: int = 1):
        payload = json.dumps({"jsonrpc":"2.0","method":method,"params":params,"id":id})
        async with websockets.connect(self.ws_url) as ws:
            await ws.send(payload)
            return json.loads(await ws.recv())
