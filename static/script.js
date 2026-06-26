document.addEventListener("DOMContentLoaded", () => {
    const chatForm = document.getElementById("chat-form");
    const msgInput = document.getElementById("msg-input");
    const chatDisplay = document.getElementById("chat-display");

    chatForm.addEventListener("submit", async (e) => {
        e.preventDefault();
        
        const message = msgInput.value.trim();
        if (!message) return;

        // Display user message
        appendMessage(message, "user");
        msgInput.value = "";

        // Show typing indicator
        const typingId = "typing-" + Date.now();
        appendMessage("...", "bot", typingId);

        try {
            const response = await fetch("/api/chat", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ message })
            });

            const data = await response.json();
            
            // Remove typing indicator
            const typingEl = document.getElementById(typingId);
            if (typingEl) typingEl.remove();

            if (data.reply) {
                appendMessage(data.reply, "bot");
            } else {
                appendMessage("Sorry, I encountered an error.", "bot");
            }
        } catch (error) {
            console.error("Error communicating with server:", error);
            const typingEl = document.getElementById(typingId);
            if (typingEl) typingEl.remove();
            appendMessage("Connection error.", "bot");
        }
    });

    function appendMessage(text, sender, id = null) {
        const msgDiv = document.createElement("div");
        msgDiv.classList.add("message", sender);
        if (id) msgDiv.id = id;

        const bubble = document.createElement("div");
        bubble.classList.add("msg-bubble");
        bubble.textContent = text;

        msgDiv.appendChild(bubble);
        chatDisplay.appendChild(msgDiv);

        // Auto-scroll to bottom
        chatDisplay.scrollTop = chatDisplay.scrollHeight;
    }
});
