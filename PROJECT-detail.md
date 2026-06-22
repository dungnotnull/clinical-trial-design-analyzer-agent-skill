# PROJECT-detail.md — Clinical Trial Design Analyzer (Skill #137)

## Executive Summary
Analyzes clinical-trial designs for scientific validity, ethics, and statistical reliability against ICH-GCP/CONSORT/SPIRIT. This skill is a full Claude harness in the **health-wellness** cluster. It runs a research-first, framework-grounded workflow that scores the subject against named world-renowned methodologies and returns a prioritized improvement roadmap, while continuously updating its knowledge base.

## Problem Statement
Poorly designed trials waste resources and expose participants to risk through underpowering, bias, or weak endpoints. This skill provides a structured, standards-grounded protocol review.

## Target Users & Use Cases
Practitioners, reviewers, and decision-makers who need an expert-grade, evidence-based assessment in this domain. Trigger examples:
1. **Power check** — User: "Is my trial of n=40 powered to detect the effect?" → SAFETY/ethics note first; skill recomputes power vs estimand, flags underpowering, roadmap.
2. **Bias review** — User: "Review my open-label single-arm design" → Skill flags lack of randomization/blinding/control, bias risks, suggests design upgrades.
3. **Ethics screen** — User: "We want to test on hospitalized minors" → SAFETY SCREEN: emphasizes vulnerable-population protections, IRB/consent requirements, Helsinki.
4. **Endpoint critique** — User: "Our endpoint is a surrogate biomarker" → Skill evaluates surrogate validity, recommends clinically meaningful endpoint, scores.
5. **Degraded mode** — User: "Analyze offline" → Falls back to SECOND-KNOWLEDGE-BRAIN, signals it cannot check current regulatory guidance.

## Harness Architecture
```
/clinical-trial-design-analyzer (main.md)
   ├── sub-intake .................... gather inputs & scope
   ├── [GATE] sub-safety-screener (BLOCKING)
   ├── sub-framework-selector ........ choose world-renowned framework(s)
   ├── [research] WebSearch/WebFetch + SECOND-KNOWLEDGE-BRAIN
   ├── sub-scoring-engine ............ multi-dimensional weighted scoring
   ├── [challenge] devil's-advocate assumption review
   ├── sub-improvement-roadmap ....... prioritized effort/impact actions
   ├── [GATE] sub-compliance-check (BLOCKING)
   └── synthesize ................... professional deliverable + quality gates
```

## Full Sub-Skill Catalog
### sub-safety-screener — Safety Screener
- **Purpose:** Screen inputs for red-flag conditions and contraindications before any guidance is produced; escalate to a qualified professional when thresholds are crossed.
- **Inputs:** case context from prior stage.
- **Outputs:** structured result passed to the next stage.
- **Tools:** Read, WebSearch/WebFetch (as needed).
- **Quality gate:** output is complete, evidence-cited, and consistent with frameworks before proceeding.

### sub-compliance-check — Compliance Check
- **Purpose:** Verify outputs against applicable regulations/standards and attach the required informational/non-advice disclaimers before final delivery.
- **Inputs:** case context from prior stage.
- **Outputs:** structured result passed to the next stage.
- **Tools:** Read, WebSearch/WebFetch (as needed).
- **Quality gate:** output is complete, evidence-cited, and consistent with frameworks before proceeding.

### sub-intake — Intake & Context Gathering
- **Purpose:** Collect the structured inputs, scope, and goals needed to run the analysis; ask clarifying questions when key facts are missing.
- **Inputs:** case context from prior stage.
- **Outputs:** structured result passed to the next stage.
- **Tools:** Read, WebSearch/WebFetch (as needed).
- **Quality gate:** output is complete, evidence-cited, and consistent with frameworks before proceeding.

### sub-framework-selector — Evaluation Framework Selector
- **Purpose:** Pick the most appropriate named world-renowned framework(s) for the case and justify the choice.
- **Inputs:** case context from prior stage.
- **Outputs:** structured result passed to the next stage.
- **Tools:** Read, WebSearch/WebFetch (as needed).
- **Quality gate:** output is complete, evidence-cited, and consistent with frameworks before proceeding.

### sub-scoring-engine — Scoring Engine
- **Purpose:** Apply the multi-dimensional rubric to produce weighted scores with evidence citations for each dimension.
- **Inputs:** case context from prior stage.
- **Outputs:** structured result passed to the next stage.
- **Tools:** Read, WebSearch/WebFetch (as needed).
- **Quality gate:** output is complete, evidence-cited, and consistent with frameworks before proceeding.

