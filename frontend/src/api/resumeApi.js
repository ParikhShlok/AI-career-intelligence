import { apiClient } from "./client";

export function uploadResume({ title, file }) {
  const formData = new FormData();
  formData.append("title", title);
  formData.append("file", file);

  return apiClient.post("/resumes/", formData);
}

export function fetchResumes() {
  return apiClient.get("/resumes/");
}

export function fetchLatestResume() {
  return apiClient.get("/resumes/latest/");
}

