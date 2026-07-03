import { useEffect, useState } from "react";
import { fetchLatestResume, uploadResume } from "../api/resumeApi";

function SectionList({ title, items }) {
  return (
    <div className="mb-3">
      <p className="fw-semibold mb-2">{title}</p>
      {items?.length ? (
        <ul className="mb-0">
          {items.map((item) => (
            <li key={item}>{item}</li>
          ))}
        </ul>
      ) : (
        <p className="text-secondary mb-0">No items detected yet.</p>
      )}
    </div>
  );
}

export default function ResumeUploadPage() {
  const [title, setTitle] = useState("");
  const [file, setFile] = useState(null);
  const [resume, setResume] = useState(null);
  const [error, setError] = useState("");
  const [isLoading, setIsLoading] = useState(true);
  const [isSubmitting, setIsSubmitting] = useState(false);

  useEffect(() => {
    async function loadLatestResume() {
      try {
        const response = await fetchLatestResume();
        setResume(response.data);
      } catch {
        setError("Unable to load latest resume.");
      } finally {
        setIsLoading(false);
      }
    }

    loadLatestResume();
  }, []);

  function handleFileChange(event) {
    setFile(event.target.files?.[0] || null);
  }

  function formatApiError(apiError) {
    const data = apiError.response?.data;
    if (!data) {
      return "Unable to upload resume.";
    }
    return Object.entries(data)
      .map(([field, messages]) => `${field}: ${Array.isArray(messages) ? messages.join(" ") : messages}`)
      .join(" ");
  }

  async function handleSubmit(event) {
    event.preventDefault();
    setError("");
    setIsSubmitting(true);

    try {
      const response = await uploadResume({ title, file });
      setResume(response.data);
      setTitle("");
      setFile(null);
      event.target.reset();
    } catch (apiError) {
      setError(formatApiError(apiError));
    } finally {
      setIsSubmitting(false);
    }
  }

  return (
    <section className="container py-4">
      <div className="row g-4">
        <div className="col-lg-5">
          <div className="card border-0 shadow-sm">
            <div className="card-body p-4">
              <p className="text-uppercase text-primary fw-semibold mb-1">Resume</p>
              <h1 className="h3 fw-bold mb-3">Upload PDF Resume</h1>
              {error && <div className="alert alert-danger">{error}</div>}
              <form onSubmit={handleSubmit}>
                <div className="mb-3">
                  <label className="form-label" htmlFor="title">
                    Resume title
                  </label>
                  <input
                    className="form-control"
                    id="title"
                    type="text"
                    value={title}
                    onChange={(event) => setTitle(event.target.value)}
                    placeholder="Data Analyst Resume"
                    required
                  />
                </div>
                <div className="mb-3">
                  <label className="form-label" htmlFor="resume-file">
                    PDF file
                  </label>
                  <input
                    className="form-control"
                    id="resume-file"
                    type="file"
                    accept="application/pdf,.pdf"
                    onChange={handleFileChange}
                    required
                  />
                </div>
                <button className="btn btn-primary w-100" type="submit" disabled={isSubmitting || !file}>
                  {isSubmitting ? "Parsing resume..." : "Upload and parse"}
                </button>
              </form>
            </div>
          </div>
        </div>

        <div className="col-lg-7">
          <div className="card border-0 shadow-sm">
            <div className="card-body p-4">
              <div className="d-flex justify-content-between gap-3 align-items-start mb-3">
                <div>
                  <p className="text-uppercase text-primary fw-semibold mb-1">Parsed Result</p>
                  <h2 className="h4 fw-bold mb-0">{resume?.title || "No resume uploaded"}</h2>
                </div>
                {resume?.processing_status && (
                  <span className="badge text-bg-light border">{resume.processing_status}</span>
                )}
              </div>

              {isLoading ? (
                <p className="text-secondary mb-0">Loading resume...</p>
              ) : resume ? (
                <>
                  {resume.processing_error && (
                    <div className="alert alert-warning">{resume.processing_error}</div>
                  )}
                  <SectionList title="Detected skills" items={resume.skills} />
                  <SectionList title="Education" items={resume.education} />
                  <SectionList title="Projects" items={resume.projects} />
                  <SectionList title="Experience" items={resume.experience} />
                  <div>
                    <p className="fw-semibold mb-2">Extracted text preview</p>
                    <p className="text-secondary small mb-0">
                      {resume.extracted_text?.slice(0, 700) || "No text extracted."}
                    </p>
                  </div>
                </>
              ) : (
                <p className="text-secondary mb-0">
                  Upload a PDF resume to extract skills, education, projects, and experience.
                </p>
              )}
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}

