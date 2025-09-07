import { Navigate, Outlet } from "react-router-dom";
import { useAuth } from "./AuthContext";

export default function ProtectedRoute() {
  const { signed } = useAuth();
  return signed ? <Outlet /> : <Navigate to="/login" replace />;
}
