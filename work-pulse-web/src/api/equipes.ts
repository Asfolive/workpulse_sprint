import api from "./client";

export type Equipe = {
  id?: number;
  nome?: string;
  empresa?: number | null;
  [k: string]: any;
};

export async function listEquipes(): Promise<Equipe[]> {
  const { data } = await api.get("/api/equipes/");
  if (Array.isArray(data)) return data;
  if (data && Array.isArray(data.results)) return data.results;
  return [];
}

export async function createEquipe(payload: Omit<Equipe, "id">) {
  const { data } = await api.post("/api/equipes/", payload);
  return data as Equipe;
}

export async function updateEquipe(id: number, payload: Partial<Equipe>) {
  // se preferir PATCH, troque por api.patch
  const { data } = await api.put(`/api/equipes/${id}/`, payload);
  return data as Equipe;
}

export async function deleteEquipe(id: number) {
  await api.delete(`/api/equipes/${id}/`);
}
