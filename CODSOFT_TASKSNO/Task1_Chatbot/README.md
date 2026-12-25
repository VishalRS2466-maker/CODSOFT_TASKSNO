# Task 1 – Rule-Based Chatbot

## Objective
Build a simple chatbot that responds to user inputs using predefined rules and conditional statements.

## Technology
- Python 3
- if/elif/else statements
- Regular expressions (whole-word matching)

## Run
```bash
python main.py
```

## Features
- Responds to greetings
- Introduces itself
- Answers simple questions about Python
- Displays the current time
- Handles help, thanks, and exit commands

## How it works
The `get_response()` function converts the user's message to lowercase and checks for whole-word keyword matches. It returns a predefined response for a matching rule and a fallback response when no rule matches.

## Example
```text
You: hello
CodeBot: Hello! Welcome. How can I help you today?
You: tell me about python
CodeBot: Python is a popular programming language used in automation, web development, and AI.
```
