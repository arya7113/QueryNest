import { useContext } from "react";
import { ChatContext } from "../chat/ChatContext";

export default function ChatWindow() {
    const { currentChatId, messages, loadingMessages, thinking } = useContext(ChatContext);

    if (!currentChatId && messages.length === 0 && !thinking) {
        return (
            <div className="flex flex-1 flex-col items-center justify-center text-center px-4">
                <h2 className="text-2xl font-semibold">What's on your mind?</h2>
                <p className="mt-2 text-sm text-gray-500">Type a message below to start a new chat.</p>
            </div>
        );
    }

    if (loadingMessages) {
        return (
            <div className="flex flex-1 items-center justify-center text-sm text-gray-500">
                Loading messages...
            </div>
        );
    }

    return (
    <div className="flex-1 overflow-y-auto">
      <div className="max-w-3xl mx-auto px-4 py-6 space-y-4">
        {messages.map((msg) => (
          <div
            key={msg.id}
            className={`flex ${msg.role === "user" ? "justify-end" : "justify-start"}`}
          >          
            <div
              className={`max-w-[80%] px-4 py-2 rounded-2xl whitespace-pre-wrap wrap-break-word ${
                msg.role === "user"
                  ? "bg-gray-100"
                  : "bg-gray-700 text-white"
              }`
            }>
              {msg.content}
            </div>
          </div>
        ))}
        {thinking && <div className="text-sm text-gray-400">Thinking...</div>}
      </div>
    </div>
  );
};
