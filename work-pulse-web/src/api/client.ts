import axios from "axios";

const client = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000",
  // antes: withCredentials: true,
  withCredentials: false, // <- NÃO enviar cookies; JWT vai no header Authorization
});

// carrega token salvo (se houver)
const TOKEN_KEY = "jwt_token";
const t = localStorage.getItem(TOKEN_KEY);
if (t) client.defaults.headers.common["Authorization"] = `Bearer ${t}`;

export default client;
