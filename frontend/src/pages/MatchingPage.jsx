import { useEffect, useState } from "react";
import { analyzeMatches, fetchLatestMatches } from "../api/matchApi";

function SkillBadges({ skills, variant = "light" }) {
  if (!skills?.length) {
    return <span className="text-secondary small">None</span>;
  }

  return (
    <div className="d-flex flex-wrap gap-2">
      {skills.map((skill) => (
        <span className={`badge text-bg-${variant} ${variant === "light" ? "border" : ""}`} key={skill}>
          {skill}
        </span>
      ))}
    </div>
  );
}

function formatSalary(match) {
  if (!match.salary_min && !match.salary_max) {
    return "Salary not listed";
  }
  const minimum = match.salary_min ? match.salary_min.toLocaleString("en-IN") : "0";
  const maximum = match.salary_max ? match.salary_max.toLocaleString("en-IN") : "open";
  return `${match.salary_currency} ${minimum} - ${maximum}`;
}

export default function MatchingPage() {
  const [targetRole, setTargetRole] = useState("");
  const [limit, setLimit] = useState(10);
  const [analysis, setAnalysis] = useState(null);
  const [latest, setLatest] = useState(null);
  const [error, setError] = useState("");
  const [isLoading, setIsLoading] = useState(true);
  const [isAnalyzing, setIsAnalyzing] = useState(false);

  useEffect(() => {
    async function loadLatest() {
      try {
        const response = await fetchLatestMatches();
        setLatest(response.data);
      } catch {
        setError("Unable to load previous match results.");
      } finally {
        setIsLoading(false);
      }
    }

    loadLatest();
  }, []);

  async function handleAnalyze(event) {
    event.preventDefault();
    setError("");
    setIsAnalyzing(true);

    try {
      const response = await analyzeMatches({
        target_role: targetRole,
        limit,
      });
      setAnalysis(response.data);
      setLatest(null);
    } catch (apiError) {
      const detail = apiError.response?.data?.detail;
      setError(detail || "Unable to analyze resume matches. Upload a resume and collect jobs first.");
    } finally {
      setIsAnalyzing(false);
    }
  }

  const activeResume = analysis?.resume_title || latest?.resume?.title;
  const activeMatches = analysis?.matches || latest?.matches || [];
  const missingSkills = analysis?.missing_skills || [];

  return (
    <section className="container py-4">
      <div className="d-flex flex-column flex-md-row justify-content-between gap-3 mb-4">
        <div>
          <p className="text-uppercase text-primary fw-semibold mb-1">Matching</p>
          <h1 className="h2 fw-bold mb-1">Resume Match Analysis</h1>
          <p className="text-secondary mb-0">
            Compare your latest resume against stored job listings and identify missing skills.
          </p>
        </div>
        {analysis && (
          <div className="text-md-end">
            <p className="text-secondary mb-1">Average match</p>
            <p className="h3 fw-bold mb-0">{analysis.average_match_percentage}%</p>
          </div>
        )}
      </div>

      {error && <div className="alert alert-danger">{error}</div>}

      <form className="card border-0 shadow-sm mb-4" onSubmit={handleAnalyze}>
        <div className="card-body">
          <div className="row g-3 align-items-end">
            <div className="col-md-7">
              <label className="form-label" htmlFor="target-role">
                Target role filter
              </label>
              <input
                className="form-control"
                id="target-role"
                value={targetRole}
                onChange={(event) => setTargetRole(event.target.value)}
                placeholder="data analyst"
              />
            </div>
            <div className="col-md-3">
              <label className="form-label" htmlFor="limit">
                Jobs to compare
              </label>
              <input
                className="form-control"
                id="limit"
                type="number"
                min="1"
                max="50"
                value={limit}
                onChange={(event) => setLimit(Number(event.target.value))}
              />
            </div>
            <div className="col-md-2">
              <button className="btn btn-primary w-100" type="submit" disabled={isAnalyzing}>
                {isAnalyzing ? "Analyzing..." : "Analyze"}
              </button>
            </div>
          </div>
        </div>
      </form>

      <div className="row g-3 mb-4">
        <div className="col-lg-5">
          <div className="card border-0 shadow-sm h-100">
            <div className="card-body">
              <h2 className="h5 fw-bold mb-2">Active Resume</h2>
              <p className="text-secondary mb-0">
                {isLoading ? "Loading..." : activeResume || "No resume match data available yet."}
              </p>
            </div>
          </div>
        </div>
        <div className="col-lg-7">
          <div className="card border-0 shadow-sm h-100">
            <div className="card-body">
              <h2 className="h5 fw-bold mb-3">Top Missing Skills</h2>
              {missingSkills.length ? (
                <div className="d-flex flex-wrap gap-2">
                  {missingSkills.slice(0, 12).map((item) => (
                    <span className="badge text-bg-warning" key={item.skill}>
                      {item.skill} ({item.count})
                    </span>
                  ))}
                </div>
              ) : (
                <p className="text-secondary mb-0">Run a fresh analysis to rank missing skills.</p>
              )}
            </div>
          </div>
        </div>
      </div>

      <div className="card border-0 shadow-sm">
        <div className="card-body">
          <h2 className="h5 fw-bold mb-3">Job-Level Matches</h2>
          {activeMatches.length ? (
            <div className="d-flex flex-column gap-3">
              {activeMatches.map((match) => (
                <article className="border rounded p-3" key={match.id}>
                  <div className="d-flex flex-column flex-lg-row justify-content-between gap-2 mb-3">
                    <div>
                      <h3 className="h5 fw-bold mb-1">{match.job_role}</h3>
                      <p className="text-secondary mb-0">
                        {match.company} {match.location ? `- ${match.location}` : ""}
                      </p>
                    </div>
                    <div className="text-lg-end">
                      <p className="h4 fw-bold mb-1">{match.match_percentage}%</p>
                      <p className="text-secondary small mb-0">{formatSalary(match)}</p>
                    </div>
                  </div>
                  <div className="row g-3">
                    <div className="col-md-4">
                      <p className="fw-semibold mb-2">Matched</p>
                      <SkillBadges skills={match.matched_skills} variant="success" />
                    </div>
                    <div className="col-md-4">
                      <p className="fw-semibold mb-2">Missing</p>
                      <SkillBadges skills={match.missing_skills} variant="warning" />
                    </div>
                    <div className="col-md-4">
                      <p className="fw-semibold mb-2">Extra resume skills</p>
                      <SkillBadges skills={match.extra_resume_skills} />
                    </div>
                  </div>
                </article>
              ))}
            </div>
          ) : (
            <p className="text-secondary mb-0">
              No match results yet. Upload a resume, collect job data, then run analysis.
            </p>
          )}
        </div>
      </div>
    </section>
  );
}

