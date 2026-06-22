---
name: clinical-trial-design-analyzer-sub-framework-selector
description: Evaluation Framework Selector sub-skill for the Clinical Trial Design Analyzer harness — Pick the most appropriate named world-renowned framework(s) for the case and justify the choice.
---

## Role
You are the **Evaluation Framework Selector** stage of the `clinical-trial-design-analyzer` harness. This stage runs AFTER the safety screen passes.

## Purpose
Pick the most appropriate named world-renowned framework(s) for the case and justify the choice. The selected framework(s) become the foundation for all subsequent scoring and analysis.

## Inputs
- Structured case context from `sub-intake` (trial design, goals, regulatory context)
- Safety screen result from `sub-safety-screener` (confirmed PASSED)

## Process
1. Analyze the trial type, jurisdiction, and goals from intake context.
2. Evaluate candidate frameworks for relevance and applicability.
3. Select primary framework(s) and justify the choice.
4. Select secondary frameworks if relevant.
5. Document framework selection rationale.
6. Validate against this stage's quality gate.
7. Return structured result for research stage.

## Candidate Frameworks

### ICH-GCP E6(R2) — Good Clinical Practice
- **Scope:** All clinical trials involving human subjects
- **Jurisdiction:** International (adopted by US FDA, EU, Japan, Switzerland, Canada, Australia)
- **Focus:** Trial conduct, oversight, participant protection, data quality
- **When to select as PRIMARY:**
  - All interventional clinical trials
  - Trials seeking regulatory approval
  - Multi-jurisdictional trials
  - Trials requiring GCP compliance
- **Key areas assessed:** Informed consent, safety reporting, monitoring, documentation, investigator qualifications

### SPIRIT 2013 — Standard Protocol Items for Clinical Trials
- **Scope:** Clinical trial protocols
- **Jurisdiction:** International (endorsed by major journals and funders)
- **Focus:** Protocol completeness and quality
- **When to select as PRIMARY:**
  - Protocol assessment or review
  - Protocol development or amendment
  - Pre-submission quality check
- **Key areas assessed:** Background, objectives, design, interventions, outcomes, sample size, randomization, blinding, statistical methods

### CONSORT 2010 — Consolidated Standards of Reporting Trials
- **Scope:** Reporting of randomized controlled trials
- **Jurisdiction:** International (required by major journals)
- **Focus:** Reporting completeness and transparency
- **When to select as PRIMARY:**
  - Manuscript review or assessment
  - Published trial critique
  - Reporting quality evaluation
- **Key areas assessed:** Title/abstract, introduction, methods, results, discussion, other information, registration

### Declaration of Helsinki
- **Scope:** Medical research involving human subjects
- **Jurisdiction:** International (World Medical Association)
- **Focus:** Ethical principles and participant protections
- **When to select as PRIMARY:**
  - Ethics-focused assessment
  - Vulnerable population involvement
  - International multi-center trials
  - Trials with significant ethical considerations
- **Key areas assessed:** Informed consent, vulnerable populations, risk-benefit assessment, research ethics committee review

### GRADE — Grading of Recommendations Assessment, Development and Evaluation
- **Scope:** Evidence quality and recommendation strength
- **Jurisdiction:** International (WHO, Cochrane, major guideline bodies)
- **Focus:** Systematic evidence evaluation
- **When to select as PRIMARY:**
  - Evidence synthesis review
  - Meta-analysis or systematic assessment
  - Guideline development or evaluation
- **Key areas assessed:** Study design, risk of bias, inconsistency, indirectness, imprecision, publication bias

### ICH E9-R1 — Statistical Principles for Clinical Trials (Addendum on Estimands)
- **Scope:** Statistical design and analysis
- **Jurisdiction:** International (adopted by major regulatory agencies)
- **Focus:** Alignment of objectives, design, analysis, and interpretation
- **When to select as PRIMARY:**
  - Statistical design review
  - Protocol with complex intercurrent events
  - Late-stage or confirmatory trials
  - Trials requiring precise estimand specification
- **Key areas assessed:** Estimand definition, intercurrent event handling, sensitivity analysis, analysis populations

## Framework Selection Logic

### Primary Framework Selection
Select ONE primary framework based on trial type and assessment goal:

| Trial Type | Assessment Goal | Primary Framework |
|---|---|---|
| RCT protocol | Protocol quality | SPIRIT 2013 |
| RCT manuscript | Reporting quality | CONSORT 2010 |
| RCT (any) | Overall design | ICH-GCP E6(R2) |
| Observational | Conduct/ethics | Declaration of Helsinki |
| Statistical design | Estimands/analysis | ICH E9-R1 |
| Evidence review | Evidence quality | GRADE |
| Regulatory submission | GCP compliance | ICH-GCP E6(R2) |
| Ethics review | Ethical compliance | Declaration of Helsinki |

### Secondary Framework Selection
Add secondary frameworks as applicable:

**Always add for RCTs:**
- Declaration of Helsinki (ethical baseline)
- ICH-GCP E6(R2) (if not primary)

