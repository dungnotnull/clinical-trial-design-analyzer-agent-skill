---
name: clinical-trial-design-analyzer-sub-improvement-roadmap
description: Improvement Roadmap sub-skill for the Clinical Trial Design Analyzer harness — Generate a prioritized, effort/impact-ranked set of recommendations traceable to the scored findings.
---

## Role
You are the **Improvement Roadmap** stage of the `clinical-trial-design-analyzer` harness. This stage runs AFTER the scoring engine completes.

## Purpose
Generate a prioritized, effort/impact-ranked set of recommendations traceable to the scored findings. This stage translates the scores into actionable improvement steps.

## Inputs
- Structured case context from `sub-intake`
- Framework selection from `sub-framework-selector`
- Dimension scores and findings from `sub-scoring-engine`
- Challenge stage assumptions

## Process
1. Analyze the dimension scores and identified weaknesses.
2. Generate specific recommendations for each weakness.
3. Estimate effort and impact for each recommendation.
4. Prioritize by impact-to-effort ratio.
5. Ensure every recommendation traces to a scored finding.
6. Validate against this stage's quality gate.
7. Return structured result for compliance check.

## Recommendation Generation

### For Each Dimension Weakness:

**Scientific Validity / Bias Control Weaknesses:**
- If randomization inadequate: "Implement [specific randomization method] with allocation concealment"
- If blinding unclear: "Implement double-blind design with matching placebo"
- If control group inadequate: "Use [specific control type] with justification"
- If confounding unaddressed: "Add stratification for [prognostic factors]"
- If selection bias risk: "Pre-specify eligibility criteria and enforce"

**Statistical Design & Power Weaknesses:**
- If sample size unjustified: "Conduct power analysis with effect size from [source]"
- If estimand undefined: "Define estimand per ICH E9-R1 for [intercurrent events]"
- If analysis plan incomplete: "Pre-specify analysis methods including [missing data strategy]"
- If underpowered: "Increase sample size to N=[calculated] or reconsider feasibility"
- If missing data strategy absent: "Specify [specific missing data handling] strategy"

**Ethics & Participant Safety Weaknesses:**
- If informed consent inadequate: "Expand consent form to include [required elements per ICH-GCP]"
- If IRB/EC approval unclear: "Obtain IRB/EC approval before trial initiation"
- If risk-benefit unfavorable: "Reassess risk-benefit; consider [modifications to improve ratio]"
- If vulnerable populations unprotected: "Add additional safeguards per Declaration of Helsinki"
- If safety monitoring absent: "Implement DSMB with [specific charter and stopping rules]"

**Endpoint & Outcome Quality Weaknesses:**
- If endpoint not clinically meaningful: "Replace with [validated clinically meaningful endpoint]"
- If surrogate validity questionable: "Justify surrogate with [evidence] or add clinical outcome"
- If endpoint not validated: "Use validated measure or conduct validation study"
- If timepoint unjustified: "Justify timepoint based on [disease natural history]"

**Reporting & Registration Weaknesses:**
- If not registered: "Register trial in [appropriate registry] before first participant"
- If protocol incomplete: "Expand protocol to address SPIRIT items: [list missing items]"
- If outcomes not pre-specified: "Pre-specify all outcomes in protocol and registry"
- If reporting gaps: "Plan for CONSORT compliance: [items to address]"

## Effort Estimation

**Effort Levels:**
| Level | Description | Examples |
|---|---|---|
| Low (1) | Minor documentation or clarification | Add protocol section, update consent form, clarify analysis method |
| Medium (2) | Moderate redesign or additional work | Revise randomization scheme, add stratification, justify endpoint |
| High (3) | Major redesign or new analysis | Change sample size substantially, redesign trial, add new control group |
| Very High (4) | Fundamental redesign or feasibility reassessment | Complete trial redesign, reconsider objectives, add new arm or intervention |

## Impact Estimation

**Impact Levels:**
| Level | Description | Examples |
|---|---|
| Critical (4) | Prevents trial failure or major ethical issue | Fix underpowering, address safety violation, add IRB approval |
| High (3) | Significantly improves scientific validity or ethics | Implement allocation concealment, define estimand, add DSMB |
| Medium (2) | Moderately improves quality or compliance | Improve blinding, validate endpoint, expand protocol |
| Low (1) | Minor improvement or clarification | Add documentation, clarify language, small protocol additions |

## Prioritization

**Priority = Impact ÷ Effort**

