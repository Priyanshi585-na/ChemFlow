import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
import Login from './components/Login';
import ChemFlowLanding from "./components/Landing";
import Dashboard from "./components/Dashboard";
import { useState } from "react";

function App() {

  const [isAuthenticated, setIsAuthenticated] = useState(false);

  return (
      <Routes>
        <Route path="/" element={<ChemFlowLanding />} />
        <Route path="/login" element={<Login setIsAuthenticated={setIsAuthenticated} />} />
        <Route path="/dashboard" element={isAuthenticated ? (<Dashboard />) : (<Navigate to="/login" replace />)} />
      </Routes>

  )
}

export default App;
