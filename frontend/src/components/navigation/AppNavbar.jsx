import { Link, NavLink, useNavigate } from "react-router-dom";
import { useAuth } from "../../auth/AuthContext";

export default function AppNavbar() {
  const { isAuthenticated, logout, user } = useAuth();
  const navigate = useNavigate();

  function handleLogout() {
    logout();
    navigate("/");
  }

  return (
    <nav className="navbar navbar-expand-lg">
      <div className="container">
        <Link className="navbar-brand" to="/">
          AI Career Intelligence
        </Link>
        <div className="d-flex align-items-center gap-3">
          {isAuthenticated ? (
            <>
              <div className="d-flex align-items-center gap-1">
                <NavLink className={({ isActive }) => "nav-link-pill" + (isActive ? " active" : "")} to="/dashboard">
                  Dashboard
                </NavLink>
                <NavLink className={({ isActive }) => "nav-link-pill" + (isActive ? " active" : "")} to="/resumes">
                  Resume
                </NavLink>
                <NavLink className={({ isActive }) => "nav-link-pill" + (isActive ? " active" : "")} to="/jobs">
                  Jobs
                </NavLink>
                <NavLink className={({ isActive }) => "nav-link-pill" + (isActive ? " active" : "")} to="/matching">
                  Match
                </NavLink>
                <NavLink className={({ isActive }) => "nav-link-pill" + (isActive ? " active" : "")} to="/recommendations">
                  Learn
                </NavLink>
              </div>
              <span className="small text-muted d-none d-md-inline ms-2">Welcome, {user?.username}</span>
              <button className="btn btn-primary btn-sm ms-2" type="button" onClick={handleLogout}>
                Logout
              </button>
            </>
          ) : (
            <>
              <NavLink className={({ isActive }) => "nav-link-pill" + (isActive ? " active" : "")} to="/login">
                Login
              </NavLink>
              <NavLink className="btn btn-primary btn-sm ms-2" to="/register">
                Register
              </NavLink>
            </>
          )}
        </div>
      </div>
    </nav>
  );
}
