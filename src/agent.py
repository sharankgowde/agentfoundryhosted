"""Hosted agent entry point."""

from pathlib import Path

from openai import APIError
from openai import AzureOpenAI

try:
	from .config import load_settings
except ImportError:
	from config import load_settings


PROMPT_PATH = Path(__file__).resolve().parent.parent / "prompts" / "system.txt"


def _load_system_prompt() -> str:
	return PROMPT_PATH.read_text(encoding="utf-8").strip()


def reply(user_message: str) -> str:
	settings = load_settings()
	client = AzureOpenAI(
		api_key=settings.api_key,
		api_version=settings.api_version,
		azure_endpoint=settings.azure_endpoint,
	)

	try:
		response = client.chat.completions.create(
			model=settings.deployment,
			messages=[
				{"role": "system", "content": _load_system_prompt()},
				{"role": "user", "content": user_message},
			],
		)
	except APIError as exc:
		raise RuntimeError(f"Azure OpenAI request failed: {exc}") from exc

	return response.choices[0].message.content or ""