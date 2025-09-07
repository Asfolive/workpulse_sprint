import api from "./client";

export type Pulse = {
  id?: number;
  titulo?: string;
  descricao?: string;
  criado_em?: string;
  equipe?: number | null;
  [k: string]: any;
};

export async function listPulses(): Promise<Pulse[]> {
  const { data } = await api.get("/api/pulses/");
  if (Array.isArray(data)) return data;
  if (data && Array.isArray(data.results)) return data.results;
  return [];
}

export async function createPulse(payload: Omit<Pulse, "id">) {
  const { data } = await api.post("/api/pulses/", payload);
  return data as Pulse;
}

export async function updatePulse(id: number, payload: Partial<Pulse>) {
  const { data } = await api.put(`/api/pulses/${id}/`, payload);
  return data as Pulse;
}

export async function deletePulse(id: number) {
  await api.delete(`/api/pulses/${id}/`);
}
