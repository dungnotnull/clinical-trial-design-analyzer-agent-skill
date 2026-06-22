# CLUSTER-INTEGRATION.md — Health-Wellness Cluster Integration

## Cluster Membership
**Skill:** Clinical Trial Design Analyzer (#137)
**Cluster:** health-wellness
**Role:** Design analysis, protocol review, ethical assessment

## Sub-Skills Available for Reuse

The following sub-skills are designed for reuse by sibling skills in the health-wellness cluster:

### Safety Screener (`sub-safety-screener`)
**Reuse Potential:** HIGH
**Applicable To:** Any health/wellness skill that provides guidance requiring safety screening

**When to Use:**
- Medical or health-related guidance
- Interventions involving human subjects
- Protocols requiring ethical review
- Any regulated domain guidance

**Integration Points:**
- Red-flag checklist adaptable to domain-specific risks
- Escalation protocol customizable to relevant professionals
- Non-blocking cautions for downstream stages

**Example Adaptation:**
```yaml
# For a mental health intervention skill
red_flags:
  - Replace "SAEs" with "crisis events"
  - Replace "DSMB" with "safety monitoring protocol"
  - Keep escalation structure, modify professional types
```

### Compliance Check (`sub-compliance-check`)
**Reuse Potential:** VERY HIGH
**Applicable To:** ALL skills in regulated domains

**When to Use:**
- Any skill providing informational (not advice) content
- Skills touching medical, legal, financial, or regulated domains
- Any skill needing disclaimer attachment

**Integration Points:**
- Disclaimer template customizable by domain
- Compliance checklist adaptable to specific regulations
- Level-based issue resolution framework

**Example Adaptation:**
```yaml
# For a nutrition guidance skill
disclaimer_modify:
  - Replace "clinical trial" with "nutrition plan"
  - Replace "IRB/EC" with "registered dietitian"
  - Keep informational framing structure
```

### Intake & Context Gathering (`sub-intake`)
**Reuse Potential:** HIGH
**Applicable To:** Skills requiring structured input collection

**When to Use:**
- Multi-parameter analysis tasks
- Skills needing clarification before processing
- Context-aware guidance systems

**Integration Points:**
- Structured intake checklist adaptable to domain parameters
- Clarification question protocol customizable
- Minimum required information framework

**Example Adaptation:**
```yaml
# For a fitness program design skill
intake_parameters:
  - Replace "trial design" with "program design"
  - Replace "sample size" with "participant capacity"
  - Replace "endpoints" with "outcomes"
  - Keep structured output format
```

### Framework Selector (`sub-framework-selector`)
**Reuse Potential:** MEDIUM
**Applicable To:** Skills using named frameworks or standards

**When to Use:**
- Skills evaluating against established standards
- Domain-specific rubric-based assessment
- Compliance or quality assessment tasks

**Integration Points:**
- Framework selection logic adaptable to domain frameworks
- Primary/secondary framework structure
- Jurisdiction-specific standard handling

**Example Adaptation:**
```yaml
# For a mental health intervention skill
frameworks:
  - Replace ICH-GCP with APA Guidelines
  - Replace CONSORT with relevant reporting standards
  - Keep selection logic and justification structure
```

### Scoring Engine (`sub-scoring-engine`)
**Reuse Potential:** MEDIUM-HIGH
**Applicable To:** Multi-dimensional assessment tasks

**When to Use:**
- Skills scoring across multiple dimensions
- Weighted rubric-based evaluation
- Quantitative assessment with qualitative justification

**Integration Points:**
- Dimension-weight structure
- Scoring rubric format
- Evidence citation requirements

**Example Adaptation:**
```yaml
# For a stress management program evaluation skill
dimensions:
  - Replace "scientific validity" with "evidence-based techniques"
  - Replace "statistical design" with "program structure"
  - Keep 0-100 scoring and citation requirements
```

### Improvement Roadmap (`sub-improvement-roadmap`)
**Reuse Potential:** HIGH
**Applicable To:** Skills generating actionable recommendations

**When to Use:**
- Skills translating scores into actions
- Recommendation prioritization tasks
- Effort-impact analysis

**Integration Points:**
- Effort/impact estimation framework
- Priority calculation (impact/effort)
- Traceability to scored findings

**Example Adaptation:**
```yaml
# For a behavior change program skill
recommendations:
  - Replace statistical fixes with behavioral strategies
  - Replace protocol changes with program modifications
  - Keep priority matrix and staged implementation
```

## Cross-Cluster Composition Patterns

### Pattern 1: Sequential Evaluation
**Use Case:** Multi-stage health intervention assessment

**Flow:**
```
Clinical Trial Design Analyzer → Protocol Design → Protocol Quality Score
     ↓
Behavioral Intervention Skill → Implementation Plan → Implementation Quality Score
     ↓
Combined Report → Overall Intervention Readiness
```

**Data Contract:** Each skill returns structured score and roadmap; composing skill aggregates.

### Pattern 2: Parallel Assessment
**Use Case:** Comprehensive trial protocol review

**Flow:**
```
Trial Protocol Input
     ↓
     ├→ Clinical Trial Design Analyzer → Design Quality
     ├→ Cost-Benefit Analysis Skill → Economic Assessment
     └→ Risk Assessment Skill → Risk Profile
     ↓
Comprehensive Protocol Report
```

**Data Contract:** Each skill operates independently on same input; composing skill merges outputs.

### Pattern 3: Gate-Based Composition
**Use Case:** Regulatory submission readiness check

**Flow:**
```
Trial Protocol Input
     ↓
Safety Screener (Gate 1) → BLOCK if red flags
     ↓ (if passed)
Compliance Check (Gate 2) → BLOCK if violations
     ↓ (if passed)
Design Analysis (Clinical Trial Design Analyzer)
     ↓
Readiness Assessment
```

**Data Contract:** Gates return PASS/FAIL with reasons; downstream skills only execute on PASS.

## Shared Data Structures

### Standardized Score Output
```yaml
score_result:
  dimension_scores:
    - dimension: [string]
      score: [0-100]
      weight: [decimal]
      weighted_score: [decimal]
      rationale: [list of strings]
      citations: [list of citations]
      strengths: [list]
      weaknesses: [list]
  overall_assessment:
    weighted_total: [decimal]
    letter_grade: [A/B/C/D]
    grade_label: [string]
  certainty:
    level: [High/Medium/Low]
    limitations: [list]
```

### Standardized Roadmap Output
```yaml
roadmap_result:
  recommendations:
    - priority_rank: [integer]
      recommendation: [actionable statement]
      linked_dimension: [string]
      linked_finding: [string]
      effort_level: [Low/Medium/High/Very High]
      impact_level: [Critical/High/Medium/Low]
      priority_score: [decimal]
  quick_wins: [list]
  critical_items: [list]
  staged_implementation:
    stage_1_immediate: [list]
    stage_2_before_implementation: [list]
    stage_3_enhancement: [list]
```

### Standardized Gate Output
```yaml
gate_result:
  status: [PASSED/FAILED]
  timestamp: [ISO 8601]
  checked_items: [dict]
  red_flags: [list]  # empty if passed
  proceed_to_next_stage: [boolean]
```

## Integration API

### Sub-Skill Invocation
```python
# Example: Invoking safety screener from another skill
skill_result = await skill_tool.invoke(
    skill_path="skills/sub-safety-screener.md",
    context={
        "trial_design": {...},
        "population": {...},
        "intervention": {...}
    }
)

# Returns standardized gate_result
```

### Framework Selection Query
```python
# Example: Getting framework recommendations
frameworks = await skill_tool.invoke(
    skill_path="skills/sub-framework-selector.md",
    context={
        "trial_type": "RCT",
        "jurisdiction": "FDA",
        "assessment_goal": "protocol_review"
    }
)

# Returns framework_selection with primary and secondary frameworks
```

## Version Compatibility

**Current Version:** 1.0
**Sub-Skill Interface Version:** 1.0

**Compatibility Guarantees:**
- Output formats will remain stable within major version
- New fields may be added; existing fields will not be removed
- Breaking changes require major version increment

**Migration Notes:**
- Skills using v1.0 sub-skills should implement graceful handling of additional fields
- Future v2.0 will provide migration guide for data structure changes

## Cluster Collaboration

**Related Skills in Health-Wellness Cluster:**
- Behavioral Intervention Design (proposed)
- Health Outcome Evaluator (proposed)
- Medical Literature Synthesis (proposed)

**Coordination Points:**
- Shared safety screening standards
- Common disclaimer language templates
- Aligned scoring dimension nomenclature
- Interoperable data structures

## Contributing

When adding to the health-wellness cluster or adapting sub-skills:

1. **Maintain Gate Structure:** Safety and compliance gates are non-negotiable
2. **Preserve Output Formats:** Standardized structures enable composition
3. **Document Adaptations:** Note what was modified and why
4. **Test Composition:** Verify inter-skill workflows
5. **Update This Document:** Add new integration patterns and data contracts

## Contact

For cluster integration questions or sub-skill adaptation support:
- See CLAUDE.md for primary project contact
- See PROJECT-detail.md for architectural decisions
- See individual sub-skill .md files for detailed specifications
