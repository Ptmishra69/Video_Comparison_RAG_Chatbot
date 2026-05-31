# Engineering Standards

## Naming Conventions
- **Python**: `snake_case` for variables/functions, `PascalCase` for classes.
- **TypeScript**: `camelCase` for variables/functions, `PascalCase` for React components and interfaces.
- **Directories**: `kebab-case` for folder names.
- **API Endpoints**: Plural nouns, `kebab-case` (e.g., `/api/v1/chat-sessions`).

## Commit Conventions
Follow Conventional Commits:
- `feat:` New features
- `fix:` Bug fixes
- `docs:` Documentation changes
- `refactor:` Code changes that neither fix a bug nor add a feature
- `test:` Adding missing tests

## Branch Strategy
- `main`: Production-ready code.
- `develop`: Integration branch for active development.
- `feature/<name>`: New features branching from `develop`.
- `bugfix/<name>`: Bug fixes branching from `develop`.

## Code Organization Principles
- **Separation of Concerns**: UI components should not contain business logic. Backend routes should delegate to service layer functions.
- **DRY (Don't Repeat Yourself)**: Extract reusable logic into utility functions or shared components.
- **Dependency Injection**: Use FastAPI's `Depends` for injecting database sessions and configuration to make testing easier.

## Testing Strategy
- **Unit Tests**: Minimum 80% coverage for business logic (`pytest` for Python, `Jest` for TS).
- **Integration Tests**: Test API endpoints with a test database.
- **E2E Tests**: Critical user flows tested with Playwright or Cypress.

## Logging Strategy
- Use structured JSON logging in production.
- Include contextual information (`session_id`, `video_id`) in logs.
- Log Levels:
  - `DEBUG`: Verbose debugging info.
  - `INFO`: Normal application events (e.g., successful ingestion).
  - `ERROR`: Exceptions that need immediate attention.

## Error Handling Strategy
- Never expose internal stack traces to the client.
- Use standard HTTP status codes.
- Return structured error responses:
  ```json
  {
    "error": {
      "code": "VALIDATION_ERROR",
      "message": "Invalid YouTube URL format."
    }
  }
  ```
