# AI-Assisted Open Source License Compliance System

**[Türkçe kullanıcı kılavuzu](docs/08-user-guide/README.md) · [Akademik rapor](docs/09-final-report/academic-report.md) · [PDF](docs/09-final-report/academic-report.pdf) · [Word](docs/09-final-report/academic-report.docx)**

## Project Overview

An academic Software Engineering MVP for developers reviewing **npm dependencies**. Upload a manifest, a lockfile, or both to trace a license finding back to a package version, its evidence and the rule that produced it. The Turkish web interface runs locally. The core workflow needs no AI credentials.

![Turkish dashboard with the new analysis action](docs/08-user-guide/screens/dashboard.png)

## Problem Statement

A package can be technically compatible with a target license under specific conditions while still requiring organizational review. For example, an MIT dependency may require a copyright notice. Identifying the obligation does not prove that the notice ships with the product.

## Key Features

- Inspect package.json and root package-lock.json v2/v3 files without executing package scripts.
- Distinguish declared ranges from locked versions and direct dependencies from transitive ones.
- Normalize SPDX expressions, retain conflicting evidence and flag missing information.
- Review directional compatibility, obligations and policy decisions side by side.
- Reopen versioned reports from local SQLite history, even when AI is unavailable.

## Architecture

The React client communicates with a layered FastAPI monolith. The domain evaluates licenses and policies. Infrastructure handles persistence and optional external services.

```mermaid
flowchart LR
    UI[React UI] --> API[FastAPI]
    API --> Analysis[npm and SPDX analysis]
    Analysis --> Rules[Compatibility rules]
    Rules --> Policy[Institutional policy]
    Policy --> DB[(SQLite snapshots)]
    DB --> Report[Report and history]
    DB --> Retrieval[Verified clauses]
    Retrieval --> Model[Optional Gemini explanation]
    Model --> Gate[Schema and citation checks]
    Gate -->|Validated text only| Report
```

## Technology Stack

| Area | Verified versions |
|---|---|
| Backend | Python 3.13.18, FastAPI 0.168.1, Pydantic 2.14.4, Uvicorn 0.57.0 |
| Frontend | React 19.2.9, TypeScript 5.9.3, Vite 8.4.4, Tailwind CSS 4.3.5 |
| Runtime and data | Node.js 26.15.0 LTS, npm 11.21.3, SQLite 3.55.0, SPDX License List 3.29.0 |
| Verification | Pytest 9.2.0, coverage.py 7.10.7, Node.js test runner |

## AI-Assisted Explanations and RAG

The rule engine records the technical result and the policy engine records a separate decision **before** any model request. Metadata-based retrieval selects clauses by SPDX identifier, document version and section. The provider receives a limited summary and selected evidence. The backend checks the response structure, citations and claim support before publication.

Gemini 3.5 Flash-Lite remains conditional and disabled by default. A previous live integration run produced [one Turkish explanation with four citations](docs/08-user-guide/screens/recorded-explanation.png). An invalid response cannot override either decision.

## Application Screenshots

| License evidence and obligations | Institutional policy and rationale |
|---|---|
| [![Dependency evidence](docs/08-user-guide/screens/dependencies.png)](docs/08-user-guide/screens/dependencies.png) | [![Policy decision](docs/08-user-guide/screens/policy.png)](docs/08-user-guide/screens/policy.png) |

[Upload form](docs/08-user-guide/screens/upload.png) · [Analysis summary](docs/08-user-guide/screens/summary.png) · [Report](docs/08-user-guide/screens/report.png) · [History](docs/08-user-guide/screens/history.png)

---

## Installation

The verified environment is macOS ARM64 with Python 3.13.18 and Node.js 26.15.0. The Python hash locks target this platform. Start from a clean checkout with those runtimes on PATH.

```sh
git clone https://github.com/betul-bostan/oss-license-compliance-system.git
cd oss-license-compliance-system
(cd backend && python3.13 -m venv .venv && .venv/bin/python -m pip install --only-binary=:all: --require-hashes -r requirements-dev.txt && .venv/bin/python -m pip check)
(cd frontend && npm ci --no-audit --no-fund)
```

