import { createContext, useState, useEffect } from "react";
import { createChat, getChats, getMessages, sendMessage } from "../api/chatApi";
import { useAuth } from "../auth/useAuth";

export const ChatContext = createContext();

export const ChatProvider = ({ children }) => {
    const { token } = useAuth();
    const [chats, setChats] = useState([]);
    const [currentChat, setCurrentChat] = useState(null);
    const [messages, setMessages] = useState([]);
    const [loadingMessages, setLoadingMessages] = useState(false);

    
    useEffect(() => {
        if (token) {
            loadChats();
        } else {
            setChats([]);
            setCurrentChat(null);
            setMessages([]);
        }  
    }, [token]);

    useEffect(() => {
        if (!currentChat ) {
            setMessages([]);
            return;
        }
        const loadMessages = async () => {
            setMessages([]);
            setLoadingMessages(true);           //add cancel chat functionality

            const res = await getMessages(currentChat.id);
            setMessages(res.data);
            setLoadingMessages(false);
        };
        loadMessages();
    }, [currentChat?.id]);

    const handleSendMessage = async (text) => {
        if (!text || !currentChat) return;

        const res = await sendMessage({ chat_id: currentChat.id, 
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

    const handleCreateChat = async () => {
        try {
            const res = await createChat();
            setChats((prev) => [res.data, ...prev]);
            setCurrentChat(res.data);
        }
        catch (err) {
            console.error("Failed to create chat", err);
        }
    };

    return (
        <ChatContext.Provider value={{ chats, currentChat, setCurrentChat, handleCreateChat, messages, loadingMessages, handleSendMessage }}>
            {children}
        </ChatContext.Provider>
    );
};