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
    <nav className="navbar navbar-expand-lg bg-white border-bottom">
      <div className="container">
        <Link className="navbar-brand fw-bold" to="/">
          AI Career Intelligence
        </Link>
        <div className="d-flex align-items-center gap-2">
          {isAuthenticated ? (
            <>
              <NavLink className="btn btn-outline-primary btn-sm" to="/dashboard">
                Dashboard
              </NavLink>
              <NavLink className="btn btn-outline-primary btn-sm" to="/resumes">
                Resume
              </NavLink>
              <NavLink className="btn btn-outline-primary btn-sm" to="/jobs">
                Jobs
              </NavLink>
              <NavLink className="btn btn-outline-primary btn-sm" to="/matching">
                Match
              </NavLink>
              <NavLink className="btn btn-outline-primary btn-sm" to="/recommendations">
                Learn
              </NavLink>
              <span className="small text-secondary d-none d-md-inline">{user?.username}</span>
              <button className="btn btn-primary btn-sm" type="button" onClick={handleLogout}>
                Logout
              </button>
            </>
          ) : (
            <>
              <NavLink className="btn btn-outline-primary btn-sm" to="/login">
                Login
              </NavLink>
              <NavLink className="btn btn-primary btn-sm" to="/register">
                Register
              </NavLink>
            </>
          )}
        </div>
      </div>
    </nav>
  );
}