## Quick Start

Open two terminals at the repository root. Keep provider access and registry enrichment disabled for the local demo.

**Terminal 1 — Backend**

```sh
cd backend
unset GEMINI_API_KEY OPENAI_API_KEY OSS_DATABASE_PATH
OSS_AI_PROVIDER=disabled OSS_MAX_REGISTRY_REQUESTS=0 .venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

**Terminal 2 — Frontend**

```sh
cd frontend
unset GEMINI_API_KEY OPENAI_API_KEY
npm run dev
```

Open the [dashboard](http://127.0.0.1:5173/), select **Yeni analiz başlat**, and choose the two npm files in frontend/. Try GPL-3.0-only, **Birleşik çalışma** and **Dağıtım** as a hypothetical scenario. Leave the registry checkbox unchecked. Select **Analizi başlat** and inspect the result. The example target does not assign a license to this repository.

## API Overview

[Interactive API documentation](http://127.0.0.1:8000/docs) · [Health check](http://127.0.0.1:8000/health)

All eight operations use the base path `/api/v1/analyses`. The health check is separate.

| Method | Relative path | Purpose |
|---|---|---|
| POST | Base path | Create an analysis from multipart files |
| GET | Base path | Browse history with a cursor |
| GET | `/{analysisId}` | Read the analysis summary |
| GET | `/{analysisId}/dependencies` | Inspect packages and license evidence |
| GET | `/{analysisId}/policy` | Read policy decisions |
| POST | `/{analysisId}/explanations` | Request an explanation when authorized |
| GET | `/{analysisId}/explanations/latest` | Read the latest attempt without contacting a model |
| GET | `/{analysisId}/report` | Retrieve the recorded report |

## Testing and Evaluation

```sh
(cd backend && unset GEMINI_API_KEY OPENAI_API_KEY PILOT_ENABLED && .venv/bin/python -m pytest -q -W error tests)
(cd frontend && npm test && npm run build)
```

| Recorded measure | Result |
|---|---|
| Automated tests | 348/348 backend and 29/29 frontend, 377/377 total |
| Core and extended line coverage | 95.14% and 95.28% |
| API operations and requirements traced | 8/8 and 68/68 |
| Mandatory rule cases | 15/15 matched both labels and required evidence |
| False ALLOW decisions | 0 of 14 cases requiring DENY or REVIEW |
| Acceptance criteria met | **29/39 (74.36%)** |
| Local analysis of 82 dependency records | p50 115.139 ms, p95 265.030 ms across 30 runs, excluding network and live inference |

[Evaluation report](docs/06-testing/final-test-evaluation.md) · [Acceptance evidence](docs/06-testing/acceptance-status.csv) · [Charts and source data](docs/09-final-report/README.md)

## Known Limitations

- The MVP covers a limited set of npm inputs, license clauses and policy rules. It provides decision support, not legal advice or certification.
- Final system acceptance remains open. Automated test success does not establish complete acceptance.
- The [exploratory pilot](docs/06-testing/academic-pilot.md) ended with two local validation rejections, one timeout and one HTTP error. It produced no published explanations or comparable pairs. Independent human evaluation was unavailable. No advantage of the hybrid approach has been established.
- Historical analysis databases and credentials are private and excluded from Git. A fresh checkout starts without the recorded Gemini example.

## Documentation

- [Installation and offline demo](docs/07-deployment/README.md)
- [Technical guide](docs/04-architecture/technical-guide.md)
- [Research report](docs/01-domain-research/domain-research-report.md) and [benchmark review](docs/02-benchmark/benchmark-analysis-report.md)
- [Requirements](docs/03-requirements/software-requirements-specification.md) and [design baseline](docs/05-design/system-design-baseline.md)
- [Full document register](docs/00-project-management/document-register.md)

## Future Work

Validate input and context boundaries on an approved target environment, expand negative rule cases and independently assess citations and claim support before comparing AI approaches.

## License

No project-level license file or package license declaration was found in this revision. The licenses analyzed by the application apply to their respective components.

## Author

**[Betül Bostan](https://github.com/betul-bostan)** · Software Engineering academic project
