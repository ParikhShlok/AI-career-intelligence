import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { fetchLatestResume } from "../api/resumeApi";
import { fetchLatestMatches } from "../api/matchApi";
import { fetchJobTrends } from "../api/jobApi";
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  ArcElement,
  Title,
  Tooltip,
  Legend,
} from "chart.js";
import { Bar, Doughnut } from "react-chartjs-2";

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  ArcElement,
  Title,
  Tooltip,
  Legend
);

export default function DashboardPage() {
  const [user, setUser] = useState(null);
  const [resume, setResume] = useState(null);
  const [matchData, setMatchData] = useState({ resume: null, matches: [] });
  const [trends, setTrends] = useState({ skills: [], roles: [], total_jobs: 0 });
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    async function loadDashboardData() {
      try {
        const [resumeRes, matchRes, trendsRes] = await Promise.all([
          fetchLatestResume(),
          fetchLatestMatches(),
          fetchJobTrends(),
        ]);
        setResume(resumeRes.data);
        setMatchData(matchRes.data);
        setTrends(trendsRes.data);
      } catch (err) {
        console.error("Error loading dashboard data", err);
      } finally {
        setIsLoading(false);
      }
    }
    loadDashboardData();
  }, []);

  // Compute a realistic Resume Profile Score (cap at 100)
  let resumeScore = 0;
  if (resume) {
    resumeScore = 35; // base score for having a resume
    resumeScore += (resume.skills?.length || 0) * 3;
    resumeScore += (resume.projects?.length || 0) * 5;
    resumeScore += (resume.experience?.length || 0) * 6;
    resumeScore += (resume.education?.length || 0) * 4;
    resumeScore = Math.min(100, resumeScore);
  }

  // Get the latest match percentage
  const latestMatch = matchData.matches?.[0];
  const matchPercent = latestMatch ? parseFloat(latestMatch.match_percentage) : 0;

  // Chart 1: Match Score Doughnut
  const doughnutData = {
    labels: ["Match %", "Gap %"],
    datasets: [
      {
        data: [matchPercent, latestMatch ? 100 - matchPercent : 100],
        backgroundColor: ["#6366f1", "#e2e8f0"],
        borderWidth: 0,
      },
    ],
  };

  const doughnutOptions = {
    plugins: {
      legend: { display: false },
    },
    cutout: "75%",
    maintainAspectRatio: false,
  };

  // Chart 2: Top Market Demanded Skills Bar Chart
  const topSkills = trends.skills?.slice(0, 5) || [];
  const barData = {
    labels: topSkills.map((s) => s.skill),
    datasets: [
      {
        label: "Job Postings",
        data: topSkills.map((s) => s.count),
        backgroundColor: "#10b981",
        borderRadius: 4,
      },
    ],
  };

  const barOptions = {
    responsive: true,
    plugins: {
      legend: { display: false },
    },
    scales: {
      y: {
        beginAtZero: true,
        ticks: { stepSize: 1 },
      },
    },
    maintainAspectRatio: false,
  };

  return (
    <section className="container py-4">
      <div className="d-flex flex-column flex-md-row justify-content-between gap-3 mb-4">
        <div>
          <p className="text-uppercase text-primary fw-semibold mb-1">Dashboard</p>
          <h1 className="h2 fw-bold mb-1">Career Intelligence Overview</h1>
          <p className="text-secondary mb-0">
            Monitor your resume readiness, matching percentages, and top job market trends.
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

      {isLoading ? (
        <div className="d-flex justify-content-center py-5">
          <div className="spinner-border text-primary" role="status">
            <span className="visually-hidden">Loading dashboard...</span>
          </div>
        </div>
      ) : (
        <>
          {/* Metrics Row */}
          <div className="row g-3 mb-4">
            <div className="col-md-4">
              <div className="card border-0 shadow-sm h-100">
                <div className="card-body d-flex flex-column justify-content-between">
                  <div>
                    <p className="text-secondary mb-1">Resume Score</p>
                    <h2 className="h2 fw-bold mb-0 text-indigo">
                      {resume ? `${resumeScore}/100` : "Pending Upload"}
                    </h2>
                    <p className="text-muted small mt-2">
                      {resume 
                        ? `Parsed with ${resume.skills?.length || 0} skills, ${resume.projects?.length || 0} projects, and ${resume.education?.length || 0} education lines.`
                        : "Upload your resume to extract skills, experience, and education details."}
                    </p>
                  </div>
                  <Link className="btn btn-sm btn-outline-primary mt-2 align-self-start" to="/resumes">
                    {resume ? "Update Resume" : "Upload Resume"}
                  </Link>
                </div>
              </div>
            </div>
            <div className="col-md-4">
              <div className="card border-0 shadow-sm h-100">
                <div className="card-body d-flex flex-column justify-content-between">
                  <div>
                    <p className="text-secondary mb-1">Latest Job Match</p>
                    <h2 className="h2 fw-bold mb-0 text-success">
                      {latestMatch ? `${matchPercent}%` : "Awaiting Match"}
                    </h2>
                    <p className="text-muted small mt-2">
                      {latestMatch
                        ? `Compared against ${latestMatch.job?.role || "job"} at ${latestMatch.job?.company || "company"}.`
                        : "Analyze how well your skills align with live market listings."}
                    </p>
                  </div>
                  <Link className="btn btn-sm btn-outline-primary mt-2 align-self-start" to="/matching">
                    Compare Profile
                  </Link>
                </div>
              </div>
            </div>
            <div className="col-md-4">
              <div className="card border-0 shadow-sm h-100">
                <div className="card-body d-flex flex-column justify-content-between">
                  <div>
                    <p className="text-secondary mb-1">AI Prediction Status</p>
                    <h2 className="h2 fw-bold mb-0 text-primary">Ready</h2>
                    <p className="text-muted small mt-2">
                      Run our custom NumPy predictor to forecast employability confidence, career roles, and salary.
                    </p>
                  </div>
                  <Link className="btn btn-sm btn-outline-primary mt-2 align-self-start" to="/prediction">
                    Run Predictor
                  </Link>
                </div>
              </div>
            </div>
          </div>

          {/* Charts Row */}
          <div className="row g-4">
            {/* Doughnut Chart */}
            <div className="col-lg-5">
              <div className="card border-0 shadow-sm h-100">
                <div className="card-body d-flex flex-column justify-content-between">
                  <div>
                    <h3 className="h5 fw-bold mb-1">Profile Compatibility</h3>
                    <p className="text-secondary small mb-3">Matching fit against best suited roles</p>
                  </div>
                  
                  <div className="position-relative d-flex justify-content-center align-items-center" style={{ height: "180px" }}>
                    <div style={{ width: "180px", height: "180px" }}>
                      <Doughnut data={doughnutData} options={doughnutOptions} />
                    </div>
                    <div className="position-absolute text-center">
                      <p className="h3 fw-bold mb-0">{matchPercent}%</p>
                      <p className="text-secondary small mb-0">Match Fit</p>
                    </div>
                  </div>

                  <div className="mt-3 text-center">
                    {latestMatch ? (
                      <p className="text-secondary small mb-0">
                        Top match: <strong className="text-dark">{latestMatch.job?.role}</strong> ({latestMatch.job?.company})
                      </p>
                    ) : (
                      <p className="text-secondary small mb-0">
                        No matches recorded yet. Go to <Link to="/matching">Matching Page</Link> to run analysis.
                      </p>
                    )}
                  </div>
                </div>
              </div>
            </div>

            {/* Bar Chart */}
            <div className="col-lg-7">
              <div className="card border-0 shadow-sm h-100">
                <div className="card-body">
                  <h3 className="h5 fw-bold mb-1">Skills Demand</h3>
                  <p className="text-secondary small mb-3">Top requested technical skills in postings</p>
                  
                  {topSkills.length > 0 ? (
                    <div style={{ height: "220px" }}>
                      <Bar data={barData} options={barOptions} />
                    </div>
                  ) : (
                    <div className="d-flex align-items-center justify-content-center border rounded border-dashed" style={{ height: "220px" }}>
                      <p className="text-secondary mb-0">No job demand trends found. Populate jobs first.</p>
                    </div>
                  )}
                </div>
              </div>
            </div>
          </div>
        </>
      )}
    </section>
  );
}
