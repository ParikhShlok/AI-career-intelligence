import { Outlet } from "react-router-dom";
import AppNavbar from "../components/navigation/AppNavbar.jsx";

export default function AppLayout() {
  return (
    <main className="min-vh-100 bg-light">
      <AppNavbar />
      <Outlet />
    </main>
  );
}
