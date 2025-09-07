import { useEffect, useMemo, useState } from "react";
import {
  Container, Typography, Paper, Box, Button,
  Table, TableHead, TableRow, TableCell, TableBody,
  Alert, CircularProgress, Dialog, DialogTitle, DialogContent,
  TextField, DialogActions, IconButton
} from "@mui/material";
import EditIcon from "@mui/icons-material/Edit";
import DeleteIcon from "@mui/icons-material/Delete";
import { listEquipes, createEquipe, updateEquipe, deleteEquipe } from "../api/equipes";
import type { Equipe } from "../api/equipes";
function formatVal(v: unknown) {
  if (v == null) return "";
  if (typeof v === "string" && /^\d{4}-\d{2}-\d{2}T/.test(v)) {
    const d = new Date(v);
    if (!isNaN(d.getTime())) return d.toLocaleString();
  }
  if (typeof v === "object") return JSON.stringify(v);
  return String(v);
}

export default function Dashboard() {
  const [items, setItems] = useState<Equipe[]>([]);
  const [loading, setLoading] = useState(false);
  const [err, setErr] = useState<string | null>(null);

  // modal
  const [open, setOpen] = useState(false);
  const [editing, setEditing] = useState<Equipe | null>(null);
  const [nome, setNome] = useState("");
  const [empresaId, setEmpresaId] = useState<string>("");
  const [saving, setSaving] = useState(false);
  const [formErr, setFormErr] = useState<string | null>(null);

  const columns = useMemo(() => {
    const keys = new Set<string>();
    items.slice(0, 5).forEach((it) =>
      Object.keys(it || {}).forEach((k) => keys.add(k))
    );
    const arr = Array.from(keys);
    arr.sort((a, b) => (a === "id" ? -1 : b === "id" ? 1 : a.localeCompare(b)));
    return arr;
  }, [items]);

  const load = async () => {
    try {
      setErr(null);
      setLoading(true);
      const data = await listEquipes();
      setItems(data);
    } catch (e) {
      console.error(e);
      setErr("Falha ao carregar /api/equipes/. Está logado? O endpoint existe?");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    void load();
  }, []);

  const openCreate = () => {
    setEditing(null);
    setNome("");
    setEmpresaId("");
    setFormErr(null);
    setOpen(true);
  };

  const openEdit = (row: Equipe) => {
    setEditing(row);
    setNome(row.nome ?? "");
    setEmpresaId(row.empresa == null ? "" : String(row.empresa));
    setFormErr(null);
    setOpen(true);
  };

  const parseEmpresa = (value: string): number | null => {
    const trimmed = value.trim();
    if (!trimmed) return null;
    const n = Number(trimmed);
    return Number.isFinite(n) ? n : null;
  };

  const onSave = async () => {
    try {
      setFormErr(null);
      setSaving(true);

      const empresa = parseEmpresa(empresaId);
      const createPayload: Omit<Equipe, "id"> = { nome, empresa };

      if (editing?.id != null) {
        const updatePayload: Partial<Equipe> = { nome, empresa };
        const updated = await updateEquipe(editing.id, updatePayload);
        setItems((old) => old.map((i) => (i.id === editing.id ? updated : i)));
      } else {
        const created = await createEquipe(createPayload);
        setItems((old) => [created, ...old]);
      }

      setOpen(false);
    } catch (e: any) {
      console.error(e);
      if (e?.response?.data) {
        const d = e.response.data;
        setFormErr(typeof d === "string" ? d : JSON.stringify(d));
      } else {
        setFormErr("Erro ao salvar. Veja o console para detalhes.");
      }
    } finally {
      setSaving(false);
    }
  };

  const onDelete = async (row: Equipe) => {
    if (!row.id) return;
    const ok = confirm(`Excluir equipe #${row.id}?`);
    if (!ok) return;
    try {
      await deleteEquipe(row.id);
      setItems((old) => old.filter((i) => i.id !== row.id));
    } catch (e) {
      console.error(e);
      alert("Falha ao excluir. Veja o console para detalhes.");
    }
  };

  const handleClose = () => {
    if (!saving) setOpen(false);
  };

  return (
    <Container maxWidth="lg">
      <Box mt={4} component={Paper} p={3}>
        <Box display="flex" justifyContent="space-between" alignItems="center" mb={2}>
          <Typography variant="h5">Equipes</Typography>
          <Box display="flex" gap={1}>
            <Button variant="outlined" onClick={load} disabled={loading}>
              {loading ? "Atualizando..." : "Atualizar"}
            </Button>
            <Button variant="contained" onClick={openCreate}>Nova equipe</Button>
          </Box>
        </Box>

        {err && (
          <Alert severity="error" sx={{ mb: 2 }}>
            {err}
          </Alert>
        )}

        {loading && !items.length && <CircularProgress />}

        {!loading && !items.length && !err && (
          <Alert severity="info">Nenhuma equipe encontrada.</Alert>
        )}

        {items.length > 0 && (
          <Box sx={{ overflow: "auto" }}>
            <Table size="small">
              <TableHead>
                <TableRow>
                  {columns.map((col) => (
                    <TableCell key={col}>{col}</TableCell>
                  ))}
                  <TableCell align="right">Ações</TableCell>
                </TableRow>
              </TableHead>
              <TableBody>
                {items.map((row) => (
                  <TableRow key={row.id ?? JSON.stringify(row)}>
                    {columns.map((col) => (
                      <TableCell key={col}>
                        {formatVal((row as Record<string, unknown>)[col])}
                      </TableCell>
                    ))}
                    <TableCell align="right" sx={{ whiteSpace: "nowrap" }}>
                      <IconButton aria-label="editar" onClick={() => openEdit(row)}>
                        <EditIcon />
                      </IconButton>
                      <IconButton
                        aria-label="excluir"
                        color="error"
                        onClick={() => onDelete(row)}
                      >
                        <DeleteIcon />
                      </IconButton>
                    </TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          </Box>
        )}
      </Box>

      {/* Diálogo de criação/edição */}
      <Dialog open={open} onClose={handleClose} fullWidth maxWidth="sm">
        <DialogTitle>{editing ? "Editar equipe" : "Nova equipe"}</DialogTitle>
        <DialogContent dividers>
          {formErr && (
            <Alert severity="error" sx={{ mb: 2 }}>
              {formErr}
            </Alert>
          )}
          <Box display="flex" flexDirection="column" gap={2} mt={1}>
            <TextField
              label="Nome"
              value={nome}
              onChange={(e) => setNome(e.target.value)}
              fullWidth
              autoFocus
            />
            <TextField
              label="Empresa (ID)"
              value={empresaId}
              onChange={(e) => setEmpresaId(e.target.value)}
              helperText="Informe o ID da empresa (deixe vazio para null)."
              fullWidth
            />
          </Box>
        </DialogContent>
        <DialogActions>
          <Button onClick={handleClose} disabled={saving}>Cancelar</Button>
          <Button variant="contained" onClick={onSave} disabled={saving}>
            {saving ? "Salvando..." : "Salvar"}
          </Button>
        </DialogActions>
      </Dialog>
    </Container>
  );
}
