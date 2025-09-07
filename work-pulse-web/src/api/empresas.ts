// src/api/empresas.ts
import api from "./client";

export type Empresa = {
  id: number;
  nome: string;
  [k: string]: any;
};

export async function listEmpresas(): Promise<Empresa[]> {
  const { data } = await api.get("/api/empresas/");
  if (Array.isArray(data)) return data;
  if (data && Array.isArray(data.results)) return data.results;
  return [];
}
