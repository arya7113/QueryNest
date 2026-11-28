import { createContext, useState, useEffect } from "react";
import { getChats, getMessages, sendMessage, createChatWithFirstMessage, deleteChat } from "../api/chatApi";
import { useAuth } from "../auth/useAuth";
import { useNavigate } from "react-router-dom";

export const ChatContext = createContext();

export const ChatProvider = ({ children }) => {
    const { token } = useAuth();
    const navigate = useNavigate();

    const [chats, setChats] = useState([]);
    const [currentChatId, setCurrentChatId] = useState(null);
    const [messages, setMessages] = useState([]);
    const [loadingMessages, setLoadingMessages] = useState(false);
    

    
    useEffect(() => {
        if (token) {
            loadChats();
        } else {
            setChats([]);
            setCurrentChatId(null);
            setMessages([]);
        }  
    }, [token]);

    useEffect(() => {
        if (!currentChatId ) {
            setMessages([]);
            return;
        }
        const loadMessages = async () => {
            setMessages([]);
            setLoadingMessages(true);           //add cancel chat functionality

            const res = await getMessages(currentChatId);
            setMessages(res.data);
            setLoadingMessages(false);
        };
        loadMessages();
    }, [currentChatId]);

    const handleSendMessage = async (text) => {
        if (!text) return;
        
        if (!currentChatId) {
            const res = await createChatWithFirstMessage(text);
            const { chat, message } = res.data;
            setChats((prev) => [chat, ...prev]);
            navigate(`/chats/${chat.id}`);
            setMessages([message]);
            return;  // Exit the function after creating a new chat and sending the first message
        }

        const res = await sendMessage({ chat_id: currentChatId, 
                            role: "user", 
                            content: text });
        setMessages((prev) => [...prev, res.data]);

    };


    const loadChats = async () => {
        try {
            const res = await getChats();
            setChats(res.data);
        } catch (err) {
            console.error("Failed to load chats", err);
        }
    };

    const handleNewChat = async () => {
        navigate("/chats")
        setMessages([]);
    };

    const handleDeleteChat = async (chatId) => {
        try {
            await deleteChat(chatId);
            setChats((prev) => prev.filter((chat) => chat.id !== chatId));
            if (currentChatId === chatId) {
                navigate("/chats");
            }
        } catch (err) {
            console.error("Failed to delete chat", err);
        }
    };
    

    return (
        <ChatContext.Provider value={{ chats, currentChatId, setCurrentChatId, handleNewChat, messages, loadingMessages, handleSendMessage, handleDeleteChat }}>
            {children}
        </ChatContext.Provider>
    );
};