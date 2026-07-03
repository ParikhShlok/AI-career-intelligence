import { apiClient } from "./client";

export function registerUser(payload) {
  return apiClient.post("/auth/register/", payload);
}

export function loginUser(payload) {
  return apiClient.post("/auth/login/", payload);
}

export function fetchProfile() {
  return apiClient.get("/auth/profile/");
}

export function updateProfile(payload) {
  return apiClient.patch("/auth/profile/", payload);
}

