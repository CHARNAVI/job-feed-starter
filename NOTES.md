
# NOTES

1. Fixed case-sensitive city normalization and added city aliases.
2. Fixed min_years() to select the lowest experience value.
3. Fixed duplicate detection using normalized company, title and city.
4. Updated fresher filtering to handle experience ranges correctly.
5. Added search() with city, role and fresher filters.
6. Added a FastAPI GET /jobs endpoint with newest-first sorting.
7. Tested the original tests and added additional search tests.
8. Removed unnecessary URL-based duplicate identification; tracking parameters do not define job identity.
9. Kept the original dataset and employer-provided tests unchanged.
10. Deployment status: https://job-feed-starter-tctr.onrender.com
