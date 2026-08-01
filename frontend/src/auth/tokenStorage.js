const ACCESS_TOKEN_KEY = "career_access_token";
const REFRESH_TOKEN_KEY = "career_refresh_token";
const USER_KEY = "career_user";

function readStorageValue(key) {
  try {
    return localStorage.getItem(key);
  } catch {
    return null;
  }
}

function writeStorageValue(key, value) {
  try {
    localStorage.setItem(key, value);
  } catch {
    // Ignore storage write failures in private browsing or blocked storage.
  }
}

export function saveAuthSession({ access, refresh, user }) {
  if (access) {
    writeStorageValue(ACCESS_TOKEN_KEY, access);
  }
  if (refresh) {
    writeStorageValue(REFRESH_TOKEN_KEY, refresh);
  }
  if (user) {
    writeStorageValue(USER_KEY, JSON.stringify(user));
  }
}

export function getAccessToken() {
  return readStorageValue(ACCESS_TOKEN_KEY);
}

export function getRefreshToken() {
  return readStorageValue(REFRESH_TOKEN_KEY);
}

export function getStoredUser() {
  const rawUser = readStorageValue(USER_KEY);
  return rawUser ? JSON.parse(rawUser) : null;
}

export function clearAuthSession() {
  try {
    localStorage.removeItem(ACCESS_TOKEN_KEY);
    localStorage.removeItem(REFRESH_TOKEN_KEY);
    localStorage.removeItem(USER_KEY);
  } catch {
    // Ignore storage removal failures.
  }
}

