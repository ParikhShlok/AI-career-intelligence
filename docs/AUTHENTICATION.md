# Module 2: Backend JWT Authentication

## Files Added

- `backend/apps/accounts/models.py`: defines the custom `User` model.
- `backend/apps/accounts/serializers.py`: validates registration, login, profile data, and token response payloads.
- `backend/apps/accounts/views.py`: exposes register, login, and profile API views.
- `backend/apps/accounts/urls.py`: routes authentication endpoints.
- `backend/apps/accounts/admin.py`: registers the custom user in Django admin.
- `backend/apps/accounts/tests/test_auth_api.py`: verifies registration, login, and profile access.

## Endpoints

```text
POST /api/v1/auth/register/
POST /api/v1/auth/login/
POST /api/v1/auth/refresh/
GET  /api/v1/auth/profile/
PUT  /api/v1/auth/profile/
PATCH /api/v1/auth/profile/
```

## Important Functions and Classes

`User`

Custom Django user model with unique email plus optional `headline` and `target_role` fields. It is configured through `AUTH_USER_MODEL = "accounts.User"`.

`RegisterSerializer.validate()`

Confirms both password fields match and runs Django password validation.

`RegisterSerializer.create()`

Creates the user and stores the password with Django's password hashing system.

`LoginSerializer.validate()`

Authenticates the username and password. It rejects invalid credentials and inactive accounts.

`build_token_response()`

Builds the shared response body used by register and login:

```json
{
  "refresh": "...",
  "access": "...",
  "user": {}
}
```

`RegisterView.create()`

Validates registration input, saves the user, and returns JWT tokens.

`LoginView.post()`

Validates credentials and returns JWT tokens.

`ProfileView.get_object()`

Returns `request.user`, so each user can only read and update their own profile.

