import { Link } from "react-router-dom";

export default function HomePage() {
  return (
    <section className="container py-5">
      <div className="row align-items-center g-4">
        <div className="col-lg-8">
          <p className="text-uppercase text-primary fw-semibold mb-2">Career Intelligence</p>
          <h1 className="display-5 fw-bold mb-3">AI Career Intelligence Platform</h1>
          <p className="lead text-secondary mb-0">
            Analyze resumes, compare skills with job-market demand, predict employability,
            and recommend focused learning paths.
          </p>
          <div className="d-flex gap-2 mt-4">
            <Link className="btn btn-primary" to="/register">
              Get started
            </Link>
            <Link className="btn btn-outline-primary" to="/login">
              Login
            </Link>
          </div>
        </div>
      </div>
    </section>
  );
}
