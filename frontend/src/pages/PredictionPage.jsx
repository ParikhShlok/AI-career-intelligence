import { useEffect, useState } from "react";
import { fetchPredictionInputs, runPrediction } from "../api/predictionApi";

export default function PredictionPage() {
  const [cgpa, setCgpa] = useState(7.5);
  const [skills, setSkills] = useState(0);
  const [projects, setProjects] = useState(0);
  const [internship, setInternship] = useState(0);
  const [certifications, setCertifications] = useState(0);
  const [dsa, setDsa] = useState(6);
  const [communication, setCommunication] = useState(6);
  const [resumeTitle, setResumeTitle] = useState("");
  const [resumeId, setResumeId] = useState(null);

  const [prediction, setPrediction] = useState(null);
  const [isLoading, setIsLoading] = useState(true);
  const [isPredicting, setIsPredicting] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadInputs() {
      try {
        const response = await fetchPredictionInputs();
        const data = response.data;
        setCgpa(data.cgpa);
        setSkills(data.skills);
        setProjects(data.projects);
        setInternship(data.internship);
        setCertifications(data.certifications);
        setDsa(data.dsa);
        setCommunication(data.communication);
        setResumeTitle(data.resume_title || "");
        setResumeId(data.resume_id);
      } catch (err) {
        setError("Unable to load initial metrics from resume.");
      } finally {
        setIsLoading(false);
      }
    }
    loadInputs();
  }, []);

  async function handlePredict(e) {
    e.preventDefault();
    setError("");
    setIsPredicting(true);

    try {
      const payload = {
        cgpa: parseFloat(cgpa),
        skills: parseInt(skills),
        projects: parseInt(projects),
        internship: parseInt(internship),
        certifications: parseInt(certifications),
        dsa: parseInt(dsa),
        communication: parseInt(communication),
        resume_id: resumeId,
      };
      const response = await runPrediction(payload);
      setPrediction(response.data);
    } catch (err) {
      setError(
        err.response?.data?.error ||
        "Failed to run predictions. Please check that backend ML model is trained."
      );
    } finally {
      setIsPredicting(false);
    }
  }

  // Get color for employability score
  function getScoreColorClass(score) {
    if (score >= 80) return "bg-success";
    if (score >= 60) return "bg-primary";
    if (score >= 40) return "bg-warning";
    return "bg-danger";
  }

  return (
    <section className="container py-4">
      <div className="mb-4">
        <p className="text-uppercase text-primary fw-semibold mb-1">AI Prediction</p>
        <h1 className="h2 fw-bold mb-1">Employability & Salary Forecaster</h1>
        <p className="text-secondary mb-0">
          We use a multi-output neural network trained on market data to analyze your chances, roles, and potential packages.
        </p>
      </div>

      {error && <div className="alert alert-danger">{error}</div>}

      {isLoading ? (
        <div className="text-center py-5">
          <div className="spinner-border text-primary" role="status">
            <span className="visually-hidden">Loading...</span>
          </div>
          <p className="text-secondary mt-2">Parsing profile metrics...</p>
        </div>
      ) : (
        <div className="row g-4">
          {/* Left Column: Form Controls */}
          <div className="col-lg-5">
            <div className="card border-0 shadow-sm h-100">
              <div className="card-body p-4">
                <h2 className="h5 fw-bold mb-3">Adjust Your Profile Metrics</h2>
                
                {resumeTitle ? (
                  <div className="alert alert-light border small mb-3 py-2 px-3">
                    <span className="fw-semibold text-success">Linked Resume:</span> {resumeTitle}
                    <br />
                    <span className="text-secondary small">Skills & projects count auto-extracted.</span>
                  </div>
                ) : (
                  <div className="alert alert-light border small mb-3 py-2 px-3">
                    <span className="text-secondary">No resume uploaded. Using default baseline metrics.</span>
                  </div>
                )}

                <form onSubmit={handlePredict}>
                  {/* CGPA */}
                  <div className="mb-3">
                    <div className="d-flex justify-content-between">
                      <label className="form-label mb-1" htmlFor="cgpa">Academic CGPA</label>
                      <span className="text-primary fw-semibold">{cgpa}</span>
                    </div>
                    <input
                      type="range"
                      className="form-range"
                      id="cgpa"
                      min="5.0"
                      max="10.0"
                      step="0.1"
                      value={cgpa}
                      onChange={(e) => setCgpa(e.target.value)}
                    />
                  </div>

                  {/* Skills Count */}
                  <div className="mb-3">
                    <div className="d-flex justify-content-between">
                      <label className="form-label mb-1" htmlFor="skills">Number of Tech Skills</label>
                      <span className="text-primary fw-semibold">{skills}</span>
                    </div>
                    <input
                      type="range"
                      className="form-range"
                      id="skills"
                      min="0"
                      max="20"
                      step="1"
                      value={skills}
                      onChange={(e) => setSkills(e.target.value)}
                    />
                  </div>

                  {/* Projects Count */}
                  <div className="mb-3">
                    <div className="d-flex justify-content-between">
                      <label className="form-label mb-1" htmlFor="projects">Completed Projects</label>
                      <span className="text-primary fw-semibold">{projects}</span>
                    </div>
                    <input
                      type="range"
                      className="form-range"
                      id="projects"
                      min="0"
                      max="10"
                      step="1"
                      value={projects}
                      onChange={(e) => setProjects(e.target.value)}
                    />
                  </div>

                  {/* Internship Toggle */}
                  <div className="mb-3">
                    <label className="form-label" htmlFor="internship">Prior Internship Experience</label>
                    <select
                      className="form-select"
                      id="internship"
                      value={internship}
                      onChange={(e) => setInternship(parseInt(e.target.value))}
                    >
                      <option value="0">No, I do not have prior internships</option>
                      <option value="1">Yes, I have completed internships</option>
                    </select>
                  </div>

                  {/* Certifications Count */}
                  <div className="mb-3">
                    <div className="d-flex justify-content-between">
                      <label className="form-label mb-1" htmlFor="certifications">Certifications</label>
                      <span className="text-primary fw-semibold">{certifications}</span>
                    </div>
                    <input
                      type="range"
                      className="form-range"
                      id="certifications"
                      min="0"
                      max="8"
                      step="1"
                      value={certifications}
                      onChange={(e) => setCertifications(e.target.value)}
                    />
                  </div>

                  {/* DSA rating */}
                  <div className="mb-3">
                    <div className="d-flex justify-content-between">
                      <label className="form-label mb-1" htmlFor="dsa">DSA & Problem Solving (1-10)</label>
                      <span className="text-primary fw-semibold">{dsa} / 10</span>
                    </div>
                    <input
                      type="range"
                      className="form-range"
                      id="dsa"
                      min="1"
                      max="10"
                      step="1"
                      value={dsa}
                      onChange={(e) => setDsa(e.target.value)}
                    />
                  </div>

                  {/* Communication rating */}
                  <div className="mb-3">
                    <div className="d-flex justify-content-between">
                      <label className="form-label mb-1" htmlFor="communication">Communication Skills (1-10)</label>
                      <span className="text-primary fw-semibold">{communication} / 10</span>
                    </div>
                    <input
                      type="range"
                      className="form-range"
                      id="communication"
                      min="1"
                      max="10"
                      step="1"
                      value={communication}
                      onChange={(e) => setCommunication(e.target.value)}
                    />
                  </div>

                  <button
                    type="submit"
                    className="btn btn-primary w-100 py-2 mt-2"
                    disabled={isPredicting}
                  >
                    {isPredicting ? "Computing predictions..." : "Run AI Prediction"}
                  </button>
                </form>
              </div>
            </div>
          </div>

          {/* Right Column: Prediction Results */}
          <div className="col-lg-7">
            {prediction ? (
              <div className="d-flex flex-column gap-4 h-100">
                {/* Employability Score */}
                <div className="card border-0 shadow-sm">
                  <div className="card-body p-4">
                    <p className="text-uppercase text-secondary fw-semibold small mb-1">Forecast 1</p>
                    <h3 className="h5 fw-bold mb-3">Employability Confidence</h3>
                    <div className="d-flex align-items-center gap-3">
                      <div className="flex-grow-1">
                        <div className="progress" style={{ height: "20px" }}>
                          <div
                            className={`progress-bar ${getScoreColorClass(prediction.employability_score)}`}
                            role="progressbar"
                            style={{ width: `${prediction.employability_score}%` }}
                            aria-valuenow={prediction.employability_score}
                            aria-valuemin="0"
                            aria-valuemax="100"
                          ></div>
                        </div>
                      </div>
                      <span className="h3 fw-bold mb-0 text-primary">{prediction.employability_score}%</span>
                    </div>
                    <p className="text-secondary small mt-2 mb-0">
                      Based on standard hiring filters: score above 70% indicates high likelihood of clearing resumes screening phase.
                    </p>
                  </div>
                </div>

                {/* Recommended Role */}
                <div className="card border-0 shadow-sm">
                  <div className="card-body p-4">
                    <p className="text-uppercase text-secondary fw-semibold small mb-1">Forecast 2</p>
                    <h3 className="h5 fw-bold mb-2">Suitable Career Path</h3>
                    <div className="d-flex align-items-center gap-3 my-2">
                      <div className="p-3 rounded bg-primary-subtle text-primary">
                        <i className="bi bi-briefcase fs-3"></i>
                      </div>
                      <div>
                        <h4 className="h4 fw-bold mb-0 text-dark">{prediction.suitable_role}</h4>
                        <span className="badge bg-light text-secondary border mt-1">Recommended role</span>
                      </div>
                    </div>
                    <p className="text-secondary small mt-2 mb-0">
                      Our neural network mapped your core developer skillsets, projects count, and DSA capability to current job market expectations.
                    </p>
                  </div>
                </div>

                {/* Recommended Salary Range */}
                <div className="card border-0 shadow-sm">
                  <div className="card-body p-4">
                    <p className="text-uppercase text-secondary fw-semibold small mb-1">Forecast 3</p>
                    <h3 className="h5 fw-bold mb-3">Estimated Salary Range</h3>
                    <div className="d-flex align-items-baseline gap-2 mb-2">
                      <span className="h2 fw-bold text-success">
                        {prediction.salary_range_min} - {prediction.salary_range_max}
                      </span>
                      <span className="h5 text-secondary mb-0">LPA ({prediction.salary_currency})</span>
                    </div>
                    <div className="salary-bar-container bg-light rounded p-2 border border-dashed">
                      <div className="d-flex justify-content-between small text-secondary">
                        <span>Min Package</span>
                        <span>Estimated Midpoint</span>
                        <span>Max Package</span>
                      </div>
                    </div>
                    <p className="text-secondary small mt-3 mb-0">
                      Predictions are calibrated in Lakhs Per Annum (LPA) based on current Indian job listings for corresponding roles and levels.
                    </p>
                  </div>
                </div>
              </div>
            ) : (
              <div className="card border-0 shadow-sm h-100 d-flex align-items-center justify-content-center text-center p-5">
                <div className="p-4 bg-light rounded-circle mb-3">
                  <i className="bi bi-cpu fs-1 text-primary"></i>
                </div>
                <h3 className="h4 fw-bold text-dark mb-2">Awaiting AI Computation</h3>
                <p className="text-secondary max-width-350 mb-0">
                  Please review the profile metrics on the left, then click the "Run AI Prediction" button to run prediction calculations.
                </p>
              </div>
            )}
          </div>
        </div>
      )}
    </section>
  );
}
