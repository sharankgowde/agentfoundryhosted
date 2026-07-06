# agentfoundryhosted

Minimal Microsoft Foundry hosted agent using the Responses protocol.

## What is in this repo

- `main.py` starts the hosted agent server on the Foundry Responses protocol.
- `agent.yaml` describes the hosted agent contract for Foundry Toolkit and `azd`.
- `azure.yaml` describes how `azd deploy` packages and deploys the agent.
- `prompts/system.txt` contains the system instructions.
- `.github/workflows/azure-dev.yml` deploys the agent from GitHub Actions.

## Local run

1. Create and activate a virtual environment.
2. Install dependencies.
3. Copy `.env.example` to `.env` and set the Foundry project endpoint and model deployment name.
4. Sign in with Azure CLI.
5. Run the agent.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
az login
python main.py
```

The hosted agent listens locally on `http://localhost:8088`.

Example local invocation:

```powershell
(Invoke-WebRequest -Uri http://localhost:8088/responses -Method POST -ContentType "application/json" -Body '{"input":"Hello","stream":false}').Content
```

## Deploy with azd into an existing Foundry project

This repo is set up for deployment into an existing Foundry project. Create an `azd` environment and set the required values before deploying.

```powershell
azd env new dev
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"
azd env set AZURE_LOCATION "eastus2"
azd env set AZURE_AI_PROJECT_ID "/subscriptions/<subscription-id>/resourceGroups/<resource-group>/providers/Microsoft.CognitiveServices/accounts/<account>/projects/<project>"
azd env set AZURE_AI_PROJECT_ENDPOINT "https://<account>.services.ai.azure.com/api/projects/<project>"
azd env set FOUNDRY_PROJECT_ENDPOINT "https://<account>.services.ai.azure.com/api/projects/<project>"
azd env set AZURE_AI_MODEL_DEPLOYMENT_NAME "gpt-5.4-mini-2"
azd deploy
```

After deployment, the hosted agent endpoint is exposed by Foundry, typically in this form:

```text
https://<account>.services.ai.azure.com/api/projects/<project>/agents/<agent-name>/endpoint/protocols/openai/responses
```

## GitHub pipeline

The workflow file is checked in at `.github/workflows/azure-dev.yml`.

Recommended setup:

1. Do one successful local `azd deploy`.
2. Run `azd pipeline config` from the repo root.
3. Confirm the repository variables exist in GitHub:
	- `AZURE_CLIENT_ID`
	- `AZURE_TENANT_ID`
	- `AZURE_SUBSCRIPTION_ID`
	- `AZURE_ENV_NAME`
	- `AZURE_LOCATION`
	- `AZURE_AI_PROJECT_ID`
	- `AZURE_AI_PROJECT_ENDPOINT`
	- `AZURE_AI_MODEL_DEPLOYMENT_NAME`

If you change `azd` environment values later, rerun `azd pipeline config` so GitHub stays in sync.

## Notes

- `src/app.py` is the earlier custom FastAPI wrapper. The Foundry hosted-agent entry point is now `main.py`.
- For hosted deployment, prefer Microsoft Entra ID and `DefaultAzureCredential` over API keys.
