const API_URL = import.meta.env.VITE_API_URL;

export default function Home() {
    const handleLogin = () => {
        window.location.href = `${API_URL}/auth/google`;
    };
    
    return (

        <div className="flex items-center justify-center h-screen">
            <h1 className="text-4xl font-bold">Welcome to your One stop solution</h1>
        
            <button 
                onClick={handleLogin}
                className="px-4 py-2 bg-blue-500 text-white rounded hover:bg-blue-600">
                Login with Google
            </button>
        </div>
    );
}
