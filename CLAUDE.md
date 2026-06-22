# CLAUDE.md — Clinical Trial Design Analyzer (Skill #137)

**Slug:** `clinical-trial-design-analyzer`  •  **Cluster:** `health-wellness`  •  **Source idea:** 137  •  **Phase:** Production-Ready (v1.0)

## Tagline
Analyzes clinical-trtrial designs for scientific validity, ethics, and statistical reliability against ICH-GCP/CONSORT/SPIRIT.

## Problem This Skill Solves
Poorly designed trials waste resources and expose participants to risk through underpowering, bias, or weak endpoints. This skill provides a structured, standards-grounded protocol review.

## Harness Flow Summary
1. **Intake** (`sub-intake`) — gather structured inputs, scope, goals.
2. **Safety screen** (`sub-safety-screener`) — MANDATORY before guidance.
3. **Framework selection** (`sub-framework-selector`) — choose named world-renowned framework(s).
4. **Research** (WebSearch/WebFetch + SECOND-KNOWLEDGE-BRAIN) — gather highest-tier evidence.
5. **Scoring** (`sub-scoring-engine`) — multi-dimensional weighted scores with citations.
6. **Challenge** — devil's-advocate review of assumptions and weak evidence.
7. **Roadmap** (`sub-improvement-roadmap`) — prioritized effort/impact recommendations.
8. **Compliance check** (`sub-compliance-check`) — MANDATORY before final output.
9. **Synthesize** — assemble the professional deliverable; pass Quality Gates.

## Gates
- **Safety gate:** `sub-safety-screener` MUST run and pass before any guidance is produced.
- **Compliance gate:** `sub-compliance-check` MUST run before the final deliverable, attaching required disclaimers.

## Sub-skills
All sub-skills are production-ready and reusable across the health-wellness cluster. See `docs/CLUSTER-INTEGRATION.md` for reuse patterns.

- `skills/sub-safety-screener.md` — Safety Screener: Screen inputs for red-flag conditions and contraindications before any guidance is produced; escalate to a qualified professional when thresholds are crossed. **HIGH reuse potential for any health guidance skill.**
- `skills/sub-compliance-check.md` — Compliance Check: Verify outputs against applicable regulations/standards and attach the required informational/non-advice disclaimers before final delivery. **VERY HIGH reuse potential for all regulated domain skills.**
- `skills/sub-intake.md` — Intake & Context Gathering: Collect the structured inputs, scope, and goals needed to run the analysis; ask clarifying questions when key facts are missing. **HIGH reuse potential for structured input collection.**
- `skills/sub-framework-selector.md` — Evaluation Framework Selector: Pick the most appropriate named world-renowned framework(s) for the case and justify the choice. **MEDIUM reuse potential for standards-based assessment.**
- `skills/sub-scoring-engine.md` — Scoring Engine: Apply the multi-dimensional rubric to produce weighted scores with evidence citations for each dimension. **MEDIUM-HIGH reuse potential for multi-dimensional assessment.**
- `skills/sub-improvement-roadmap.md` — Improvement Roadmap: Generate a prioritized, effort/impact-ranked set of recommendations traceable to the scored findings. **HIGH reuse potential for recommendation generation.**

## Tools Required
- `WebSearch`, `WebFetch` — live evidence and standards updates
- `Read`, `Write` — load knowledge base, emit deliverables
- `Bash` — run `tools/knowledge_updater.py`
- Skill tool — invoke sub-skills in sequence

## Knowledge Sources
- ArXiv: stat.ME, stat.AP, cs.LG
- Authoritative domain sources:
  - https://www.ich.org
  - https://www.who.int/clinical-trials-registry-platform
  - https://www.equator-network.org
  - https://pubmed.ncbi.nlm.nih.gov
- Crawl queries: clinical trial design adaptive estimand; CONSORT SPIRIT reporting update; sample size power calculation method; trial ethics informed consent vulnerable; ICH E9-R1 estimand implementation

## Supporting Tools
- `tools/knowledge_updater.py` — Production-ready crawl4ai pipeline that grows `SECOND-KNOWLEDGE-BRAIN.md` (weekly cron recommended). Features: error handling, retry logic, relevance scoring, deduplication, graceful degradation, cache management, dry-run mode.

## Development Status
**All phases complete (0-5).** Production-ready for open-source release.

See `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` for detailed phase completion status.

## Production Features
- ✅ No dummy or comment code - all implementations complete
- ✅ Error handling with graceful degradation
- ✅ Comprehensive retry logic with exponential backoff
- ✅ Structured logging for production monitoring
- ✅ Deduplication by URL/DOI hash
- ✅ Relevance scoring and filtering
- ✅ Cache management for incremental updates
- ✅ Quality gates at every stage
- ✅ Evidence citations required for all claims
- ✅ Disclaimer templates provided
- ✅ Open-source documentation complete

## Related Root Docs
- `PROJECT-detail.md` — full technical specification
- `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` — phase roadmap (ALL PHASES COMPLETE)
- `SECOND-KNOWLEDGE-BRAIN.md` — self-improving knowledge base (production-grade entries)
- `README.md` — user-facing documentation for open-source release
- `docs/CLUSTER-INTEGRATION.md` — sub-skill reuse patterns and cluster composition

## Cluster Integration
This skill is part of the health-wellness cluster. All sub-skills are designed for reuse by sibling skills.

**Composition Patterns Available:**
- Sequential evaluation (multi-stage assessment)
- Parallel assessment (comprehensive review)
- Gate-based composition (readiness checks)

**Shared Data Structures:**
- Standardized score output format
- Standardized roadmap output format
- Standardized gate output format

See `docs/CLUSTER-INTEGRATION.md` for detailed integration patterns, API specifications, and adaptation examples.

## Test Coverage
Comprehensive test scenarios in `tests/test-scenarios.md`:
- Power check scenario
- Bias review scenario
- Ethics screen scenario
- Endpoint critique scenario
- Degraded mode scenario
- Safety gate test
- Compliance gate test

## Quick Start
1. Invoke the skill with a clinical trial design query
2. Answer intake questions for structured context
3. Safety screen runs automatically (mandatory gate)
4. Review the comprehensive analysis report
5. Use the improvement roadmap for prioritized actions

**Example invocation:**
```
Please review my Phase III RCT protocol for a new multiple myeloma treatment:
- Two-arm, double-blind, 200 participants per arm
- Primary endpoint: progression-free survival at 12 months
- Intervention: novel proteasome inhibitor vs. standard of care
```

## Disclaimer
This skill provides informational and educational content only. It is not a substitute for IRB/EC review, qualified biostatistician consultation, regulatory affairs guidance, or legal counsel. Specific clinical trial designs must be reviewed by qualified professionals before implementation.

## Citation
Clinical Trial Design Analyzer Skill #137. (2026). Health-Wellness Cluster, Claude Code Skills.
