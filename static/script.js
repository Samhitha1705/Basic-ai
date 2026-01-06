const chatToggle = document.getElementById("chat-toggle");
const chatContainer = document.getElementById("chat-container");
const closeChat = document.getElementById("close-chat");
const input = document.getElementById("user-input");
const chatBody = document.getElementById("chat-body");

chatToggle.onclick = () => {
    chatContainer.style.display = "flex";
    input.focus();
};

closeChat.onclick = () => {
    chatContainer.style.display = "none";
};

function addUserMessage(msg) {
    chatBody.innerHTML += `<div class="user-message">You: ${msg}</div>`;
    chatBody.scrollTop = chatBody.scrollHeight;
}

function addBotMessage(msg) {
    chatBody.innerHTML += `<div class="bot-message">${msg.replace(/\n/g, "<br>")}</div>`;
    chatBody.scrollTop = chatBody.scrollHeight;
}

function sendMessage() {
    const msg = input.value.trim();
    if (!msg) return;

    addUserMessage(msg);
    input.value = "";

    fetch("/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: msg })
    })
    .then(res => res.json())
    .then(data => addBotMessage(data.reply));
}

function sendQuick(text) {
    input.value = text;
    sendMessage();
}

// ENTER KEY FIX
input.addEventListener("keydown", function (e) {
    if (e.key === "Enter") {
        e.preventDefault();
        sendMessage();
    }
});
