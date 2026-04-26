document.addEventListener("DOMContentLoaded", () => {
    const chatBox = document.getElementById("chat-box");
    const userInput = document.getElementById("user-input");
    const sendBtn = document.getElementById("send-btn");

    function appendMessage(sender, text) {
        const msgDiv = document.createElement("div");
        msgDiv.classList.add("message");
        msgDiv.classList.add(sender === "user" ? "user-message" : "bot-message");
        
        // Convert newlines to HTML line breaks
        msgDiv.innerHTML = text.replace(/\n/g, "<br>");
        chatBox.appendChild(msgDiv);
        
        // Auto scroll to bottom
        chatBox.scrollTop = chatBox.scrollHeight;
    }

    function showTypingIndicator() {
        const indicator = document.createElement("div");
        indicator.classList.add("typing-indicator");
        indicator.id = "typing-indicator";
        indicator.innerHTML = "<span></span><span></span><span></span>";
        chatBox.appendChild(indicator);
        chatBox.scrollTop = chatBox.scrollHeight;
    }

    function removeTypingIndicator() {
        const indicator = document.getElementById("typing-indicator");
        if (indicator) {
            indicator.remove();
        }
    }

    async function sendMessage() {
        const text = userInput.value.trim();
        if (!text) return;

        // Add user message to UI
        appendMessage("user", text);
        userInput.value = "";
        
        // Focus back to input
        userInput.focus();

        // Show typing indicator
        showTypingIndicator();

        try {
            // Post data to the Python web server
            const response = await fetch('/api/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ message: text })
            });
            const data = await response.json();
            
            // Wait slightly for natural feel
            setTimeout(() => {
                removeTypingIndicator();
                appendMessage("bot", data.reply);
            }, 500);
            
        } catch (error) {
            console.error("Server Error:", error);
            removeTypingIndicator();
            appendMessage("bot", "Oops, I had trouble reaching the server. Please try again.");
        }
    }

    sendBtn.addEventListener("click", sendMessage);
    userInput.addEventListener("keypress", (e) => {
        if (e.key === "Enter") sendMessage();
    });
});
