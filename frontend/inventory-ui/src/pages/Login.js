
import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import "../App.css";

function Login({ onLogin }) {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");

  const handleLogin = async () => {
    setError("");

    try {
      const res = await fetch("http://127.0.0.1:8000/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ username, password }),
      });

      if (!res.ok) throw new Error();

      const data = await res.json();
      onLogin(data.username);
    } catch {
      setError("❌ Invalid username or password");
    }
  };

  return (
    <div className="app-bg">
      <div className="app-container">
        <h1 className="fancy-title">Login</h1>

        <div className="card">
          <label>Username</label>
          <input value={username} onChange={e => setUsername(e.target.value)} />

          <label>Password</label>
          <input
            type="password"
            value={password}
            onChange={e => setPassword(e.target.value)}
          />

          <button onClick={handleLogin}>Login</button>
        </div>

        {error && <p className="error">{error}</p>}
      </div>
    </div>
  );
}

export default Login;
