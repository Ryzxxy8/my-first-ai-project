"""OpenAI Responses API agent with a local conversation history."""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from openai import OpenAI

from src.tools import calculate

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
HISTORY_FILE = DATA_DIR / "history.json"
MAX_HISTORY_MESSAGES = 20
MAX_TOOL_ROUNDS = 5

INSTRUCTIONS = """You are RZXXY, a helpful beginner-friendly AI assistant.
Reply in the language used by the user. Explain technical topics clearly.
Use the calculate tool for arithmetic when it helps; never invent its result.
Do not claim to have performed actions outside the tools actually available.
Be honest when you are uncertain. Keep answers focused and practical."""

TOOLS: list[dict[str, Any]] = [
    {
        "type": "function",
        "name": "calculate",
        "description": "Safely calculate a basic arithmetic expression.",
        "parameters": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "Arithmetic expression, such as (12 + 8) * 3.",
                }
            },
            "required": ["expression"],
            "additionalProperties": False,
        },
        "strict": True,
    }
]


class AIAgent:
    """A small command-line AI agent with persistent local chat history."""

    def __init__(self) -> None:
        load_dotenv(ROOT_DIR / ".env")
        api_key = os.getenv("OPENAI_API_KEY", "").strip()
        if not api_key or api_key == "YOUR_OPENAI_API_KEY":
            raise ValueError(
                "OPENAI_API_KEY is missing. Copy .env.example to .env and add your API key."
            )
        self.model = os.getenv("OPENAI_MODEL", "gpt-6.2-sol").strip()
        self.client = OpenAI(api_key=api_key)
        self.history = self._load_history()

    def _load_history(self) -> list[dict[str, str]]:
        if not HISTORY_FILE.exists():
            return []
        try:
            data = json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
            if not isinstance(data, list):
                return []
            return [
                item for item in data
                if isinstance(item, dict)
                and item.get("role") in {"user", "assistant"}
                and isinstance(item.get("content"), str)
            ][-MAX_HISTORY_MESSAGES:]
        except (OSError, json.JSONDecodeError):
            return []

    def _save_history(self) -> None:
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        HISTORY_FILE.write_text(
            json.dumps(self.history[-MAX_HISTORY_MESSAGES:], ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def clear_history(self) -> None:
        self.history = []
        if HISTORY_FILE.exists():
            HISTORY_FILE.unlink()

    @staticmethod
    def _run_tool(name: str, arguments: str) -> str:
        if name != "calculate":
            return f"Unknown tool: {name}"
        try:
            payload = json.loads(arguments)
            return calculate(payload["expression"])
        except (json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
            return f"Tool error: {exc}"

    def reply(self, user_message: str) -> str:
        if not user_message.strip():
            raise ValueError("Message cannot be empty.")

        input_items: list[Any] = [
            *self.history,
            {"role": "user", "content": user_message.strip()},
        ]

        response = self.client.responses.create(
            model=self.model,
            instructions=INSTRUCTIONS,
            input=input_items,
            tools=TOOLS,
        )

        for _ in range(MAX_TOOL_ROUNDS):
            function_calls = [
                item for item in response.output
                if getattr(item, "type", None) == "function_call"
            ]
            if not function_calls:
                break

            for call in function_calls:
                input_items.append(call.model_dump(exclude_unset=True))
                result = self._run_tool(call.name, call.arguments)
                input_items.append(
                    {
                        "type": "function_call_output",
                        "call_id": call.call_id,
                        "output": result,
                    }
                )

            response = self.client.responses.create(
                model=self.model,
                instructions=INSTRUCTIONS,
                input=input_items,
                tools=TOOLS,
            )
        else:
            raise RuntimeError("The agent reached its maximum number of tool rounds.")

        answer = response.output_text.strip()
        if not answer:
            answer = "I couldn't produce a text response. Please try again."

        self.history.extend(
            [
                {"role": "user", "content": user_message.strip()},
                {"role": "assistant", "content": answer},
            ]
        )
        self.history = self.history[-MAX_HISTORY_MESSAGES:]
        self._save_history()
        return answer
