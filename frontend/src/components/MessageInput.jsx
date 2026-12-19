import { useState, useContext } from "react";
import { ChatContext } from "../chat/ChatContext";

const MessageInput = () => {
    const { handleSendMessage, thinking} = useContext(ChatContext);
    const [text, setText] = useState("");

    async function onSend(e) {
        e.preventDefault();   // stop the form from reloading the page
        if (thinking) return;
        if (text.trim() === "") return;
        const message = text;
        setText("");
        await handleSendMessage(message);

    }

    return (
        <div className="border-t border-gray-200 bg-white">
            <form onSubmit={onSend} className="max-w-3xl mx-auto px-4 py-4 flex gap-2">
                <input
                    type="text"
                    value={text}
                    onChange={(e) => setText(e.target.value)}
                    placeholder="Ask anything..."
                    className="flex-1 px-4 py-3 rounded-xl border border-gray-300 outline-none focus:border-gray-500 transition-colors"
                />
                <button
                    type="submit"
                    disabled={text.trim() === "" || thinking}
                    className="px-5 py-3 rounded-xl bg-gray-900 text-white text-sm font-medium hover:bg-gray-700 disabled:opacity-40 disabled:cursor-not-allowed transition-colors"
                >
                    Send
                </button>
            </form>
        </div>
    );
}

export default MessageInput;
