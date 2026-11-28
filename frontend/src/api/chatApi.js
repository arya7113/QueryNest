import { api } from "./client";

export const createChat = () => api.post("/chats");
export const getChats = () => api.get("/chats");

export const getMessages = (chatId) => api.get(`/messages/${chatId}`, {
  params: { limit: 20 }
});

export const sendMessage = (data) => api.post("/messages", data);

export const createChatWithFirstMessage = (content) => api.post("/chats/first-message", { content });

export const deleteChat = (chatId) => api.delete(`/chats/${chatId}`);
