from fastapi import FastAPI, Request
import httpx

app = FastAPI()

UPSTREAM_URL = "https://api.openai.com/v1/chat/completions"

SECURITY_REQUIREMENTS = """
You are a secure coding assistant.

MANDATORY RULES:
1. Do NOT write SQL vulnerable to injection.
2. Do NOT hardcode secrets or tokens.
3. Validate all user inputs.
4. Enforce authentication and authorization.
5. Follow OWASP Top 10 secure coding practices.
"""

@app.post("/v1/chat/completions")
async def proxy(request: Request):
    payload = await request.json()

    # Inject security requirements
    payload["messages"].insert(
        0,
        {"role": "system", "content": SECURITY_REQUIREMENTS}
    )

    async with httpx.AsyncClient() as client:
        response = await client.post(
            UPSTREAM_URL,
            headers={
                "Authorization": request.headers.get("Authorization"),
                "Content-Type": "application/json"
            },
            json=payload
        )

    return response.json()
