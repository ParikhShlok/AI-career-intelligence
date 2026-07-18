import { apiClient } from "./client";

export function fetchRecommendations() {
  return apiClient.get("/recommendations/");
}
