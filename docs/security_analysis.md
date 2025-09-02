# Security Enhancement Suggestions

- AuthN/Z on /rpc and /ws (JWT/OAuth2).
- Rate limiting & WAF in front of FastAPI (e.g., Cloudflare/NGINX).
- Input validation for JSON-RPC params (Pydantic models).
- Secrets via environment variables / vault.
- Transport TLS termination at the ingress.
- Audit logs for MCP resource access; reconcile with `security_auth_events.csv`.
