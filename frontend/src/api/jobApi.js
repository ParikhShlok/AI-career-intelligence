import { apiClient } from "./client";

export function fetchJobs(params = {}) {
  return apiClient.get("/jobs/", { params });
}

export function fetchJobTrends() {
  return apiClient.get("/jobs/trends/");
}

