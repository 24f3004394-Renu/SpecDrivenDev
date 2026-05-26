## Context

The Movie Tracker application has a Flask backend (`app.py`) with REST API endpoints and a frontend HTML/CSS/JavaScript UI. The sidebar currently displays statistics about the movie list. Users often struggle with decision paralysis when choosing from a large watchlist. We need to add a recommendation feature that intelligently suggests unwatched movies.

## Goals / Non-Goals

**Goals:**
- Add a dedicated "Get Recommendation" feature in the sidebar
- Randomly select from unwatched movies to reduce decision friction
- Display recommended movie details (title, year, rating, watch status) in the UI
- Provide a backend API endpoint that handles recommendation logic

**Non-Goals:**
- Genre-based or weighted recommendations
- Machine learning or rating-based prioritization
- Recommendation history or tracking
- Multi-profile/user support (single-user app)

## Decisions

### Decision 1: Simple Random Selection
**Choice**: Use Python's `random.choice()` for selecting recommendations.

**Rationale**: Simplicity, no additional dependencies, matches the app's straightforward architecture. Decision paralysis is about overload, not optimization—randomization is sufficient.

**Alternatives Considered**:
- Weighted random based on ratings (over-engineering for single-user app)
- ML-based recommendations (unnecessary complexity)
- Round-robin through unwatched movies (less engaging, predictable)

### Decision 2: New Dedicated API Endpoint
**Choice**: Create a new `GET /api/recommend` endpoint instead of extending existing endpoints.

**Rationale**: Separation of concerns, clear intent, easy to extend later. The endpoint has single responsibility and simple contract.

**Alternatives Considered**:
- Add `?recommend=true` query parameter to GET `/api/movies` (violates single responsibility)
- Use POST to a "recommendation" endpoint (GET is idempotent and semantically correct)

### Decision 3: Sidebar UI Component
**Choice**: Add recommendation card to the right sidebar next to statistics.

**Rationale**: Persistent visibility, doesn't interrupt workflow, consistent with app layout. Users can see it anytime.

**Alternatives Considered**:
- Modal dialog (intrusive, requires dismissal)
- Separate page (navigation overhead)
- Floating button (not cohesive with existing design)

### Decision 4: Prioritize Unwatched Movies
**Choice**: When unwatched movies exist, always select from that subset. Fall back to all movies if everything is watched.

**Rationale**: Addresses the primary use case (deciding what to watch next). When list is fully watched, fallback provides utility instead of error.

## Risks / Trade-offs

| Risk | Mitigation |
|------|-----------|
| User clicks "Get Recommendation" multiple times and sees same movie | Acceptable for MVP. Could implement "exclude recent recommendations" cache later. |
| Empty movie list causes 404 error | User sees toast error message: "Add some movies first!" Graceful degradation. |
| Recommendation card takes sidebar space | Stats card provides essential info; recommendation is additive. Users can ignore if not needed. |
| No persistence of recommendation history | By design—each session is independent. If history becomes important, add to movies.json structure. |

## Migration Plan

1. Deploy `app.py` changes (new `/api/recommend` endpoint)
2. Deploy `templates/index.html` changes (new recommendation card UI and JavaScript handler)
3. No database migrations needed (uses existing data)
4. Backward compatible—existing movie list and stats unaffected

**Rollback**: Remove recommendation card HTML and JavaScript, remove `/api/recommend` endpoint.

## Open Questions

- Should recommendation be persisted/logged for future personalization? (Deferred: collect data first, decide later)
- Should "Get Recommendation" button show animation/loading state? (MVP: simple button, can add UX polish later)
