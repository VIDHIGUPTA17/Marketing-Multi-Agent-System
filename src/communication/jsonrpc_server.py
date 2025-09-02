from typing import Any, Callable, Dict, Awaitable
import inspect

class JSONRPCServer:
    def __init__(self):
        self.methods: Dict[str, Callable[..., Any]] = {}

    def register_method(self, name: str, func: Callable[..., Any]):
        self.methods[name] = func

    async def handle(self, payload: Dict[str, Any]):
        method = payload.get("method")
        params = payload.get("params", {})
        req_id = payload.get("id", 1)

        if method not in self.methods:
            return {"jsonrpc":"2.0","error":{"code":-32601,"message":"Method not found"},"id":req_id}

        fn = self.methods[method]
        try:
            if inspect.iscoroutinefunction(fn):
                result = await fn(**params)
            else:
                result = fn(**params)
            return {"jsonrpc":"2.0","result": result, "id": req_id}
        except Exception as e:
            return {"jsonrpc":"2.0","error":{"code":-32000,"message":str(e)},"id":req_id}
