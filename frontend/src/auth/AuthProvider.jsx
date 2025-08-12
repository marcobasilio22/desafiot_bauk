import { createContext, useContext, useState, useEffect } from "react";
import { setAuthToken } from "../api/axiosClient";

const AuthContext = createContext();

export function AuthProvider({ children }) {
  const [authData, setAuthData] = useState(() => {
    const stored = localStorage.getItem("authData");
    return stored ? JSON.parse(stored) : { user: null, token: null };
  });

  useEffect(() => {
    setAuthToken(authData.token);
  }, [authData.token]);

  const login = ({ user, token }) => {
    const newAuthData = { user, token };
    setAuthData(newAuthData);
    localStorage.setItem("authData", JSON.stringify(newAuthData));
  };

  const logout = () => {
    setAuthData({ user: null, token: null });
    localStorage.removeItem("authData");
  };

  const isAuthenticated = !!authData.token;

  return (
    <AuthContext.Provider
      value={{ ...authData, login, logout, isAuthenticated }}
    >
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  return useContext(AuthContext);
}
