import { createContext, useContext, useMemo, useState } from "react";
import { login as doLogin, logout as doLogout, isAuthenticated } from "./auth";

type AuthCtx = {
  signed: boolean;
  login: (u: string, p: string) => Promise<void>;
  logout: () => void;
};

const Ctx = createContext<AuthCtx>({} as any);

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [signed, setSigned] = useState(isAuthenticated());

  const value = useMemo(
    () => ({
      signed,
      login: async (u: string, p: string) => {
        await doLogin(u, p);
        setSigned(true);
      },
      logout: () => {
        doLogout();
        setSigned(false);
      },
    }),
    [signed]
  );

  return <Ctx.Provider value={value}>{children}</Ctx.Provider>;
};

export const useAuth = () => useContext(Ctx);
