import { apiClient } from "./client";

/**
 * Fetch automatically parsed/default prediction inputs from user's latest resume.
 */
export function fetchPredictionInputs() {
  return apiClient.get("/predict/");
}

/**
 * Submit metric inputs to run employability, job role, and salary predictions.
 */
export function runPrediction(data) {
  return apiClient.post("/predict/", data);
}
