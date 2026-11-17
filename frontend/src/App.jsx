import { BrowserRouter, Routes, Route } from 'react-router-dom'
import Home from './pages/Home'
import AuthSuccess from "./pages/AuthSucess";
import ChatPage from './pages/ChatPage'



function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/auth/success" element={<AuthSuccess />} />
        <Route path="/chats" element={<ChatPage />} />
        <Route path="/" element={<Home />} />
      </Routes>
    </BrowserRouter>
  )
}

export default App