"""
Task 4: Basic Chatbot
A simple rule-based chatbot that replies to predefined inputs.
Concepts used: if-elif, functions, loops, input/output.
"""

BOT_NAME = "PyBot"


def get_reply(user_input):
    """Return (reply, should_exit) based on the user's message."""
    message = user_input.strip().lower()

    if message == "":
        return "Please type something so I can reply.", False
    elif message in ("hello", "hi", "hey"):
        return "Hi!", False
    elif message in ("how are you", "how are you?"):
        return "I'm fine, thanks!", False
    elif message in ("what is your name", "what's your name", "your name"):
        return f"My name is {BOT_NAME}.", False
    elif message in ("help", "what can you do"):
        return "Try typing: hello, how are you, what is your name, or bye.", False
    elif message in ("thanks", "thank you"):
        return "You're welcome!", False
    elif message in ("bye", "goodbye", "exit", "quit"):
        return "Goodbye!", True
    else:
        return "Sorry, I don't understand that. Type 'help' to see what I can reply to.", False


def main():
    print("=" * 40)
    print(f"        WELCOME TO {BOT_NAME.upper()}")
    print("=" * 40)
    print("Type 'bye' to end the chat.\n")

    while True:
        user_input = input("You: ")
        reply, should_exit = get_reply(user_input)
        print(f"{BOT_NAME}: {reply}")
        if should_exit:
            break


if __name__ == "__main__":
    main()
