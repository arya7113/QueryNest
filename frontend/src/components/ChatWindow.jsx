import { useContext } from "react";
import { ChatContext } from "../chat/ChatContext";

export default function ChatWindow() {
    const { currentChat, messages } = useContext(ChatContext);


    if (!currentChat) {
        return <div className="flex items-center justify-center h-screen">Select a chat to start messaging</div>;
    }

    return (
    <div>
      {messages.map((msg) => (
        <div key={msg.id}>
          <b>{msg.role}:</b> {msg.content}
        </div>
      ))}
    </div>
  );
};
