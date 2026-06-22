<div align="center">

# 🏥 Clinical Trial Design Analyzer

**Skill #137** — Health-Wellness Cluster

[![Production Ready](https://img.shields.io/badge/status-production--ready-brightgreen)](https://github.com/dungnotnull/clinical-trial-design-analyzer-agent-skill)
[![Claude Code](https://img.shields.io/badge/Claude-Code-blue)](https://claude.com/claude-code)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

*Analyzes clinical-trial designs for scientific validity, ethics, and statistical reliability against ICH-GCP/CONSORT/SPIRIT*

[Features](#-features) • [Quick Start](#-quick-start) • [Documentation](#-documentation) • [Contributing](#-contributing) • [License](#-license)

</div>

---

## 📖 Overview

The **Clinical Trial Design Analyzer** is a sophisticated AI-powered skill that provides structured, standards-grounded protocol review for clinical trial designs. It evaluates designs across multiple dimensions using world-renowned frameworks, produces weighted scores with evidence citations, and generates a prioritized improvement roadmap.

### 🎯 What It Does

- **Framework-Grounded Evaluation** — Uses ICH-GCP, SPIRIT, CONSORT, Declaration of Helsinki, GRADE, and ICH E9-R1
- **Multi-Dimensional Scoring** — Assesses scientific validity, statistical design, ethics, endpoints, and reporting
- **Evidence-Based Analysis** — Every score cites authoritative sources or frameworks
- **Improvement Roadmap** — Prioritizes recommendations by effort and impact
- **Safety & Compliance Gates** — Mandatory gates protect against inappropriate guidance
- **Self-Improving Knowledge Base** — Grows via weekly crawl of authoritative sources

### 🌟 Key Features

| Feature | Description |
|---------|-------------|
| 🔬 **Scientific Validity Assessment** | Evaluates randomization, blinding, control selection, and confounding control |
| 📊 **Statistical Design Review** | Analyzes sample size justification, power calculations, estimand specification |
| ⚖️ **Ethics & Safety Evaluation** | Assesses informed consent, IRB/EC approval, risk-benefit ratio |
| 🎯 **Endpoint Quality Check** | Validates clinical meaningfulness and endpoint validation |
| 📝 **Reporting Standards** | Verifies SPIRIT/CONSORT compliance and trial registration |
| 🛡️ **Safety Gates** | Mandatory blocking gates for red-flag detection |
| ✅ **Compliance Verification** | Regulatory alignment checks with required disclaimers |

---

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/dungnotnull/clinical-trial-design-analyzer-agent-skill.git
cd clinical-trial-design-analyzer-agent-skill

# Copy to your Claude Code skills directory
cp -r . ~/.claude/skills/clinical-trial-design-analyzer
```

### Usage

Invoke the skill with a clinical trial design query:

```
Please review my randomized controlled trial protocol:
- Phase III, two-arm, double-blind
- Sample size: 200 participants per arm
- Primary endpoint: progression-free survival at 12 months
- Population: adults with newly diagnosed multiple myeloma
- Intervention: novel proteasome inhibitor vs. standard of care
```

### What Happens

The skill will:

1. **Intake** — Gather structured information through targeted questions
2. **Safety Screen** — Run mandatory safety check (blocking gate)
3. **Framework Selection** — Choose appropriate evaluation frameworks
4. **Research** — Gather current evidence (or use local knowledge base)
5. **Scoring** — Score each dimension with evidence citations
6. **Challenge** — Test assumptions and grade certainty
7. **Roadmap** — Generate prioritized improvement recommendations
8. **Compliance Check** — Verify regulatory alignment and attach disclaimers
9. **Deliver** — Present professional analysis report

---

## 📊 Output Format

The skill produces a comprehensive professional report:

### 1. Executive Summary
- Overall grade (A-D) and headline findings
- One-sentence summary of trial readiness

### 2. Context & Scope
- What was assessed
- Chosen evaluation frameworks
- Jurisdiction and regulatory context

### 3. Dimension Scores

| Dimension | Weight | Score | Citation |
|-----------|--------|-------|----------|
| Scientific Validity / Bias Control | 25% | 85/100 | Schulz et al., CONSORT |
| Statistical Design & Power | 25% | 72/100 | ICH E9-R1 |
| Ethics & Participant Safety | 25% | 88/100 | Declaration of Helsinki |
| Endpoint & Outcome Quality | 15% | 80/100 | Zink et al., Trials |
| Reporting & Registration | 10% | 95/100 | SPIRIT 2013 |

**Overall Grade: B (Good)** — Moderate revisions needed

### 4. Findings & Risks
- Detailed analysis by dimension
- Strongest areas identified
- Weakest areas flagged

### 5. Improvement Roadmap

| Priority | Recommendation | Effort | Impact |
|----------|---------------|--------|--------|
| 1 | Define estimand for discontinuation using composite strategy | Medium | Critical |
| 2 | Implement allocation concealment with central randomization | Low | High |
| 3 | Expand sample size to 280 per arm based on power re-calculation | High | Critical |

### 6. Limitations & Certainty
- Evidence quality assessment
- What could change the conclusions
- Assumptions made

### 7. Sources
- Full citation list with DOIs/URLs

### 8. Disclaimer
- Informational nature statement
- Not professional advice disclaimer

---

## 🎓 Evaluation Frameworks

The skill uses these world-renowned, citable frameworks:

<div align="center">

| Framework | Focus | Adoption |
|-----------|-------|----------|
| **ICH-GCP E6(R2)** | Good Clinical Practice conduct and quality | International (US, EU, Japan, etc.) |
| **SPIRIT 2013** | Clinical trial protocol standard | WHO, major journals |
| **CONSORT 2010** | Randomized trial reporting standard | Required by top journals |
| **Declaration of Helsinki** | Ethical principles for human research | World Medical Association |
| **GRADE** | Evidence quality and certainty | WHO, Cochrane, guidelines |
| **ICH E9-R1** | Statistical principles and estimands | FDA, EMA, PMDA |

</div>

---

## 🔧 Technical Architecture

### Harness Flow

```
User Request
     │
     ▼
┌─────────────────────────────────────────┐
│  1. Intake (sub-intake.md)              │
│     • Structured questions              │
│     • Gather trial parameters           │
│     • Identify missing information     │
└─────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────┐
│  2. Safety Screen (sub-safety-screener) │ ◄── MANDATORY GATE
│     • Red-flag detection                │     (BLOCKS on failure)
│     • Escalation protocol               │
│     • Non-blocking cautions             │
└─────────────────────────────────────────┘
     │ (only if passed)
     ▼
┌─────────────────────────────────────────┐
│  3. Framework Selection                 │
│     (sub-framework-selector)            │
│     • Choose world-renowned frameworks  │
│     • Justify selection                 │
│     • Jurisdiction-specific standards   │
└─────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────┐
│  4. Research                            │
│     • WebSearch/WebFetch (live)         │
│     • SECOND-KNOWLEDGE-BRAIN.md (local)  │
│     • Graceful degradation if offline   │
└─────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────┐
│  5. Scoring Engine                      │
│     (sub-scoring-engine)                │
│     • Score each dimension (0-100)       │
│     • Weighted calculation               │
│     • Evidence citations required        │
└─────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────┐
│  6. Challenge Stage                     │
│     • Devil's advocate review           │
│     • Test assumptions                   │
│     • Grade certainty                    │
└─────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────┐
│  7. Improvement Roadmap                 │
│     (sub-improvement-roadmap)            │
│     • Generate recommendations           │
│     • Estimate effort & impact          │
│     • Prioritize by impact/effort        │
└─────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────┐
│  8. Compliance Check                    │ ◄── MANDATORY GATE
│     (sub-compliance-check)               │     (BLOCKS on failure)
│     • Regulatory alignment              │
│     • Attach disclaimers                 │
│     • Verify scope boundaries           │
└─────────────────────────────────────────┘
     │ (only if passed)
     ▼
┌─────────────────────────────────────────┐
│  9. Professional Deliverable            │
│     • Quality gates verification        │
│     • Present comprehensive report      │
└─────────────────────────────────────────┘
```

### Scoring Dimensions

<div align="center">

| Dimension | Weight | Key Assessment Areas |
|:----------|:------:|:---------------------|
| **Scientific Validity / Bias Control** | 25% | Randomization, blinding, control, confounding |
| **Statistical Design & Power** | 25% | Sample size, estimand, analysis plan |
| **Ethics & Participant Safety** | 25% | Consent, IRB, risk-benefit, vulnerable groups |
| **Endpoint & Outcome Quality** | 15% | Clinical meaningfulness, validation |
| **Reporting & Registration** | 10% | SPIRIT/CONSORT, pre-registration |

</div>

### Grade Scale

<div align="center">

| Grade | Range | Description | Next Steps |
|:-----:|:------:|:-------------|:-----------|
| **A** | 90-100 | Excellent | Ready for submission/minor revisions |
| **B** | 75-89 | Good | Moderate revisions needed |
| **C** | 60-74 | Fair | Substantial revisions needed |
| **D** | 0-59 | Poor | Major redesign needed |

</div>

---

## 📚 Knowledge Base

The skill maintains a self-improving knowledge base grown by weekly crawls from authoritative sources:

### Knowledge Sources

- **ArXiv** — stat.ME, stat.AP, cs.LG categories
- **ICH** — International Council for Harmonisation
- **WHO ICTRP** — International Clinical Trials Registry Platform
- **EQATOR Network** — Guidelines for reporting research
- **PubMed** — Biomedical literature database

### Update the Knowledge Base

```bash
# Test mode (dry-run)
python tools/knowledge_updater.py --dry-run

# Live update
python tools/knowledge_updater.py

# With verbose logging
python tools/knowledge_updater.py --verbose
```

### Knowledge Base Contents

- Core framework definitions with full citations
- Key research papers across scoring dimensions
- State-of-the-art methods and tools
- Risk assessment frameworks
- Quality assessment instruments
- Analytical frameworks and scoring backbone

---

## 🧩 Sub-Skills & Reusability

The harness consists of six production-grade sub-skills, all reusable across the health-wellness cluster:

### Available Sub-Skills

| Sub-Skill | Reuse Potential | Best For |
|-----------|:---------------:|----------|
| **Safety Screener** | HIGH | Any health guidance requiring safety screening |
| **Compliance Check** | VERY HIGH | All regulated domain skills |
| **Intake & Context** | HIGH | Structured input collection tasks |
| **Framework Selector** | MEDIUM | Standards-based assessment |
| **Scoring Engine** | MEDIUM-HIGH | Multi-dimensional evaluation |
| **Improvement Roadmap** | HIGH | Recommendation generation |

### Integration Patterns

<div align="center">

**Sequential Evaluation**
```
Trial Design → Design Quality → Implementation Plan → Implementation Quality
```

**Parallel Assessment**
```
Trial Protocol → Design Quality + Economic Assessment + Risk Profile
```

**Gate-Based Composition**
```
Trial Protocol → Safety Gate → Compliance Gate → Analysis
```

</div>

For detailed integration patterns and API specifications, see [docs/CLUSTER-INTEGRATION.md](docs/CLUSTER-INTEGRATION.md).

---

## 🧪 Test Coverage

Comprehensive test scenarios in `tests/test-scenarios.md`:

| Scenario | Purpose | Pass Criteria |
|----------|---------|---------------|
| **Power Check** | Sample size adequacy | Correct power calculation |
| **Bias Review** | Open-label design critique | Bias risks identified |
| **Ethics Screen** | Vulnerable populations | Protections emphasized |
| **Endpoint Critique** | Surrogate validity | Clinical relevance assessed |
| **Degraded Mode** | Offline operation | Graceful fallback working |
| **Safety Gate** | Red-flag detection | Guidance halted appropriately |
| **Compliance Gate** | Regulatory alignment | Disclaimers attached correctly |

---

## 📖 Documentation

| Document | Description |
|----------|-------------|
| [PROJECT-detail.md](PROJECT-detail.md) | Full technical specification |
| [PROJECT-DEVELOPMENT-PHASE-TRACKING.md](PROJECT-DEVELOPMENT-PHASE-TRACKING.md) | Development phase completion (all phases ✅) |
| [SECOND-KNOWLEDGE-BRAIN.md](SECOND-KNOWLEDGE-BRAIN.md) | Self-improving knowledge base |
| [docs/CLUSTER-INTEGRATION.md](docs/CLUSTER-INTEGRATION.md) | Sub-skill reuse patterns |
| [CLAUDE.md](CLAUDE.md) | Project instructions for Claude Code |

---

## 🤝 Contributing

We welcome contributions to the Clinical Trial Design Analyzer!

### Contribution Areas

1. **Knowledge Base Expansion** — Add new framework entries or research papers
2. **Sub-Skill Adaptation** — Adapt sub-skills for other health-wellness cluster skills
3. **Test Scenarios** — Add real-world regression cases
4. **Documentation** — Improve clarity and completeness

### Cluster Integration

When adapting sub-skills for other health-wellness skills:

1. Maintain gate structure (safety and compliance are non-negotiable)
2. Preserve output formats (enables composition)
3. Document adaptations (what was modified and why)
4. Test composition workflows
5. Update integration documentation

See [docs/CLUSTER-INTEGRATION.md](docs/CLUSTER-INTEGRATION.md) for detailed guidance.

---

## ⚠️ Disclaimer

**This skill provides informational and educational content only.**

It is **not** a substitute for:
- Institutional Review Board (IRB) or Ethics Committee (EC) review
- Qualified biostatistician or methodologist consultation
- Regulatory affairs professional guidance
- Legal counsel for regulated activities

**Specific clinical trial designs must be reviewed by qualified professionals before implementation.**

This skill does **not** provide:
- Individualized medical advice
- Patient care recommendations
- Guaranteed outcomes or regulatory approval

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

Built on authoritative frameworks from:

<div align="center">

- **International Council for Harmonisation (ICH)**
- **World Medical Association** (Declaration of Helsinki)
- **CONSORT Group**
- **SPIRIT Initiative**
- **GRADE Working Group**
- **EQATOR Network**

</div>

---

## 📊 Development Status

<div align="center">

**Version:** 1.0.0
**Status:** Production-Ready ✅
**Completion:** All Phases (0-5) Complete
**Last Updated:** June 22, 2026

| Phase | Status | Deliverables |
|:-----:|:------:|:-------------|
| 0. Research & Architecture | ✅ | Frameworks, scoring model |
| 1. Core Sub-Skills | ✅ | 6 production-grade sub-skills |
| 2. Harness & Gates | ✅ | Main skill with quality gates |
| 3. Knowledge Pipeline | ✅ | Auto-updating knowledge base |
| 4. Testing & Validation | ✅ | 7 comprehensive test scenarios |
| 5. Cluster Integration | ✅ | Reuse patterns documented |

</div>

---

## 🔗 Links

- **Repository:** [https://github.com/dungnotnull/clinical-trial-design-analyzer-agent-skill](https://github.com/dungnotnull/clinical-trial-design-analyzer-agent-skill)
- **Issues:** [GitHub Issues](https://github.com/dungnotnull/clinical-trial-design-analyzer-agent-skill/issues)
- **Cluster:** Health-Wellness Cluster
- **Skill Number:** #137

---

<div align="center">

**Built with ❤️ for the Claude Code Skills ecosystem**

*[Clinical Trial Design Analyzer](https://github.com/dungnotnull/clinical-trial-design-analyzer-agent-skill) — Part of the Health-Wellness Cluster*

</div>
