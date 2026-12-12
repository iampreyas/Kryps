def run_cli(handler_fn):
    print("Kryps CLI started. Type 'exit' or 'quit' to close.\n")
    while True:
        try:
            user_input=input("You: ").strip()
        except(KeyboardInterrupt, EOFError):
            print("\nKryps: Shutting down. Catch you later!")
            break
        if not user_input:
            continue
        if user_input.lower() in {"exit","quit"}:
            print("Kryps: Shutting down. Catch you later!")
            break
        reply=handler_fn(user_input)
        print(f"Kryps:{reply}\n")