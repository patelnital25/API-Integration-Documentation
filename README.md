# ConnectHub | Contact center API integration lab

Can a conversational analytics partner reliably retrieve recorded billing calls? This product management case study uses five working REST operations, synthetic retail conversations and an interactive OpenAPI reference to explore that question.

Start with the [product brief and diagrams](DESIGN.md) or inspect the [API contract](openapi.json). The [learning plan](PLAN.md) leads from reading a request to evaluating a partner handling 100,000 recordings per day. That volume is a planning scenario, not a measured result.

## Partner decisions
- **Coverage** - Follow the cursor across pages to avoid undercounting calls. Check recording and transcript availability separately.
- **Access** - A queue filter helps discovery. A billing-only partner would also need authorization rules enforced by the provider.
- **Recovery** - Compare a pending transcript, unavailable audio and a rate-limited request before deciding what to retry.

The API runs locally with fictional credentials and simulated OAuth. Keep it on localhost.

## Windows
1. Clone the repository once per PC using [the transfer guide](TRANSFER.md). Install [Python 3.10 or newer](https://www.python.org/downloads/windows/) with the Python launcher or Python on PATH. Tested with Python 3.14. Use a modern browser such as Edge or Chrome. Python uses only its standard library. Swagger UI and audio are included. No pip, Node, cloud host or virtual environment required. Postman desktop is only needed for Postman exercises.
2. Double-click **Start ConnectHub.cmd** once. Keep the window open. If the page already works, skip this step.
3. Open [Swagger UI](http://127.0.0.1:8765/docs). Expand **GET /interactions**. Reading is public. Wait for Session 2 to execute requests.
4. Press Ctrl+C in the launch window to stop. For the initial background preview, stop the ConnectHub python.exe by its verified PID in Task Manager → Details or sign out. A restart clears all tokens.
5. If Windows reports the address is in use, check the link for ConnectHub before launching again. If another service owns port 8765, leave that service alone and ask for help changing the lab port.

## Returning to coaching
Follow [the transfer guide](TRANSFER.md). Pull before training. Share CHECKPOINT.md for continuity. PROGRESS.md stays local. Never commit live tokens, credentials or personal data.

<details><summary>Session 2 reference · execute requests</summary>

**Swagger** — Expand Access → POST /oauth/token → Try it out. Enter client_credentials, analytics and demo-only in the corresponding form fields. Execute. Copy only the live access_token value without quotation marks. At the top choose Authorize, paste, Authorize and Close. Expand GET /interactions → Try it out → Execute. Read Server response. Use int-105 in each detail route. Download the WAV from the recording response. Log out in Authorize before replacing a token.

**Postman desktop** — Import both ConnectHub.postman_collection.json and Local.postman_environment.json. Choose ConnectHub Local in the environment selector. Open the first request and click Send. A bundled action saves the token automatically. Send the list and then each remaining request. Use Save Response for audio. Repeat the token request after 15 minutes or a server restart. If a request fails, inspect the selected environment and the response body. Keep credentials local.

**Training only** — The token exchange imitates OAuth client credentials. Errors use a simplified JSON format. The reader client lacks media.read. Filtering by queue does not restrict what a client is authorized to access. Simulated 429 and 500 persist until simulate is removed. No real customer data or credentials.

</details>

## Maintenance
PLAN.md contains the curriculum. DESIGN.md contains diagrams. calls.json supplies fixed records. WAV clips are pre-generated with Windows voices. voices.ps1 is optional for maintainers regenerating the clips. The package directory contains Swagger UI distribution 5.32.0 with its notices. No internet connection is needed for the lab.
Edit openapi.json to change the reference, then refresh Swagger. Server behavior changes require separate implementation and restart. For a technical check run `python verify.py` from this folder with the server running. It replays collection routes over HTTP independently of Postman. It is a smoke test, not full schema validation.
