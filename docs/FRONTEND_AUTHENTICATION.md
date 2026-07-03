# Module 3: Frontend Authentication

## Files Added

- `frontend/src/auth/tokenStorage.js`: stores, reads, and clears JWT auth session values.
- `frontend/src/auth/AuthContext.jsx`: central auth provider with `register`, `login`, and `logout` actions.
- `frontend/src/auth/ProtectedRoute.jsx`: redirects anonymous users to `/login`.
- `frontend/src/api/authApi.js`: wraps authentication API calls.
- `frontend/src/components/auth/AuthCard.jsx`: shared layout for auth forms.
- `frontend/src/components/navigation/AppNavbar.jsx`: navigation that reacts to auth state.
- `frontend/src/pages/LoginPage.jsx`: login form.
- `frontend/src/pages/RegisterPage.jsx`: registration form.
- `frontend/src/pages/DashboardPage.jsx`: first protected dashboard placeholder.

## Files Updated

- `frontend/src/api/client.js`: adds the JWT access token to API requests.
- `frontend/src/App.jsx`: wraps the app in `AuthProvider`.
- `frontend/src/routes/router.jsx`: registers public and protected routes.
- `frontend/src/layouts/AppLayout.jsx`: renders the shared navbar.
- `frontend/src/pages/HomePage.jsx`: adds navigation calls to action.

## Important Functions and Components

`saveAuthSession()`

Stores the access token, refresh token, and serialized user after login or registration.

`getAccessToken()`

Returns the current JWT access token. The Axios client uses this to add the `Authorization` header.

`clearAuthSession()`

Removes all stored auth data during logout.

`AuthProvider`

Owns frontend authentication state and exposes it through React context.

`register()`

Calls the backend registration endpoint, saves the returned tokens, and marks the user as authenticated.

`login()`

Calls the backend login endpoint, saves the returned tokens, and redirects the user into the app.

`logout()`

Clears local tokens and resets auth state.

`ProtectedRoute`

Checks `isAuthenticated`. Anonymous users are redirected to `/login`, while authenticated users can reach protected routes such as `/dashboard`.

`LoginPage.handleSubmit()`

Submits username and password, then redirects to the page the user originally requested or to `/dashboard`.

`RegisterPage.handleSubmit()`

Submits account data, stores the returned JWT session, and redirects to `/dashboard`.

