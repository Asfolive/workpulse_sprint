import client from "../api/client";

const TOKEN_KEY = "jwt_token";

export async function login(username: string, password: string) {
  const { data } = await client.post("/api/token/", { username, password });
  const access = data?.access;
  if (!access) throw new Error("Token inválido");
  localStorage.setItem(TOKEN_KEY, access);
  client.defaults.headers.common["Authorization"] = `Bearer ${access}`;
}

export function logout() {
  localStorage.removeItem(TOKEN_KEY);
  delete client.defaults.headers.common["Authorization"];
}

export function isAuthenticated(): boolean {
  const t = localStorage.getItem(TOKEN_KEY);
  if (t) {
    client.defaults.headers.common["Authorization"] = `Bearer ${t}`; // <= tem que ter o $
    return true;
  }
  return false;
}
