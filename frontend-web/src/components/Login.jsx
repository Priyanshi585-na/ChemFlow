import { useState } from "react";
import { useNavigate } from "react-router-dom";
import '../index.css'

function Login({setIsAuthenticated}) {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [isLoading, setLoading] = useState(false);

  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);



    try {
      const response = await fetch("http://127.0.0.1:8000/api/token/", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ "username": username, "password": password }),
      });

      if (!response.ok) {
        throw new Error("Invalid credentials");
      }

      const data = await response.json();
      localStorage.setItem("access", data.access);
      setIsAuthenticated(true)
      navigate("/dashboard"); 
    } catch (err) {
      console.log("Invalid username or password");
    } finally {
      setLoading(false);
    }
  };

 return (
    <div className="chemflow-login">

      <div className="back-home">
        <a href="/" className="btn-back">← Back to Home</a>
      </div>

      
      <div className="login-container">
        <div className="login-card">
          <div className="scan-line"></div>

       
          <div className="login-logo">
            <div className="logo-text">ChemFlow</div>
            <div className="login-subtitle">Analysis Platform</div>
          </div>

          <div className="welcome-text">
            <h2 className="welcome-title">Welcome Back</h2>
            <p className="welcome-description">
              Access your equipment analysis dashboard
            </p>
          </div>

          <form onSubmit={handleSubmit}>
            <div className="form-group">
              <label className="form-label" htmlFor="username">Username</label>
              <div className="input-wrapper">
                <input
                  type="username"
                  id="username"
                  className="form-control-custom"
                  placeholder="Enter your username"
                  value={username}
                  onChange={(e) => setUsername(e.target.value)}
                  required
                />
              </div>
            </div>

            <div className="form-group">
              <label className="form-label" htmlFor="password">Password</label>
              <div className="input-wrapper">
                <input
                  type="password"
                  id="password"
                  className="form-control-custom"
                  placeholder="Enter your password"
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  required
                />
              </div>
            </div>


            <button 
              type="submit" 
              className="btn-login-submit"
              disabled={isLoading}
            >
              {isLoading ? (
                <>
                  Logging In
                  <span className="spinner"></span>
                </>
              ) : (
                'Login'
              )}
            </button>
          </form>
        </div>
      </div>
    </div>
  );
}

export default Login;
