import { useState, useContext } from "react";
import { ChatContext } from "../chat/ChatContext";

const MessageInput = () => {
    const { handleSendMessage } = useContext(ChatContext);
    const [text, setText] = useState("");

    async function onSend() {
        if (text.trim() === "") return;

        await handleSendMessage(text);
        setText("");
    }

    
    
    return (
        <div>
            <input
                type="text"
                value={text}
                onChange={(e) => setText(e.target.value)}
                placeholder="Type your message..."
            />
            <button onClick={onSend}>Send</button>
        </div>
    );
}

export default MessageInput;