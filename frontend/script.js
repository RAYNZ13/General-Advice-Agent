async function sendMessage() {
    const inputEl = document.getElementById('user-input')
    const messageEl = inputEl.value.trim()
    if(!messageEl) return;

    // display user message in chat window
    addMeddageToChat("You", messageEl);
    inputEl.value=""

    try {
        const response = await fetch('http://127.0.0.1:5000/chat',{
            method: "POST",
            headers: {'Content-Type':'application/json'},
            body: JSON.stringify({message: messageEl}),
        });

        const data = await response.json();
        addMeddageToChat("Agent", data.reply);

    } catch (error) {
            addMeddageToChat("Agent","sorry, there was an error communicating with the backend")
    }
}


function addMeddageToChat(sender, message){
    const chatWindowEl = document.getElementById('chat-window');
    const messageElm = document.createElement('div');

    messageElm.textContent = `${sender}: ${message}`
    chatWindowEl.appendChild(messageElm);
    chatWindowEl.scrollTop = chatWindowEl.scrollHeight;

}