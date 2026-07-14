from agent import run_agent

def main():
    conversation_history = []

    print("\nHi, I am your Inbox AI Agent.")
    print("Ask me about your emails.")
    print("Type 'exit' to quit.\n")

    while True:
        user_message = input("> ").strip()

        if user_message.lower() == "exit":
            print("Goodbye.")
            break
        
        if not user_message:
            continue

        try:
            answer = run_agent(
                user_message,
                conversation_history,
            )

            print(f"\n{answer}\n")
        
        except Exception as error:
            print(f"\nError: {error}\n")

if __name__ == "__main__":
    main()