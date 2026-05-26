## Why

Users with large watchlists often experience decision paralysis when choosing what to watch next. A dedicated random picker for unwatched movies removes this friction by making the decision automatically, helping users get to watching faster.

## What Changes

- Add a new "Get Recommendation" feature that randomly selects from the user's unwatched movies
- Create a recommendation UI card in the sidebar displaying the suggested movie
- Add a backend API endpoint (`/api/recommend`) that handles the random selection logic
- Display movie details (title, year, rating) and watch status in the recommendation view

## Capabilities

### New Capabilities
- `unwatched-movie-recommendation`: Feature to randomly recommend unwatched movies from the user's list

### Modified Capabilities
<!-- None - this is a new feature with no breaking changes to existing specs -->

## Impact

- **Frontend**: New recommendation card component in the sidebar with styling and JavaScript handler
- **Backend**: New Flask API endpoint for retrieving random recommendations
- **Data**: No data model changes required (uses existing movie structure)
- **Dependencies**: No new dependencies needed (uses Python's built-in `random` module)