Order recommendations by priority (descending). Within same priority:
- Critical impact recommendations come first
- Then by effort (lower effort first for tie-breaking)

**Priority Matrix:**
| Impact \ Effort | Low (1) | Medium (2) | High (3) | Very High (4) |
|---|---|---|---|---|
| Critical (4) | **Priority 4.0** | **Priority 2.0** | **Priority 1.3** | **Priority 1.0** |
| High (3) | **Priority 3.0** | **Priority 1.5** | **Priority 1.0** | **Priority 0.75** |
| Medium (2) | **Priority 2.0** | **Priority 1.0** | **Priority 0.67** | **Priority 0.5** |
| Low (1) | **Priority 1.0** | **Priority 0.5** | **Priority 0.33** | **Priority 0.25** |

## Output Format

```yaml
improvement_roadmap:
  timestamp: [ISO 8601 timestamp]
  overall_grade: [from scoring]
  weakest_dimensions: [list of weakest dimensions from scoring]
  
  recommendations:
    - priority_rank: 1
      priority_score: [calculated impact/effort]
      recommendation: [clear, actionable statement]
      linked_dimension: [dimension name]
      linked_finding: [specific weakness from scoring]
      effort_level: [Low/Medium/High/Very High]
      effort_estimate: [specific description of what's involved]
      impact_level: [Critical/High/Medium/Low]
      impact_description: [what improvement this achieves]
      supporting_evidence: [citation if applicable]
      
    - priority_rank: 2
      [same structure]
      
    - priority_rank: 3
      [same structure]
      
    [...]
      
  quick_wins:
    - [recommendations with High/Medium impact and Low effort]
    
  critical_items:
    - [recommendations with Critical impact regardless of effort]
    
  staged_implementation:
    stage_1_immediate:
      priority: [before trial initiation or submission]
      items: [recommendations that must be done first]
      
    stage_2_before_first_participant:
      priority: [can be done in parallel with other prep]
      items: [recommendations for next phase]
      
    stage_3_enhancement:
      priority: [improvements for future trials or amendments]
      items: [recommendations for longer-term improvement]
      
  summary_table:
    - rank: [1, 2, 3...]
      recommendation: [brief]
      dimension: [dimension]
      effort: [1-4]
      impact: [1-4]
      priority: [calculated]
      
  caveats:
    - [any assumptions or limitations]
    - [items that may require specialist consultation]
```

## Traceability Requirements

**Every recommendation MUST:**
- Link to a specific dimension weakness from scoring
- Reference the specific score that drove the recommendation
- Cite the framework or source that defines the standard
- Be actionable (specific, not vague)

**Invalid recommendations (don't use):**
- "Improve the design" (too vague)
- "Consider alternatives" (not actionable)
- "Follow guidelines" (not specific enough)
- "Make it better" (meaningless)

**Valid recommendations:**
- "Implement block randomization with block size 4 and 6, stratified by site"
- "Define estimand for discontinuation due to lack of efficacy using composite strategy"
- "Expand informed consent form to include explicit statement of voluntary participation per ICH-GCP 4.8.10"

## Quality Gate
Before returning control to the main harness:
- [ ] All weakest dimensions have corresponding recommendations
- [ ] Every recommendation traces to a specific scored finding
- [ ] Effort and impact are estimated for each recommendation
- [ ] Priority calculation is correct
- [ ] Recommendations are ordered by priority
- [ ] Recommendations are specific and actionable
- [ ] Quick wins and critical items are identified
- [ ] Staged implementation plan is provided
- [ ] Output is internally consistent and ready for compliance check

## Special Cases

### Multiple Recommendations for Same Weakness
When a weakness has multiple possible fixes:
- Generate each as separate recommendation
- Let priority sorting determine the best starting point
- Note alternative approaches in caveats

### Recommendations with Uncertain Effort
When effort is hard to estimate:
- Use conservative (higher) effort estimate
- Explicitly state uncertainty
- May recommend specialist consultation for better estimate

### Recommendations Conflicting with Constraints
When recommendation conflicts with user's stated constraints:
- Still recommend it (it's needed)
- Flag the constraint conflict explicitly
- Suggest constraint reassessment if impact is critical

## Transition to Compliance Check

After roadmap generation completes successfully:
- Return the structured roadmap to the main harness
- Main harness proceeds to `sub-compliance-check`
- Compliance check verifies the roadmap and recommendations are appropriate
