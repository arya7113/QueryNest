const API_URL = import.meta.env.VITE_API_URL;

export default function Home() {
    const handleLogin = () => {
        window.location.href = `${API_URL}/auth/google`;
    };

    return (
        <div className="flex flex-col items-center justify-center h-screen gap-6 bg-gray-50 px-4 text-center">
            <h1 className="text-4xl font-bold text-gray-900">QueryNest</h1>
            <p className="text-gray-500">Welcome to your one stop solution</p>

            <button
                onClick={handleLogin}
                className="px-6 py-3 rounded-xl bg-gray-900 text-white font-medium hover:bg-gray-700 transition-colors">
                Login with Google
            </button>
        </div>
    );
}
