import { apiClient } from "./client";

export function analyzeMatches(payload = {}) {
  return apiClient.post("/matches/analyze/", payload);
}

export function fetchLatestMatches() {
  return apiClient.get("/matches/latest/");
}

