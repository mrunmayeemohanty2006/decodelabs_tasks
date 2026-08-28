Yep — if you want the README to specifically explain **how to run Lumi from the Terminal**, use this version.

# DecodeLabs Project 1

## Lumi — Rule-Based AI Chatbot

Lumi is a simple rule-based AI chatbot developed as part of **DecodeLabs Project 1**.

The project demonstrates fundamental Python programming concepts by allowing users to interact with a chatbot through predefined rules and responses.

---

## Project Overview

Lumi takes the user's input, sanitizes it, checks it against a predefined dictionary of responses, and returns the appropriate response.

The chatbot does not use machine learning, LLMs, or external AI APIs. It uses a Python dictionary as its knowledge base.

### How it works

```text
User Input
     ↓
Input Sanitization
     ↓
Dictionary Lookup
     ↓
Matching Response
     ↓
Display Response
```

If Lumi does not recognize the user's input, it provides a fallback response.

---

## Features

* Continuous conversation using a `while True` loop
* Input sanitization using `.lower().strip()`
* Dictionary-based knowledge base
* Response lookup using `.get()`
* Graceful fallback for unknown inputs
* Exit commands using `exit`, `bye`, and `quit`
* Simple web-based frontend
* Dark and purple themed interface

---

## Technologies Used

* **Python** — Chatbot logic
* **HTML** — Frontend structure
* **CSS** — Frontend styling
* **JavaScript** — Frontend interaction

---

## Project Structure

```text
DecodeLabs-Project-1/
│
├── chatbot.py
├── index.html
├── style.css
├── script.js
└── README.md
```

---

# Running Lumi from the Terminal

## Step 1 — Open Terminal

Open the Terminal application on your computer.

Navigate to the Lumi project folder.

For example:

```bash
cd Lumi
```

You can check that you are inside the correct folder using:

```bash
ls
```

You should see:

```text
chatbot.py
index.html
style.css
script.js
README.md
```

---

## Step 2 — Run the Python Chatbot

Run the following command:

```bash
python3 chatbot.py
```

The chatbot will start in the Terminal.

You should see:

```text
==================================================
LUMI - RULE-BASED AI CHATBOT
==================================================
Type 'help' to see available questions.
Type 'exit', 'bye', or 'quit' to stop.
==================================================

You:
```

You can now type messages directly into the Terminal.

For example:

```text
You: hello

Lumi: Hello! Welcome to Lumi. How can I help you?
```

Another example:

```text
You: what is python

Lumi: Python is a high-level programming language known for its simplicity and readability.
```

To stop the chatbot:

```text
You: exit

Lumi: Goodbye! Thanks for chatting.
```

---

# Running the Frontend

The frontend consists of three files:

```text
index.html
style.css
script.js
```

To open the frontend, you can open `index.html` in a web browser.

Alternatively, if you are using VS Code, you can install the **Live Server** extension and select:

**Right Click `index.html` → Open with Live Server**

The Lumi interface will then open in your browser.

---

# Python Chatbot Logic

The chatbot uses a Python dictionary as its knowledge base.

Example:

```python
RESPONSES = {
    "hello": "Hello! Welcome to Lumi.",
    "what is python": "Python is a high-level programming language.",
    "what is ai": "Artificial Intelligence is..."
}
```

The user's input is sanitized using:

```python
clean_input = raw_input.lower().strip()
```

The chatbot then searches the dictionary using:

```python
reply = RESPONSES.get(clean_input, fallback_message)
```

If the input is not found, the fallback message is returned.

---

# Core Project Requirements

This project satisfies the five core requirements of DecodeLabs Project 1.

### 1. Continuous Loop

The chatbot continuously accepts user input using:

```python
while True:
```

### 2. Input Sanitization

The input is converted to lowercase and extra spaces are removed:

```python
clean_input = raw_input.lower().strip()
```

### 3. Dictionary Knowledge Base

The chatbot stores predefined responses in a Python dictionary instead of using a long `if-elif` structure.

### 4. Fallback Handling

The `.get()` method provides a default response when the input is not found:

```python
RESPONSES.get(clean_input, fallback_message)
```

### 5. Exit Command

The chatbot exits when the user enters:

```text
exit
bye
quit
```

The program uses:

```python
break
```

to stop the conversation loop.

---

# Example Conversation

```text
LUMI - RULE-BASED AI CHATBOT

You: hello
Lumi: Hello! Welcome to Lumi. How can I help you?

You: what is python
Lumi: Python is a high-level programming language known for its simplicity and readability.

You: what is quantum computing
Lumi: I'm sorry, I don't understand that yet. Try typing 'help'.

You: bye
Lumi: Goodbye! Thanks for chatting.
```

---

# Project Goal

The purpose of this project is to understand the fundamentals of building a simple conversational system using Python.

The project demonstrates:

* Python dictionaries
* Functions
* Loops
* Conditional statements
* String manipulation
* User input handling
* Dictionary lookup
* Fallback handling
* Basic frontend development

---

## Author

**Mrunmayee Mohanty**

**DecodeLabs Project 1**
