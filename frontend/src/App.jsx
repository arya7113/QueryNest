import { useState, useEffect } from "react";
import { api } from "./api/client";

function App(){
  const [status, setStatus] = useState("Checking...");

  useEffect(()=> {
    api.get("/health")
    .then(res => setStatus(res.data.status))
    .catch((err) => {console.error(err)
                      setStatus(err.message)
    })
  },[])
  
  return(
    <div>
      <h1>QueryNest</h1>
      <p>Backend status: {status}</p>
    </div>
  )
}

export default App