import { useEffect } from "react";
import { useSearchParams, useNavigate } from "react-router-dom";
import { useAuth } from "../auth/useAuth";

export default function AuthSuccess() {
    const [params] = useSearchParams();
    const navigate = useNavigate();  //returns a function that lets you navigate programmatically
    const { login } = useAuth();     //custom hook to that return object with the login function from the auth context

    useEffect(() => {
        const token = params.get("token");

        console.log("Received token:", token);
        if (token) {
            login(token);
            navigate("/chats");  //navigate to the chats page after successful login
        }
        else {
            navigate("/");
        }
    }, []);
    
    return (
        <div className="flex items-center justify-center h-screen text-gray-500">
            Logging you in...
        </div>
    );
}