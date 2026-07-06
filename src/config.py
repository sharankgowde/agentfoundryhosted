"""Configuration for the hosted agent."""

from dataclasses import dataclass
import os

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
	azure_endpoint: str
	api_key: str
	deployment: str
	api_version: str


def load_settings() -> Settings:
	load_dotenv()

	settings = Settings(
		azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT", "").strip(),
		api_key=os.getenv("AZURE_OPENAI_API_KEY", "").strip(),
		deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT", "").strip(),
		api_version=os.getenv("AZURE_OPENAI_API_VERSION", "2024-12-01-preview").strip(),
	)

	missing = [
		name
		for name, value in (
			("AZURE_OPENAI_ENDPOINT", settings.azure_endpoint),
			("AZURE_OPENAI_API_KEY", settings.api_key),
			("AZURE_OPENAI_DEPLOYMENT", settings.deployment),
			("AZURE_OPENAI_API_VERSION", settings.api_version),
		)
		if not value
	]
	if missing:
		missing_vars = ", ".join(missing)
		raise ValueError(f"Missing environment variables: {missing_vars}")

	return settings