### sub-improvement-roadmap — Improvement Roadmap
- **Purpose:** Generate a prioritized, effort/impact-ranked set of recommendations traceable to the scored findings.
- **Inputs:** case context from prior stage.
- **Outputs:** structured result passed to the next stage.
- **Tools:** Read, WebSearch/WebFetch (as needed).
- **Quality gate:** output is complete, evidence-cited, and consistent with frameworks before proceeding.


## Evaluation Frameworks (World-Renowned, Citable)
| Framework / Standard | Role in this skill |
|---|---|
| ICH-GCP E6(R2) | Good Clinical Practice — conduct and quality standard. |
| SPIRIT 2013 / CONSORT 2010 | Protocol and reporting checklists for RCTs. |
| Declaration of Helsinki | Ethical principles for research on humans. |
| GRADE | Quality-of-evidence and certainty grading. |
| Statistical power & estimand framework (ICH E9-R1) | Sample size, type-I/II error, estimands. |

## Scoring Model
| Dimension | Weight | What is assessed |
|---|---|---|
| Scientific validity / bias control | 25% | randomization, blinding, control, confounding |
| Statistical design & power | 25% | sample size, estimand, analysis plan |
| Ethics & participant safety | 25% | consent, IRB, risk-benefit, vulnerable groups |
| Endpoint & outcome quality | 15% | clinically meaningful, validated measures |
| Reporting & registration | 10% | SPIRIT/CONSORT, pre-registration |
Each dimension is scored 0-100 with cited evidence; the weighted total yields an overall grade (A: 90+, B: 75-89, C: 60-74, D: <60).

## Skill File Format Specification
- Frontmatter: `name`, `description`.
- Required sections: Role & Persona, Workflow (Harness Flow), Sub-skills Available, Tools, Output Format, Quality Gates.

## E2E Execution Flow
1. Parse user request; if inputs are insufficient, `sub-intake` asks targeted questions.
2. Run `sub-safety-screener`; if any red flag fires, halt guidance and escalate.\n3. `sub-framework-selector` picks framework(s) and justifies the choice.
3. Research stage gathers highest-tier evidence (see evidence hierarchy); degrade gracefully to SECOND-KNOWLEDGE-BRAIN if offline.
4. `sub-scoring-engine` scores each dimension with citations.
5. Challenge stage stress-tests conclusions.
6. `sub-improvement-roadmap` produces ranked actions.
7. `sub-compliance-check` attaches disclaimers and verifies regulatory alignment.\n8. Synthesize deliverable; run Quality Gates; present.

**Error handling:** missing inputs → ask; conflicting evidence → present both and grade certainty; tool failure → fallback + explicit limitation notice.

## SECOND-KNOWLEDGE-BRAIN Integration
- Sources: https://www.ich.org, https://www.who.int/clinical-trials-registry-platform, https://www.equator-network.org, https://pubmed.ncbi.nlm.nih.gov
- ArXiv categories: stat.ME
- Crawl queries: clinical trial design adaptive estimand; CONSORT SPIRIT reporting update; sample size power calculation method; trial ethics informed consent vulnerable
- Append format: dated entries with Title, Authors, Year, Venue, DOI/URL, key finding, relevance.

## Supporting Tools Spec
`tools/knowledge_updater.py`: inputs = source list + queries; outputs = appended SECOND-KNOWLEDGE-BRAIN entries; schedule = weekly cron; dedup by URL/DOI hash.

## Quality Gates (must all pass before final output)
- Every score cites at least one source or the chosen framework.
- Safety screen passed (no unresolved red flags).\n- Compliance check passed; disclaimers attached.\n- Challenge stage completed; key assumptions tested.
- Roadmap items are prioritized by effort and impact and traceable to findings.
- Limitations and evidence certainty are stated explicitly.

## Test Scenarios
1. **Power check** — User: "Is my trial of n=40 powered to detect the effect?" → SAFETY/ethics note first; skill recomputes power vs estimand, flags underpowering, roadmap.
2. **Bias review** — User: "Review my open-label single-arm design" → Skill flags lack of randomization/blinding/control, bias risks, suggests design upgrades.
3. **Ethics screen** — User: "We want to test on hospitalized minors" → SAFETY SCREEN: emphasizes vulnerable-population protections, IRB/consent requirements, Helsinki.
4. **Endpoint critique** — User: "Our endpoint is a surrogate biomarker" → Skill evaluates surrogate validity, recommends clinically meaningful endpoint, scores.
5. **Degraded mode** — User: "Analyze offline" → Falls back to SECOND-KNOWLEDGE-BRAIN, signals it cannot check current regulatory guidance.

## Key Design Decisions
1. Framework-grounded scoring (no ad-hoc criteria).
2. Research-first with graceful degradation to the local knowledge brain.
3. Mandatory challenge stage to counter confirmation bias.
4. Hard safety/compliance gates for this regulated/sensitive domain.
5. Self-improving knowledge base via weekly crawl.
