import argparse
import sys

from openai import OpenAIError

from .config import AIConfig
from .llm_client import LLMClient
from .analyzer import CustomerMessageAnalyzer
from .reporter import save_analysis


def main():
    parser = argparse.ArgumentParser(
        description="AI Customer Support Message Analyzer"
    )

    parser.add_argument(
        "--message",
        type=str,
        required=True,
        help="Customer message to analyze",
    )

    parser.add_argument(
        "--output",
        type=str,
        default=None,
        help="Optional JSON output file",
    )

    args = parser.parse_args()

    try:
        config = AIConfig.from_env()
        llm = LLMClient(config)
        analyzer = CustomerMessageAnalyzer(llm)

        result = analyzer.analyze(args.message)

        print("\n=== AI CUSTOMER MESSAGE ANALYSIS ===")
        print(f"Category: {result.category}")
        print(f"Priority: {result.priority}")
        print(f"Sentiment: {result.sentiment}")
        print(f"Summary: {result.summary}")

        if args.output:
            save_analysis(result, args.output)

    except (ValueError, OpenAIError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
