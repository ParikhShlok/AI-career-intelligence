import { useAuth } from "../auth/AuthContext";
import { Link } from "react-router-dom";

export default function DashboardPage() {
  const { user } = useAuth();

  return (
    <section className="container py-4">
      <div className="d-flex flex-column flex-md-row justify-content-between gap-3 mb-4">
        <div>
          <p className="text-uppercase text-primary fw-semibold mb-1">Dashboard</p>
          <h1 className="h2 fw-bold mb-1">Career Intelligence Overview</h1>
          <p className="text-secondary mb-0">
            Welcome, {user?.first_name || user?.username}. Your resume and market insights will appear here.
          </p>
        </div>
        <div>
          <div className="d-flex gap-2">
            <Link className="btn btn-outline-primary" to="/matching">
              Match resume
            </Link>
            <Link className="btn btn-outline-primary" to="/jobs">
              View jobs
            </Link>
            <Link className="btn btn-outline-primary" to="/prediction">
              AI Predictor
            </Link>
            <Link className="btn btn-primary" to="/resumes">
              Upload resume
            </Link>
          </div>
        </div>
      </div>
      <div className="row g-3">
        <div className="col-md-4">
          <div className="card border-0 shadow-sm h-100">
            <div className="card-body">
              <p className="text-secondary mb-1">Resume Score</p>
              <h2 className="h4 fw-bold mb-0">Pending upload</h2>
            </div>
          </div>
        </div>
        <div className="col-md-4">
          <div className="card border-0 shadow-sm h-100">
            <div className="card-body d-flex flex-column justify-content-between">
              <div>
                <p className="text-secondary mb-1">Employability Score</p>
                <h2 className="h4 fw-bold mb-0">Awaiting input</h2>
              </div>
              <Link className="btn btn-sm btn-outline-primary mt-2 align-self-start" to="/prediction">
                Run prediction
              </Link>
            </div>
          </div>
        </div>
        <div className="col-md-4">
          <div className="card border-0 shadow-sm h-100">
            <div className="card-body d-flex flex-column justify-content-between">
              <div>
                <p className="text-secondary mb-1">Recommended Role</p>
                <h2 className="h4 fw-bold mb-0">Awaiting forecast</h2>
              </div>
              <Link className="btn btn-sm btn-outline-primary mt-2 align-self-start" to="/prediction">
                Analyze role
              </Link>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
