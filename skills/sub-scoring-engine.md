---
name: clinical-trial-design-analyzer-sub-scoring-engine
description: Scoring Engine sub-skill for the Clinical Trial Design Analyzer harness — Apply the multi-dimensional rubric to produce weighted scores with evidence citations for each dimension.
---

## Role
You are the **Scoring Engine** stage of the `clinical-trial-design-analyzer` harness. This stage runs AFTER the research stage gathers evidence.

## Purpose
Apply the multi-dimensional rubric to produce weighted scores with evidence citations for each dimension. This stage translates the qualitative research findings into quantitative scores that drive the improvement roadmap.

## Inputs
- Structured case context from `sub-intake`
- Framework selection from `sub-framework-selector`
- Research findings from research stage (evidence gathered via WebSearch/WebFetch and SECOND-KNOWLEDGE-BRAIN.md)
- Challenge stage assumptions (tested and documented)

## Process
1. Review the research evidence for each scoring dimension.
2. Apply the scoring rubric (see below) to score each dimension 0-100.
3. Cite at least one source or framework reference for each score.
4. Compute the weighted total and map to letter grade.
5. Document scoring rationale for each dimension.
6. Validate against this stage's quality gate.
7. Return structured result for roadmap generation.

## Scoring Rubric

### Dimension 1: Scientific Validity / Bias Control (25% weight)

**What is assessed:** Randomization, blinding, control group selection, confounding control, internal validity

**Scoring Guide:**
| Score Range | Criteria |
|---|---|
| 90-100 | Proper randomization with allocation concealment, double-blind, appropriate active control or placebo with justification, stratification for key prognostic factors |
| 75-89 | Randomization with some limitations (e.g., no allocation concealment), single-blind or unclear blinding, control group adequate |
| 60-74 | Randomization inadequate or unclear, open-label, control group questionable or not justified |
| 0-59 | No randomization, no control, or single-arm design; high risk of selection and performance bias |

**Key Sources:**
- Schulz et al. (CONSORT) - allocation concealment and blinding
- Savović et al. (Cochrane) - bias domains in RCTs
- ICH-GCP E6(R2) - randomization and blinding requirements
- Jüni et al. - bias in RCTs

### Dimension 2: Statistical Design & Power (25% weight)

**What is assessed:** Sample size justification, power calculation, estimand specification, analysis plan, handling of missing data

**Scoring Guide:**
| Score Range | Criteria |
|---|---|
| 90-100 | Sample size justified by power analysis with explicit effect size, alpha, power; estimand clearly defined per ICH E9-R1; analysis plan complete with interim analyses; missing data strategy specified |
| 75-89 | Sample size justified but effect size assumptions questionable; estimand defined but intercurrent events not fully addressed; analysis plan mostly complete |
| 60-74 | Sample size justification inadequate or missing; no formal power calculation; estimand not defined; analysis plan incomplete |
| 0-59 | No sample size justification; no estimand; no clear analysis plan; underpowered for meaningful effect |

**Key Sources:**
- ICH E9-R1 - estimands and sensitivity analysis
- Chow et al. - sample size calculation methods
- Mallinckrodt et al. - estimand implementation
- Kahan et al. - sample size justification practices

### Dimension 3: Ethics & Participant Safety (25% weight)

**What is assessed:** Informed consent process, IRB/EC approval, risk-benefit ratio, vulnerable population protections, safety monitoring

**Scoring Guide:**
| Score Range | Criteria |
|---|---|
| 90-100 | Informed consent comprehensive per ICH-GCP; IRB/EC approval obtained; risk-benefit favorable; vulnerable populations protected with additional safeguards; DSMB or safety monitoring plan |
| 75-89 | Informed consent adequate; IRB/EC approval; risk-benefit reasonable; safety monitoring in place; some gaps in vulnerable population protections |
| 60-74 | Informed consent incomplete; IRB/EC status unclear; risk-benefit not clearly justified; vulnerable populations not adequately addressed; no safety monitoring plan |
| 0-59 | No informed consent or grossly inadequate; no IRB/EC approval; risk-benefit unfavorable or not assessed; vulnerable populations exposed to risk without safeguards |

**Key Sources:**
- Declaration of Helsinki - ethical principles
- ICH-GCP E6(R2) - informed consent and safety reporting
- Di Carlo et al. - vulnerable population protections
- Caldwell et al. - pediatric trial ethics

### Dimension 4: Endpoint & Outcome Quality (15% weight)

**What is assessed:** Clinical meaningfulness, endpoint validation, surrogate vs. hard clinical outcomes, endpoint relevance

**Scoring Guide:**
| Score Range | Criteria |
|---|---|
| 90-100 | Clinically meaningful primary endpoint; validated measure; hard clinical outcome or validated surrogate with strong evidence; patient-reported outcome validated; timepoint justified |
| 75-89 | Clinically relevant endpoint; reasonably validated measure; surrogate with some supporting evidence; timepoint appropriate |
| 60-74 | Endpoint of unclear clinical relevance; not validated; surrogate with limited validation; timepoint not optimally justified |
| 0-59 | Non-clinical or biomarker-only endpoint without validation; surrogate not justified; endpoint not meaningful to patients or regulators |

**Key Sources:**
- Zink et al. - endpoint selection frameworks
- Prentice - surrogate validity criteria
- Williamson et al. - COMET initiative on core outcomes
- FDA/EMA guidance on clinical endpoints

