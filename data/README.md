# Dataset Documentation

## Data Source & Collection
- **Source:** Single primary healthcare clinic (anonymized as `Clinic_A`).
- **Instrument:** Structured questionnaire (5-point Likert scale: `1 = Strongly Disagree` to `5 = Strongly Agree`, plus categorical demographic items).
- **Target Population:** Clinical and administrative staff involved in patient record management.

## Anonymization & Ethics
- All personally identifiable information (names, staff IDs, exact ages, and clinic name) was removed prior to repository upload.
- Respondents are identified solely by randomized sequential codes (`R001`–`R015`).

## Data Cleaning Steps
1. Removed incomplete submissions missing more than 20% of responses.
2. Standardized role categories (`Nurse`, `Physician`, `Record Clerk`, `Admin`).
3. Verified Likert scale bounds (`1` through `5`) and checked for duplicate entries.
