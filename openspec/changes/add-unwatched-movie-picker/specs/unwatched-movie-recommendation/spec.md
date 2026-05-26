## ADDED Requirements

### Requirement: System provides random unwatched movie recommendation
The system SHALL recommend a random movie from the user's list, prioritizing unwatched movies.

#### Scenario: User has unwatched movies
- **WHEN** user clicks the "Get Recommendation" button
- **THEN** system returns a random movie from the unwatched movies list

#### Scenario: All movies have been watched
- **WHEN** user clicks the "Get Recommendation" button and all movies are marked as watched
- **THEN** system returns a random movie from the entire list (any movie)

### Requirement: Recommendation endpoint provides movie data
The system SHALL expose a GET `/api/recommend` endpoint that returns a single movie object.

#### Scenario: Successful recommendation request
- **WHEN** client sends GET request to `/api/recommend`
- **THEN** system returns HTTP 200 with movie object containing title, year, watched status, and rating

#### Scenario: Empty movie list
- **WHEN** client sends GET request to `/api/recommend` with an empty movie list
- **THEN** system returns HTTP 404 with error message

### Requirement: User interface displays recommendation
The system SHALL display the recommended movie with its details and allow user interaction.

#### Scenario: Recommendation displayed
- **WHEN** user receives a recommendation
- **THEN** system displays the movie's title, year, rating, and watch status in the recommendation card

#### Scenario: User can request new recommendation
- **WHEN** user clicks "Get Recommendation" button multiple times
- **THEN** system displays a different random movie each time (when multiple options exist)
