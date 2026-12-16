# Basic Chatbot (Python)

A simple rule-based console chatbot.

## Features
- Replies to predefined inputs such as "hello", "how are you" and "bye"
- Case-insensitive matching and handling of empty input
- Friendly fallback reply for unknown messages
- Chat loop that ends when the user says goodbye

## Example
```
You: hello
PyBot: Hi!
You: how are you
PyBot: I'm fine, thanks!
You: bye
PyBot: Goodbye!
```

## Concepts Used
`if-elif`, `functions`, `loops`, `input/output`

## How to Run
```
python app.py
```

Then open http://127.0.0.1:8765 in a browser.

To use the original console interface:
```
python chatbot.py
```
Requires Python 3.6 or newer.
