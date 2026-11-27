from src.agent import AIAgent


def main() -> None:
    try:
        agent = AIAgent()
    except ValueError as exc:
        print(f"Configuration error: {exc}")
        return

    print("\nRZXXY AI Agent")
    print("Ask me anything. Type /help for commands or /exit to quit.\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not user_input:
            continue
        if user_input.lower() in {"/exit", "/quit"}:
            print("Goodbye!")
            break
        if user_input.lower() == "/help":
            print("Commands: /help, /clear, /exit")
            print("I can chat and use a calculator tool when needed.")
            continue
        if user_input.lower() == "/clear":
            agent.clear_history()
            print("Conversation history cleared.\n")
            continue

        try:
            answer = agent.reply(user_input)
            print(f"\nRZXXY: {answer}\n")
        except Exception as exc:
            print(f"\nError: {exc}\n")


if __name__ == "__main__":
    main()
