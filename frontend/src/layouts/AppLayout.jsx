import { Outlet, useLocation } from "react-router-dom";
import AppNavbar from "../components/navigation/AppNavbar.jsx";

export default function AppLayout() {
  const location = useLocation();
  const isHomePage = location.pathname === "/";

  return (
    <main className="min-vh-100 bg-light">
      {!isHomePage && <AppNavbar />}
      <Outlet />
    </main>
  );
}
