import { BrowserRouter, Routes, Route } from 'react-router-dom'
import Login from './pages/Login'
import AuthSuccess from "./pages/AuthSucess";

function Home() {
  return <h1>Welcome to QueryNest</h1>;
}

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/login" element={<Login />} />
        <Route path="/auth/success" element={<AuthSuccess />} />
        <Route path="/" element={<Home />} />
      </Routes>
    </BrowserRouter>
  )
}

export default App