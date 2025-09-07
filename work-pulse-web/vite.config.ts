import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  server: {
    host: "127.0.0.1",   // força IPv4 loopback
    port: 5173,
    strictPort: true,    // se a 5173 estiver ocupada, dá erro (não muda de porta)
    open: true,          // abre o browser automaticamente
  },
});
