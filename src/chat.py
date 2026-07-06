"""CLI chat entry point for the hosted agent."""

try:
	from .agent import reply
except ImportError:
	from agent import reply


def main() -> None:
	question = input("You: ").strip()
	if not question:
		print("Assistant: Please enter a message.")
		return

	response = reply(question)
	print(f"Assistant: {response}")


if __name__ == "__main__":
	main()