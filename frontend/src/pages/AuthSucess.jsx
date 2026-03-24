import { useEffect } from "react";
import { useSearchParams, useNavigate } from "react-router-dom";
import { useAuth } from "../auth/useAuth";

export default function AuthSuccess() {
    const [params] = useSearchParams();
    const navigate = useNavigate();
    const { login } = useAuth();

    useEffect(() => {
        const token = params.get("token");

        console.log("Received token:", token);
        if (token) {
            login(token);
            navigate("/");
        }
        else {
            navigate("/login");
        }
    }, []);
    
    return (
        <div className="flex items-center justify-center h-screen">
            Logging you in...
        </div>
    );
}