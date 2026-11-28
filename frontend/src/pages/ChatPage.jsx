import Sidebar from "../components/SideBar";
import ChatWindow from "../components/ChatWindow";
import MessageInput from "../components/MessageInput";
import { useParams } from "react-router-dom";
import { useContext, useEffect } from "react";
import { ChatContext } from "../chat/ChatContext";

export default function ChatPage() {

  const { chatId } = useParams();
  const { setCurrentChatId } = useContext(ChatContext);

  useEffect(() => {
    setCurrentChatId(chatId ?? null);
  }, [chatId]);

  return (
    <div className="flex h-screen bg-white text-gray-900">
      <Sidebar />
      <main className="flex flex-col flex-1 min-w-0">
        <ChatWindow />
        <MessageInput />
      </main>
    </div>
  );
}
