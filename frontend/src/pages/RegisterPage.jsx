import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../auth/AuthContext";
import AuthCard from "../components/auth/AuthCard";

const initialFormData = {
  username: "",
  email: "",
  first_name: "",
  last_name: "",
  password: "",
  password_confirm: "",
};

export default function RegisterPage() {
  const { register } = useAuth();
  const navigate = useNavigate();
  const [formData, setFormData] = useState(initialFormData);
  const [error, setError] = useState("");
  const [isSubmitting, setIsSubmitting] = useState(false);

  function updateField(event) {
    setFormData((current) => ({
      ...current,
      [event.target.name]: event.target.value,
    }));
  }

  function formatApiError(apiError) {
    const data = apiError.response?.data;
    if (!data) {
      return "Unable to create account.";
    }
    if (typeof data === "string") {
      return data;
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
      await register(formData);
      navigate("/dashboard", { replace: true });
    } catch (apiError) {
      setError(formatApiError(apiError));
    } finally {
      setIsSubmitting(false);
    }
  }

  return (
    <AuthCard title="Create account" subtitle="Start building your AI-powered career profile.">
      {error && <div className="alert alert-danger">{error}</div>}
      <form onSubmit={handleSubmit}>
        <div className="row g-3">
          <div className="col-md-6">
            <label className="form-label" htmlFor="first_name">
              First name
            </label>
            <input
              className="form-control"
              id="first_name"
              name="first_name"
              type="text"
              value={formData.first_name}
              onChange={updateField}
            />
          </div>
          <div className="col-md-6">
            <label className="form-label" htmlFor="last_name">
              Last name
            </label>
            <input
              className="form-control"
              id="last_name"
              name="last_name"
              type="text"
              value={formData.last_name}
              onChange={updateField}
            />
          </div>
        </div>
        <div className="mb-3 mt-3">
          <label className="form-label" htmlFor="username">
            Username
          </label>
          <input
            className="form-control"
            id="username"
            name="username"
            type="text"
            value={formData.username}
            onChange={updateField}
            required
          />
        </div>
        <div className="mb-3">
          <label className="form-label" htmlFor="email">
            Email
          </label>
          <input
            className="form-control"
            id="email"
            name="email"
            type="email"
            value={formData.email}
            onChange={updateField}
            required
          />
        </div>
        <div className="mb-3">
          <label className="form-label" htmlFor="password">
            Password
          </label>
          <input
            className="form-control"
            id="password"
            name="password"
            type="password"
            value={formData.password}
            onChange={updateField}
            required
          />
        </div>
        <div className="mb-3">
          <label className="form-label" htmlFor="password_confirm">
            Confirm password
          </label>
          <input
            className="form-control"
            id="password_confirm"
            name="password_confirm"
            type="password"
            value={formData.password_confirm}
            onChange={updateField}
            required
          />
        </div>
        <button className="btn btn-primary w-100" type="submit" disabled={isSubmitting}>
          {isSubmitting ? "Creating account..." : "Create account"}
        </button>
      </form>
      <p className="text-secondary small mt-3 mb-0">
        Already registered? <Link to="/login">Login</Link>
      </p>
    </AuthCard>
  );
}

