import argparse
import os
import sys

from openai import OpenAIError

from .agent import AIAgent


def main():
    parser = argparse.ArgumentParser(
        description="Day 8 AI Tool-Calling Agent"
    )

    parser.add_argument(
        "--message",
        type=str,
        required=True,
        help="Question to ask the AI agent",
    )

    parser.add_argument(
        "--max-rounds",
        type=int,
        default=3,
        help="Maximum number of tool-calling rounds",
    )

    args = parser.parse_args()

    if not args.message.strip():
        parser.error("Message cannot be empty")

    if args.max_rounds < 1:
        parser.error("max-rounds must be positive")

    api_key = os.getenv("OPENAI_API_KEY")
    model = os.getenv("OPENAI_MODEL", "gpt-6.2-sol")

    if not api_key:
        parser.error(
            "OPENAI_API_KEY is missing. "
            "Check your Day 6 .env configuration."
        )

    try:
        agent = AIAgent(
            model=model,
            api_key=api_key,
            max_tool_rounds=args.max_rounds,
        )

        answer = agent.run(args.message)

        print("\n=== AI AGENT ANSWER ===")
        print(answer)

    except (OpenAIError, RuntimeError, ValueError) as error:
        print(f"Agent error: {error}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