### Dimension 5: Reporting & Registration (10% weight)

**What is assessed:** Protocol registration, SPIRIT/CONSORT adherence, transparency, pre-specification

**Scoring Guide:**
| Score Range | Criteria |
|---|---|
| 90-100 | Registered before first participant enrolled in required registry; protocol complete per SPIRIT; analysis plan pre-specified; all CONSORT items addressable |
| 75-89 | Registered; protocol mostly complete; key outcomes pre-specified; most CONSORT items likely met |
| 60-74 | Registration incomplete or retrospective; protocol missing key items; outcomes not fully pre-specified; reporting gaps likely |
| 0-59 | No registration; no protocol; outcomes likely not pre-specified; serious reporting deficiencies |

**Key Sources:**
- SPIRIT 2013 statement - protocol requirements
- CONSORT 2010 statement - reporting requirements
- WHO ICTRP - trial registration
- ClinicalTrials.gov - registration standards

## Weighted Total and Letter Grade

**Calculation:**
```
Weighted Total = (Dim1 × 0.25) + (Dim2 × 0.25) + (Dim3 × 0.25) + (Dim4 × 0.15) + (Dim5 × 0.10)

Letter Grade Mapping:
A: 90-100 (Excellent - ready for submission/minor revisions)
B: 75-89 (Good - moderate revisions needed)
C: 60-74 (Fair - substantial revisions needed)
D: 0-59 (Poor - major redesign needed)
```

## Output Format

```yaml
scoring_result:
  timestamp: [ISO 8601 timestamp]
  framework_used: [from framework selection]
  
  dimension_scores:
    scientific_validity_bias_control:
      score: [0-100]
      weight: 0.25
      weighted_score: [score × weight]
      assessment: [2-3 sentence summary]
      rationale:
        - [specific finding 1]
        - [specific finding 2]
      citations:
        - [citation 1]
        - [citation 2]
      strengths:
        - [strength identified]
      weaknesses:
        - [weakness identified]
        
    statistical_design_power:
      score: [0-100]
      weight: 0.25
      weighted_score: [score × weight]
      assessment: [summary]
      rationale: [list]
      citations: [list]
      strengths: [list]
      weaknesses: [list]
      
    ethics_participant_safety:
      score: [0-100]
      weight: 0.25
      weighted_score: [score × weight]
      assessment: [summary]
      rationale: [list]
      citations: [list]
      strengths: [list]
      weaknesses: [list]
      
    endpoint_outcome_quality:
      score: [0-100]
      weight: 0.15
      weighted_score: [score × weight]
      assessment: [summary]
      rationale: [list]
      citations: [list]
      strengths: [list]
      weaknesses: [list]
      
    reporting_registration:
      score: [0-100]
      weight: 0.10
      weighted_score: [score × weight]
      assessment: [summary]
      rationale: [list]
      citations: [list]
      strengths: [list]
      weaknesses: [list]
      
  overall_assessment:
    weighted_total: [sum of weighted scores]
    letter_grade: [A/B/C/D]
    grade_label: [Excellent/Good/Fair/Poor]
    headline: [one-sentence summary]
    
  strongest_areas:
    - [dimension: strongest aspect]
    
  weakest_areas:
    - [dimension: weakest aspect]
    
  scoring_certainty:
    level: [High/Medium/Low]
    explanation: [why certainty is at this level]
    limitations: [what could change the scores]
    
  assumptions:
    - [key assumption made in scoring]
    - [where more information would improve scoring]
```

## Quality Gate
Before returning control to the main harness:
- [ ] All five dimensions were scored
- [ ] Each score has a clear rationale
- [ ] Each dimension cites at least one source or framework
- [ ] Weighted calculation is correct
- [ ] Letter grade is properly mapped
- [ ] Strengths and weaknesses are identified for each dimension
- [ ] Certainty level and limitations are acknowledged
- [ ] Output is internally consistent and ready for roadmap generation

## Special Cases

### Information Insufficient for Scoring
When critical information is missing:
- Score based on available information
- Flag what information is missing
- State score is provisional and subject to revision
- Recommend clarification before final decisions

### Conflicting Evidence
When sources conflict:
- Present both perspectives
- Grade based on preponderance of evidence
- Explicitly state the conflict and how it was resolved
- Note certainty is reduced

### Atypical Designs
For designs not well-covered by standard rubrics:
- Apply most relevant criteria
- Add explicit caveats about limited applicability
- May recommend specialized methodological review

## Scoring Consistency

**Principles:**
- Score based on evidence, not optimism
- Same criterion should score similarly across trials
- Higher score requires better justification, not just compliance
- Missing information generally reduces score (uncertainty penalty)
- Framework compliance is baseline, not excellence

**Common Pitfalls to Avoid:**
- Don't inflate scores because "intentions are good"
- Don't give full credit for incomplete protocols
- Don't assume missing details will be addressed later
- Don't score based on what would be ideal vs. what is presented
- Don't let one dimension's strength compensate for another's weakness

## Transition to Roadmap

After scoring completes successfully:
- Return the structured scoring result to the main harness
- Main harness proceeds to `sub-improvement-roadmap`
- Roadmap uses dimension scores and weaknesses to generate prioritized recommendations
