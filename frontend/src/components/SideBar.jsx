import { useContext, useState, useEffect } from "react";
import { ChatContext } from "../chat/ChatContext";
import { useNavigate } from "react-router-dom";

const SideBar = () => {
    const { chats, currentChatId, handleNewChat, handleDeleteChat } = useContext(ChatContext);
    const [openMenuId, setOpenMenuId] = useState(null);

    const navigate = useNavigate();

    const toggleMenu = (e, chatId) => {
        e.stopPropagation(); // Prevent the click from propagating to the parent div
        setOpenMenuId(openMenuId === chatId ? null : chatId); // Toggle the menu for the clicked chat
    };

    const onDelete = (e, chatId) => {
        e.stopPropagation(); // Prevent the click from propagating to the parent div
        handleDeleteChat(chatId);
        setOpenMenuId(null); // Close the menu after deletion
    }

    useEffect(() => {
      if (openMenuId === null) return;
      const closeMenu = () => setOpenMenuId(null);
      document.addEventListener("click", closeMenu);
      return () => document.removeEventListener("click", closeMenu);
    }, [openMenuId]);



    return (
    <aside className="flex flex-col w-64 shrink-0 bg-gray-50 border-r border-gray-200">
      <div className="p-3">
        <div className="px-2 pb-3 text-lg font-semibold">QueryNest</div>
        <button
          onClick={handleNewChat}
          className="w-full px-3 py-2 text-sm text-left rounded-lg border border-gray-300 bg-white hover:bg-gray-100 transition-colors"
        >
          + New Chat
        </button>
      </div>

      <div className="px-3 pt-2 pb-1 text-xs font-medium text-gray-500 uppercase tracking-wide">
        Chats
      </div>

      <nav className="flex-1 overflow-y-auto px-2 pb-3">
        {chats.map((chat) => (
          <div
            key={chat.id}
            onClick={() => navigate(`/chats/${chat.id}`)}
            className={`group relative flex items-center px-3 py-2 my-0.5 text-sm rounded-lg cursor-pointer transition-colors ${
              currentChatId === chat.id
                ? "bg-gray-200 font-medium"
                : "hover:bg-gray-100"
            }`}  
          >
            <span className="flex-1 truncate">{chat.title || "New Chat"}</span>
            <button onClick={(e) => toggleMenu(e, chat.id)} className="px-1 text-gray-500 opacity-0 group-hover:opacity-100 hover:text-gray-900">...</button>
            {openMenuId === chat.id && (
              <div className="absolute right-2 top-9 z-10 w-28 rounded-lg border border-gray-200 bg-white shadow-md">
                <button
                  onClick={(e) => onDelete(e, chat.id)}
                  className="w-full px-3 py-2 text-left text-sm text-red-600 hover:bg-red-50 rounded-lg"
                >
                  Delete
                </button>
              </div>
            )}
          </div>
        ))}
      </nav>
    </aside>
    );
};
export default SideBar;
