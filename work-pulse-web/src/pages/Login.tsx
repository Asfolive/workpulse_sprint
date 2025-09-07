import { useState } from "react";
import { Container, Box, TextField, Button, Typography, Paper } from "@mui/material";
import { useAuth } from "../auth/AuthContext";
import { useNavigate } from "react-router-dom";

export default function Login() {
  const { login } = useAuth();
  const nav = useNavigate();
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [loading, setLoading] = useState(false);
  const [err, setErr] = useState<string | null>(null);

  const onSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setErr(null);
    setLoading(true);
    try {
      await login(username, password);
      nav("/app", { replace: true }); // <- redireciona pro Dashboard
    } catch {
      setErr("Usuário ou senha inválidos");
    } finally {
      setLoading(false);
    }
  };

  return (
    <Container maxWidth="xs">
      <Box mt={10} component={Paper} p={4} elevation={3}>
        <Typography variant="h5" mb={2}>Entrar</Typography>
        <form onSubmit={onSubmit}>
          <TextField
            label="Usuário"
            fullWidth
            margin="normal"
            value={username}
            onChange={(e) => setUsername(e.target.value)}
            autoFocus
          />
          <TextField
            label="Senha"
            type="password"
            fullWidth
            margin="normal"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
          />
          {err && <Typography color="error" mt={1}>{err}</Typography>}
          <Button
            type="submit"
            variant="contained"
            fullWidth
            disabled={loading || !username || !password}
            sx={{ mt: 2 }}
          >
            {loading ? "Entrando..." : "Entrar"}
          </Button>
        </form>
      </Box>
    </Container>
  );
}
