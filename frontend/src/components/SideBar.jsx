import { useContext } from "react";
import { ChatContext } from "../chat/ChatContext";

const SideBar = () => {
    const { chats, setCurrentChat, handleCreateChat } = useContext(ChatContext);
    
    return (
    <div style={{ width: "250px" }}>
      <button onClick={handleCreateChat}>+ New Chat</button>

      {chats.map((chat) => (
        <div key={chat.id} onClick={() => setCurrentChat(chat)}>
          {chat.title || "New Chat"}
        </div>
      ))}
    </div>
    );
};

export default SideBar;