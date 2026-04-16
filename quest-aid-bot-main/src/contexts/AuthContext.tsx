import React, { createContext, useContext, useState, useEffect } from "react";

interface User {
  id: number;
  username: string;
  email: string;
  created_at: string;
}

interface AuthContextType {
  user: User | null;
  accessToken: string | null;
  isLoading: boolean;
  login: (email: string, password: string) => Promise<void>;
  signup: (username: string, email: string, password: string) => Promise<void>;
  logout: () => Promise<void>;
  refreshAccessToken: () => Promise<string | null>;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error("useAuth must be used within an AuthProvider");
  }
  return context;
};

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  // Default user when no authentication is required
  const [user, setUser] = useState<User | null>({
    id: 1,
    username: "anonymous",
    email: "user@example.com",
    created_at: new Date().toISOString(),
  });
  const [accessToken, setAccessToken] = useState<string | null>("no-auth-required");
  const [isLoading, setIsLoading] = useState(false);

  useEffect(() => {
    setIsLoading(false);
  }, []);

  // No-op authentication functions
  const login = async (email: string, password: string) => {
    setUser({
      id: 1,
      username: "anonymous",
      email: email,
      created_at: new Date().toISOString(),
    });
    setAccessToken("no-auth-required");
  };

  const signup = async (username: string, email: string, password: string) => {
    setUser({
      id: 1,
      username: username,
      email: email,
      created_at: new Date().toISOString(),
    });
    setAccessToken("no-auth-required");
  };

  const logout = async () => {
    // Just reset to default anonymous user
    setUser({
      id: 1,
      username: "anonymous",
      email: "user@example.com",
      created_at: new Date().toISOString(),
    });
    setAccessToken("no-auth-required");
  };

  const refreshAccessToken = async () => {
    return "no-auth-required";
  };

  return (
    <AuthContext.Provider
      value={{
        user,
        accessToken,
        isLoading,
        login,
        signup,
        logout,
        refreshAccessToken,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
};
