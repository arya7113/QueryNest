import { Routes, Route } from 'react-router-dom'
import Home from './pages/Home'
import AuthSuccess from "./pages/AuthSucess";
import ChatPage from './pages/ChatPage'



function App() {
  return (
      <Routes>
        <Route path="/auth/success" element={<AuthSuccess />} />
        <Route path="/chats" element={<ChatPage />} />
        <Route path="/chats/:chatId" element={<ChatPage />} />
        <Route path="/" element={<Home />} />
      </Routes>
  )
}

export default App