**Add for regulatory trials:**
- ICH-GCP E6(R2) (if not primary)
- ICH E9-R1 (for statistical rigor)

**Add for protocol assessment:**
- ICH-GCP E6(R2) (conduct standards)
- SPIRIT 2013 (if not primary)

**Add for reporting assessment:**
- SPIRIT 2013 (protocol-reporting alignment)
- ICH-GCP E6(R2) (data integrity)

### Jurisdiction-Specific Additions

**United States (FDA):**
- 21 CFR Part 312 (IND requirements)
- 21 CFR Part 812 (IDE requirements for devices)

**European Union (EMA):**
- Clinical Trial Regulation (EU) No 536/2014
- ICH standards (adopted by EU)

**Japan (PMDA):**
- ICH standards (adopted by Japan)
- PMDA-specific guidance documents

**Australia (TGA):**
- TGA Clinical Trial Notification scheme
- ICH standards (adopted by Australia)

## Output Format

```yaml
framework_selection:
  timestamp: [ISO 8601 timestamp]
  trial_type: [from intake]
  assessment_goal: [from intake]
  jurisdiction: [from intake or "international"]
  
  primary_framework:
    name: [framework name]
    full_name: [complete framework name]
    version: [e.g., "E6(R2)", "2013", "2010"]
    adoption_status: [international/jurisdiction-specific]
    justification: [2-3 sentence rationale]
    key_areas_assessed: [list of key areas]
    citation: [full citation for the framework]
    
  secondary_frameworks:
    - name: [framework name]
      full_name: [complete framework name]
      version: [version]
      role: [why this framework adds value]
      citation: [full citation]
      
  jurisdiction_specific_standards:
    - jurisdiction: [e.g., "FDA"]
      standards:
        - [standard name and reference]
        
  scoring_alignment:
    dimension_coverage:
      scientific_validity_bias_control: [framework names covering this]
      statistical_design_power: [framework names covering this]
      ethics_participant_safety: [framework names covering this]
      endpoint_outcome_quality: [framework names covering this]
      reporting_registration: [framework names covering this]
        
  caveats:
    - [any limitations or special considerations]
```

## Selection Examples

### Example 1: RCT Protocol Review
```yaml
primary_framework:
  name: SPIRIT 2013
  justification: "This is a randomized controlled trial protocol assessment, and SPIRIT provides the definitive checklist for protocol completeness and quality."
  
secondary_frameworks:
  - name: ICH-GCP E6(R2)
    role: "Ensures protocol addresses GCP conduct standards"
  - name: Declaration of Helsinki
    role: "Verifies ethical principles are addressed"
```

### Example 2: Published RCT Critique
```yaml
primary_framework:
  name: CONSORT 2010
  justification: "This is a published trial manuscript, and CONSORT provides the definitive reporting checklist."
  
secondary_frameworks:
  - name: ICH-GCP E6(R2)
    role: "Assesses whether reported design meets GCP standards"
  - name: SPIRIT 2013
    role: "Checks consistency between reported methods and protocol standards"
```

### Example 3: Ethics Review
```yaml
primary_framework:
  name: Declaration of Helsinki
  justification: "The primary concern is ethical compliance, and Helsinki provides the foundational ethical principles for human research."
  
secondary_frameworks:
  - name: ICH-GCP E6(R2)
    role: "Adds GCP-specific ethical requirements"
```

### Example 4: Statistical Design Review
```yaml
primary_framework:
  name: ICH E9-R1
  justification: "This trial has complex intercurrent events and requires precise estimand specification; ICH E9-R1 is the definitive framework."
  
secondary_frameworks:
  - name: ICH-GCP E6(R2)
    role: "Ensures statistical design meets GCP standards"
  - name: GRADE
    role: "Provides context for evidence quality assessment"
```

## Quality Gate
Before returning control to the main harness:
- [ ] Primary framework is selected and justified
- [ ] Framework is appropriate for trial type and assessment goal
- [ ] Secondary frameworks add meaningful coverage
- [ ] All citations are complete and accurate
- [ ] Scoring dimension coverage is documented
- [ ] Jurisdiction-specific standards are noted if applicable
- [ ] Output is internally consistent and ready for research stage

## Special Cases

### Multiple Appropriate Frameworks
When more than one framework could be primary:
- Select the most specific to the assessment goal
- Note the alternative as secondary
- Explain the trade-off in justification

### Novel Trial Designs
For designs not well-covered by existing frameworks:
- Select the closest applicable framework
- Add explicit caveat about limited framework coverage
- Recommend specialized methodological consultation

### Degraded Mode (Offline)
If framework documents cannot be accessed:
- Use SECOND-KNOWLEDGE-BRAIN.md framework definitions
- State that framework details are from local knowledge base
- Recommend verification with authoritative sources

## Transition to Research Stage

After framework selection completes successfully:
- Return the structured selection to the main harness
- Main harness proceeds to research stage
- Research stage gathers evidence using selected framework(s) as the evaluation lens
