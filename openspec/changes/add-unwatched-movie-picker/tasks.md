## 1. Backend API Implementation

- [x] 1.1 Add `import random` to app.py
- [x] 1.2 Create `GET /api/recommend` endpoint that returns random unwatched movie
- [x] 1.3 Handle edge case: return random movie from full list if all movies are watched
- [x] 1.4 Handle edge case: return 404 error if movie list is empty
- [x] 1.5 Test endpoint with curl or Postman (empty list, unwatched movies, all watched)

## 2. Frontend UI Implementation

- [x] 2.1 Add recommendation card HTML structure to sidebar in index.html
- [x] 2.2 Add CSS styling for recommendation card (gradient background, button, content display)
- [x] 2.3 Add JavaScript function `getRecommendation()` that fetches from `/api/recommend`
- [x] 2.4 Implement recommendation content display (title, year, rating, watch status)
- [x] 2.5 Add error handling for empty movie list with user-friendly toast message

## 3. Testing & Verification

- [x] 3.1 Add a few unwatched movies to the list
- [x] 3.2 Click "Get Recommendation" button and verify it returns an unwatched movie
- [x] 3.3 Mark all movies as watched and verify fallback behavior (returns any movie)
- [x] 3.4 Delete all movies and verify 404 error handling with toast message
- [x] 3.5 Verify recommendation card displays correctly on desktop and mobile views

## 4. Documentation & Cleanup

- [ ] 4.1 Verify movies.json data persists between sessions
- [ ] 4.2 Check browser console for any JavaScript errors
- [ ] 4.3 Final smoke test: add movie → get recommendation → mark watched → get recommendation again
