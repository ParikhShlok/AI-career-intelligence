import { useEffect, useState } from "react";
import { fetchJobs, fetchJobTrends } from "../api/jobApi";

function TrendList({ title, items, labelKey }) {
  return (
    <div className="card border-0 shadow-sm h-100">
      <div className="card-body">
        <h2 className="h5 fw-bold mb-3">{title}</h2>
        {items?.length ? (
          <div className="d-flex flex-column gap-2">
            {items.map((item) => (
              <div className="d-flex justify-content-between align-items-center" key={item[labelKey]}>
                <span>{item[labelKey]}</span>
                <span className="badge text-bg-primary">{item.count}</span>
              </div>
            ))}
          </div>
        ) : (
          <p className="text-secondary mb-0">No trend data yet.</p>
        )}
      </div>
    </div>
  );
}

function formatSalary(job) {
  if (!job.salary_min && !job.salary_max) {
    return "Salary not listed";
  }
  const minimum = job.salary_min ? job.salary_min.toLocaleString("en-IN") : "0";
  const maximum = job.salary_max ? job.salary_max.toLocaleString("en-IN") : "open";
  return `${job.salary_currency} ${minimum} - ${maximum}`;
}

function formatExperience(job) {
  if (!job.experience_min_years && !job.experience_max_years) {
    return "Experience not listed";
  }
  const minimum = job.experience_min_years ?? 0;
  const maximum = job.experience_max_years ?? "open";
  return `${minimum} - ${maximum} years`;
}

export default function JobMarketPage() {
  const [jobs, setJobs] = useState([]);
  const [trends, setTrends] = useState({ skills: [], roles: [], total_jobs: 0 });
  const [filters, setFilters] = useState({ role: "", skill: "" });
  const [error, setError] = useState("");
  const [isLoading, setIsLoading] = useState(true);

  async function loadMarketData(activeFilters = filters) {
    setError("");
    setIsLoading(true);
    try {
      const params = Object.fromEntries(
        Object.entries(activeFilters).filter(([, value]) => value.trim())
      );
      const [jobsResponse, trendsResponse] = await Promise.all([
        fetchJobs(params),
        fetchJobTrends(),
      ]);
      setJobs(jobsResponse.data);
      setTrends(trendsResponse.data);
    } catch {
      setError("Unable to load job market data.");
    } finally {
      setIsLoading(false);
    }
  }

  useEffect(() => {
    loadMarketData();
  }, []);

  function updateFilter(event) {
    setFilters((current) => ({
      ...current,
      [event.target.name]: event.target.value,
    }));
  }

  function handleSubmit(event) {
    event.preventDefault();
    loadMarketData(filters);
  }

  return (
    <section className="container py-4">
      <div className="d-flex flex-column flex-md-row justify-content-between gap-3 mb-4">
        <div>
          <p className="text-uppercase text-primary fw-semibold mb-1">Job Market</p>
          <h1 className="h2 fw-bold mb-1">Collected Job Intelligence</h1>
          <p className="text-secondary mb-0">
            Explore stored job listings, demanded skills, and common role trends.
          </p>
        </div>
        <div className="text-md-end">
          <p className="text-secondary mb-1">Stored listings</p>
          <p className="h3 fw-bold mb-0">{trends.total_jobs}</p>
        </div>
      </div>

      {error && <div className="alert alert-danger">{error}</div>}

      <form className="card border-0 shadow-sm mb-4" onSubmit={handleSubmit}>
        <div className="card-body">
          <div className="row g-3 align-items-end">
            <div className="col-md-5">
              <label className="form-label" htmlFor="role">
                Role contains
              </label>
              <input
                className="form-control"
                id="role"
                name="role"
                value={filters.role}
                onChange={updateFilter}
                placeholder="data analyst"
              />
            </div>
            <div className="col-md-5">
              <label className="form-label" htmlFor="skill">
                Skill
              </label>
              <input
                className="form-control"
                id="skill"
                name="skill"
                value={filters.skill}
                onChange={updateFilter}
                placeholder="python"
              />
            </div>
            <div className="col-md-2">
              <button className="btn btn-primary w-100" type="submit">
                Filter
              </button>
            </div>
          </div>
        </div>
      </form>

      <div className="row g-3 mb-4">
        <div className="col-lg-6">
          <TrendList title="Top Skills" items={trends.skills} labelKey="skill" />
        </div>
        <div className="col-lg-6">
          <TrendList title="Top Roles" items={trends.roles} labelKey="role" />
        </div>
      </div>

      <div className="card border-0 shadow-sm">
        <div className="card-body">
          <h2 className="h5 fw-bold mb-3">Job Listings</h2>
          {isLoading ? (
            <p className="text-secondary mb-0">Loading jobs...</p>
          ) : jobs.length ? (
            <div className="d-flex flex-column gap-3">
              {jobs.map((job) => (
                <article className="border rounded p-3" key={job.id}>
                  <div className="d-flex flex-column flex-lg-row justify-content-between gap-2">
                    <div>
                      <h3 className="h5 fw-bold mb-1">{job.role}</h3>
                      <p className="text-secondary mb-2">
                        {job.company} {job.location ? `- ${job.location}` : ""}
                      </p>
                    </div>
                    <div className="text-lg-end">
                      <p className="mb-1">{formatSalary(job)}</p>
                      <p className="text-secondary small mb-0">{formatExperience(job)}</p>
                    </div>
                  </div>
                  <div className="d-flex flex-wrap gap-2 mb-2">
                    {job.skills.map((skill) => (
                      <span className="badge text-bg-light border" key={skill}>
                        {skill}
                      </span>
                    ))}
                  </div>
                  <p className="text-secondary small mb-0">{job.description}</p>
                </article>
              ))}
            </div>
          ) : (
            <p className="text-secondary mb-0">
              No jobs found yet. Job listings will appear here after market data is collected.
            </p>
          )}
        </div>
      </div>
    </section>
  );
}
