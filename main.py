"""Microsoft Foundry hosted agent entry point."""

import os
from pathlib import Path

from agent_framework import Agent
from agent_framework.foundry import FoundryChatClient
from agent_framework_foundry_hosting import ResponsesHostServer
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv


load_dotenv()

PROMPT_PATH = Path(__file__).resolve().parent / "prompts" / "system.txt"


def _load_instructions() -> str:
    return PROMPT_PATH.read_text(encoding="utf-8").strip()


def _require_env(name: str, *fallbacks: str) -> str:
    for candidate in (name, *fallbacks):
        value = os.getenv(candidate, "").strip()
        if value:
            return value
    searched = ", ".join((name, *fallbacks))
    raise EnvironmentError(f"Missing required environment variable. Checked: {searched}")


def build_agent() -> Agent:
    project_endpoint = _require_env("FOUNDRY_PROJECT_ENDPOINT", "AZURE_AI_PROJECT_ENDPOINT")
    model_deployment = _require_env("AZURE_AI_MODEL_DEPLOYMENT_NAME", "AZURE_OPENAI_DEPLOYMENT")

    client = FoundryChatClient(
        project_endpoint=project_endpoint,
        model=model_deployment,
        credential=DefaultAzureCredential(),
    )

    return Agent(
        client=client,
        instructions=_load_instructions(),
        default_options={"store": False},
    )


def main() -> None:
    server = ResponsesHostServer(build_agent())
    server.run()


if __name__ == "__main__":
    main()