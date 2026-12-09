# Data dictionary

The CSV template uses one row per participant. Use the response codes below consistently. Update this dictionary if the approved questionnaire changes.

## Identification and respondent context
| Variable | Meaning | Allowed values / format |
|---|---|---|
| response_id | Anonymous participant code | R001, R002, etc.; unique |
| site_code | Non-identifying hospital/site code | H01, H02; only if approved |
| region | Broad region of study site | Approved broad categories; optional if identifying |
| facility_type | Type of facility | Public / Private / Other / Prefer not to say |
| respondent_role | Broad professional category | Clinician / Nurse / Health information staff / ICT staff / Administrator / Other / Prefer not to say |
| years_experience | Work experience range | Less than 1 / 1–5 / 6–10 / More than 10 / Prefer not to say |
| emr_status | EMR status in respondent's work area | In use / Pilot or partial use / Planned / Not in use / Do not know |
| record_method | Main record method in respondent's work area | Paper / Electronic / Both / Other / Do not know |

## Factor items
For variables ending in `_likert`, use:
1 = Strongly disagree; 2 = Disagree; 3 = Neither agree nor disagree; 4 = Agree; 5 = Strongly agree; 8 = Not applicable; blank = no response.

| Variable | Statement |
|---|---|
| tech_equipment_likert | Adequate computers/devices are available for the work required. |
| tech_power_likert | Reliable electricity is available when needed. |
| tech_connectivity_likert | Network/internet connectivity is reliable enough for EMR use. |
| tech_usability_likert | The EMR system available to me is easy to learn and use. |
| tech_support_likert | Technical support is available when problems occur. |
| org_management_likert | Hospital management supports EMR adoption. |
| org_training_likert | Staff receive sufficient EMR training. |
| org_workflow_likert | EMR processes fit the workflow in my work area. |
| org_policy_likert | Clear procedures guide appropriate EMR use. |
| human_confidence_likert | I feel confident using digital tools required for my work. |
| human_acceptance_likert | I am willing to use an EMR system when adequate support is provided. |
| human_workload_concern_likert | I am concerned that EMR use may increase my workload. |
| financial_resources_likert | Sufficient resources are available for EMR implementation and maintenance. |
| security_trust_likert | I trust that electronic health information can be protected appropriately. |

## Perceived outcome items
Use the same 1–5 Likert coding, 8 = Not applicable, blank = no response. These measure participant perceptions, not objectively measured clinical outcomes.

| Variable | Statement |
|---|---|
| outcome_retrieval_likert | EMR use can make authorized retrieval of patient information easier. |
| outcome_delay_likert | EMR use can reduce delays associated with locating records. |
| outcome_continuity_likert | EMR use can support continuity and coordination of care. |
| outcome_legibility_likert | EMR use can improve record legibility and completeness. |
| outcome_duplication_likert | EMR use can reduce duplicate recording of information. |

## Open-ended responses
| Variable | Meaning |
|---|---|
| main_barrier_text | Participant's view of the most important barrier |
| adoption_support_text | Participant's suggested support or enabler |
| care_efficiency_text | Participant's view of possible care/efficiency implications |

Remove names and identifying details from free-text responses before placing them in this repository.

## Missing and inapplicable values
- Blank cell: no answer recorded.
- 8: participant selected Not applicable.
- 9: use only if the questionnaire explicitly offers Don't know; otherwise leave blank.
- Do not use 0 to mean missing.
