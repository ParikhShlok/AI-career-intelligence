import { createContext, useContext, useMemo, useState } from "react";
import { loginUser, registerUser } from "../api/authApi";
import {
  clearAuthSession,
  getAccessToken,
  getStoredUser,
  saveAuthSession,
} from "./tokenStorage";

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [user, setUser] = useState(() => getStoredUser());
  const [isAuthenticated, setIsAuthenticated] = useState(() => Boolean(getAccessToken()));

  async function register(payload) {
    const response = await registerUser(payload);
    saveAuthSession(response.data);
    setUser(response.data.user);
    setIsAuthenticated(true);
    return response.data.user;
  }

  async function login(payload) {
    const response = await loginUser(payload);
    saveAuthSession(response.data);
    setUser(response.data.user);
    setIsAuthenticated(true);
    return response.data.user;
  }

  function logout() {
    clearAuthSession();
    setUser(null);
    setIsAuthenticated(false);
  }

  const value = useMemo(
    () => ({
      user,
      isAuthenticated,
      register,
      login,
      logout,
    }),
    [user, isAuthenticated]
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error("useAuth must be used inside AuthProvider.");
  }
  return context;
}

