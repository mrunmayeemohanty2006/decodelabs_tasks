const responses = {

    "hello":
        "Hello! Welcome to Lumi. How can I help you?",

    "hi":
        "Hi there! What would you like to know?",

    "hey":
        "Hey! Nice to meet you.",

    "how are you":
        "I'm doing great! I'm always ready to chat.",

    "what is your name":
        "I'm Lumi, a Rule-Based AI Chatbot built for DecodeLabs Project 1.",

    "who are you":
        "I'm Lumi! I use predefined rules and a dictionary to respond to your messages.",

    "what is python":
        "Python is a high-level programming language known for its simplicity and readability.",

    "what is ai":
        "Artificial Intelligence is the field of creating systems that can perform tasks that normally require human intelligence.",

    "what is machine learning":
        "Machine Learning is a branch of AI where computers learn patterns from data instead of being explicitly programmed for every task.",

    "thanks":
        "You're welcome!",

    "thank you":
        "You're welcome!",

    "help":
        "I can answer basic questions about myself, Python, AI, and Machine Learning."
};


const chatContainer =
    document.getElementById("chatContainer");

const messageInput =
    document.getElementById("messageInput");

const welcomeScreen =
    document.getElementById("welcomeScreen");


function sendMessage() {

    const originalMessage =
        messageInput.value.trim();

    const message =
        originalMessage.toLowerCase();

    if (message === "") {
        return;
    }

    if (welcomeScreen) {
        welcomeScreen.remove();
    }

    addMessage(originalMessage, "user");

    messageInput.value = "";

    if (
        message === "exit" ||
        message === "bye" ||
        message === "quit"
    ) {

        addMessage(
            "Goodbye! Thanks for chatting with Lumi.",
            "bot"
        );

        return;
    }

    const response =
        responses[message];

    const botResponse =
        response ||
        "I'm sorry, I don't understand that yet. Try typing 'help'.";

    setTimeout(function() {

        addMessage(
            botResponse,
            "bot"
        );

    }, 300);
}


function addMessage(text, sender) {

    const message =
        document.createElement("div");

    message.classList.add(
        "message",
        sender
    );


    const bubble =
        document.createElement("div");

    bubble.classList.add(
        "message-bubble"
    );


    bubble.textContent = text;


    message.appendChild(bubble);

    chatContainer.appendChild(message);


    chatContainer.scrollTop =
        chatContainer.scrollHeight;
}


function sendSuggestion(text) {

    messageInput.value = text;

    sendMessage();
}


messageInput.addEventListener(
    "keydown",
    function(event) {

        if (event.key === "Enter") {

            sendMessage();

        }

    }
);