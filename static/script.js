function toggleChat() {
    const widget = document.getElementById("chat-widget");
    const chatBox = document.getElementById("chat-box");
    const input = document.getElementById("user-input");

    if (widget.style.display === "none" || widget.style.display === "") {
        widget.style.display = "block";
        input.focus();
    } else {
        widget.style.display = "none";

        chatBox.innerHTML = `
            <div class="bot-msg">
                <div class="bot-name">NutriSense</div>
                <div class="bubble">
                    👋 Welcome! I can help you understand food, nutrition, and healthy eating habits.
                </div>
            </div>
        `;
        input.value = "";
    }
}

function sendMessage() {
    const input = document.getElementById("user-input");
    const message = input.value.trim();
    if (message === "") return;

    const chatBox = document.getElementById("chat-box");

    chatBox.innerHTML += `
        <div class="user">
            <div class="bubble">You: ${message}</div>
        </div>
    `;

    input.value = "";

    fetch("/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message })
    })
    .then(res => res.json())
    .then(data => {
        const formatted = data.reply.replace(/\n/g, "<br>");
        chatBox.innerHTML += `
            <div class="bot-msg">
                <div class="bot-name">NutriSense</div>
                <div class="bubble">${formatted}</div>
            </div>
        `;
        chatBox.scrollTop = chatBox.scrollHeight;
    });
}

document.addEventListener("DOMContentLoaded", () => {
    document.getElementById("user-input")
        .addEventListener("keydown", e => {
            if (e.key === "Enter" && !e.shiftKey) {
                e.preventDefault();
                sendMessage();
            }
        });
});
