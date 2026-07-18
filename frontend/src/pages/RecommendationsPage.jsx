import { useEffect, useState } from "react";
import { fetchRecommendations } from "../api/recommendApi";

export default function RecommendationsPage() {
  const [data, setData] = useState({ has_resume: false, missing_skills: [], recommendations: [] });
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadRecommendations() {
      try {
        const response = await fetchRecommendations();
        setData(response.data);
      } catch {
        setError("Unable to load learning recommendations.");
      } finally {
        setIsLoading(false);
      }
    }
    loadRecommendations();
  }, []);

  return (
    <section className="container py-4">
      <div className="mb-4">
        <p className="text-uppercase text-primary fw-semibold mb-1">Learning recommendations</p>
        <h1 className="h2 fw-bold mb-1">Skill Development Center</h1>
        <p className="text-secondary mb-0">
          Targeted video tutorials and open-source repositories to help you master your missing skills.
        </p>
      </div>

      {error && <div className="alert alert-danger">{error}</div>}

      {isLoading ? (
        <div className="d-flex justify-content-center py-5">
          <div className="spinner-border text-primary" role="status">
            <span className="visually-hidden">Loading...</span>
          </div>
        </div>
      ) : !data.has_resume ? (
        <div className="card border-0 shadow-sm p-4 text-center">
          <h3 className="h5 fw-bold mb-2">No Resume Found</h3>
          <p className="text-secondary mb-3">
            Upload your resume and analyze job matches first to detect missing skills and see tailored tutorials.
          </p>
        </div>
      ) : data.recommendations.length === 0 ? (
        <div className="card border-0 shadow-sm p-4 text-center text-success">
          <h3 className="h5 fw-bold mb-2">Perfect Match! 🎉</h3>
          <p className="mb-0">
            You match all the required skills for your targets. No missing skills detected.
          </p>
        </div>
      ) : (
        <div className="d-flex flex-column gap-5">
          {data.recommendations.map((recommendation) => (
            <div className="card border-0 shadow-sm overflow-hidden" key={recommendation.skill}>
              <div className="card-header bg-white border-0 py-3 px-4 d-flex align-items-center justify-content-between">
                <h2 className="h4 fw-bold mb-0 text-dark">
                  Focus Skill: <span className="text-primary">{recommendation.skill}</span>
                </h2>
                <span className="badge bg-primary-subtle text-primary border border-primary-subtle rounded-pill px-3 py-2 fw-semibold">
                  Required Skill
                </span>
              </div>

              <div className="card-body p-4 bg-light-subtle">
                <div className="row g-4">
                  {/* YouTube Section */}
                  <div className="col-lg-6">
                    <h3 className="h5 fw-bold mb-3 d-flex align-items-center gap-2">
                      <svg width="20" height="20" fill="red" viewBox="0 0 16 16">
                        <path d="M8.051 1.999h.089c.822.003 4.987.033 6.11.335a2.01 2.01 0 0 1 1.415 1.42c.101.38.172.883.22 1.402l.01.104.022.26.008.104c.065.914.073 1.77.074 1.957v.075c-.001.194-.01 1.108-.104 1.981l-.014.134-.027.26-.008.077a21.725 21.725 0 0 1-.223 1.39a2.01 2.01 0 0 1-1.415 1.42c-1.16.312-5.569.334-6.18.335h-.142c-.309 0-1.587-.006-2.927-.052l-.17-.006-.087-.004-.171-.007-.171-.007c-1.11-.049-2.167-.128-2.654-.26a2.007 2.007 0 0 1-1.415-1.419c-.111-.417-.185-.986-.235-1.558L.09 9.82l-.008-.104A31.4 31.4 0 0 1 0 7.68v-.123c.002-.215.01-.958.064-1.778l.007-.103.003-.052.008-.104.022-.26.01-.104c.048-.519.119-1.023.22-1.402a2.007 2.007 0 0 1 1.415-1.42c.487-.13 1.544-.21 2.654-.26l.17-.007.172-.006.086-.003.171-.007A99.788 99.788 0 0 1 7.858 2h.193zM6.4 5.209v4.818l4.157-2.408L6.4 5.209z"/>
                      </svg>
                      YouTube Tutorials
                    </h3>
                    <div className="d-flex flex-column gap-3">
                      {recommendation.youtube.map((video, idx) => (
                        <a 
                          href={video.video_url} 
                          target="_blank" 
                          rel="noopener noreferrer" 
                          className="card border border-light-subtle shadow-sm text-decoration-none text-dark h-100 hover-card" 
                          key={idx}
                          style={{ transition: "all 0.2s ease-in-out" }}
                        >
                          <div className="row g-0 align-items-center">
                            <div className="col-4">
                              <img 
                                src={video.thumbnail} 
                                className="img-fluid rounded-start h-100 object-fit-cover" 
                                alt={video.title} 
                              />
                            </div>
                            <div className="col-8">
                              <div className="card-body py-2 px-3">
                                <h4 className="h6 fw-bold mb-1 text-truncate-2" style={{ fontSize: "0.95rem" }}>
                                  {video.title}
                                </h4>
                                <p className="text-secondary small mb-0 d-flex align-items-center gap-1">
                                  <svg width="12" height="12" fill="currentColor" viewBox="0 0 16 16">
                                    <path d="M8 8a3 3 0 1 0 0-6 3 3 0 0 0 0 6zm2-3a2 2 0 1 1-4 0 2 2 0 0 1 4 0zm4 8c0 1-1 1-1 1H3s-1 0-1-1 1-4 6-4 6 3 6 4zm-1-.004c-.001-.246-.154-.986-.832-1.664C11.516 10.68 10.289 10 8 10c-2.29 0-3.516.68-4.168 1.332-.678.678-.83 1.418-.832 1.664h10z"/>
                                  </svg>
                                  {video.channel}
                                </p>
                              </div>
                            </div>
                          </div>
                        </a>
                      ))}
                    </div>
                  </div>

                  {/* GitHub Section */}
                  <div className="col-lg-6">
                    <h3 className="h5 fw-bold mb-3 d-flex align-items-center gap-2">
                      <svg width="20" height="20" fill="currentColor" viewBox="0 0 16 16">
                        <path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.012 8.012 0 0 0 16 8c0-4.42-3.58-8-8-8z"/>
                      </svg>
                      GitHub Repositories
                    </h3>
                    <div className="d-flex flex-column gap-3">
                      {recommendation.github.map((repo, idx) => (
                        <a 
                          href={repo.html_url} 
                          target="_blank" 
                          rel="noopener noreferrer" 
                          className="card border border-light-subtle shadow-sm text-decoration-none text-dark p-3 h-100 hover-card d-flex flex-column justify-content-between" 
                          key={idx}
                          style={{ transition: "all 0.2s ease-in-out" }}
                        >
                          <div>
                            <div className="d-flex justify-content-between align-items-start gap-2 mb-2">
                              <h4 className="h6 fw-bold mb-0 text-primary">{repo.name}</h4>
                              <span className="badge text-bg-light border small d-flex align-items-center gap-1">
                                ★ {repo.stargazers_count ? repo.stargazers_count.toLocaleString() : "0"}
                              </span>
                            </div>
                            <p className="text-secondary small mb-0 text-truncate-2">
                              {repo.description}
                            </p>
                          </div>
                        </a>
                      ))}
                    </div>
                  </div>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </section>
  );
}
