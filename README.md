<picture>
  <source media="(max-width: 1011px) and (prefers-color-scheme: dark)" srcset="assets/terminal/header-terminal-mobile-dark.svg">
  <source media="(max-width: 1011px) and (prefers-color-scheme: light)" srcset="assets/terminal/header-terminal-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/terminal/header-terminal-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/terminal/header-terminal-light.svg">
  <img src="assets/terminal/header-terminal-dark.svg" width="100%" alt="Terminal-style header: ASCII portrait of Omar Soubaibi generated from his photograph, next to a summary. Role: AI &amp; Data Engineer. Location: Casablanca, Morocco. Education: EMSI Casablanca and Université Côte d’Azur. Building MAINTiDOC, STOKORA and Selia. Seeking a PFE internship in 2027.">
</picture>

## Omar Soubaibi · AI & Data Engineer

**Building intelligent, secure and reliable systems.** Data pipelines that recover from failure, and retrieval and agent systems that respect who may see what.
Final-year engineering student in AI & Big Data · **looking for a 2027 end-of-studies internship (PFE) in AI & Data Engineering** · Casablanca, Morocco.

[![Portfolio](https://img.shields.io/badge/Portfolio-omar--soubaibi-30363d?style=flat-square&logo=cloudflare&logoColor=white)](https://omar-soubaibi-portfolio.soubaibiomar7.workers.dev/)
[![CV](https://img.shields.io/badge/CV-PDF%20(FR)-30363d?style=flat-square&logo=readdotcv&logoColor=white)](https://omar-soubaibi-portfolio.soubaibiomar7.workers.dev/cv/Soubaibi-Omar-CV.pdf)
[![Email](https://img.shields.io/badge/Email-soubaibiomar7%40gmail.com-30363d?style=flat-square&logo=gmail&logoColor=white)](mailto:soubaibiomar7@gmail.com)
<!-- [![LinkedIn](https://img.shields.io/badge/LinkedIn-Omar%20Soubaibi-30363d?style=flat-square)](LINKEDIN_URL) -->

---

### About me

I’m in the final year of the engineering cycle in **Artificial Intelligence & Big Data at EMSI Casablanca** (since 2022), and a student in the **Master in Applied Artificial Intelligence (IA2) at Université Côte d’Azur** (since 2026). In 2026 I interned at **Djin Agency**, building Wakala, a web and mobile car-choice platform with a recommendation engine and a multilingual chatbot. In 2025 I interned at **AtlantaSanad Assurance**, building an auto insurance pricing application in Oracle APEX.

My work sits where data engineering meets applied AI: getting operational data into a reliable shape, then building retrieval and agent systems on top of it that cite their sources and stay inside access rules. Security and architecture are how I build, not a separate topic: tenant isolation, least privilege, written decisions, and tests that try to break the system.

---

### How I work as an engineer

| Competency | Engineering approach | Where it shows |
|---|---|---|
| **AI engineering** | Local models when data is sensitive; measure on real documents before tuning; abstain when the evidence is missing | MAINTiDOC: local Qwen via Ollama, end-to-end benchmark on a real manual |
| **RAG engineering** | Separate text and image embeddings, permission-filtered retrieval, answers tied to the page and element of the source | MAINTiDOC: BGE + CLIP in Qdrant, citation re-read checks |
| **Agentic AI** | Agents act through a tool gateway with explicit permissions; writes need human approval and are idempotent | MAINTiDOC maintenance tools, Selia agent roles |
| **Data engineering** | Change data capture instead of exports; durable receipts so replays do not duplicate; layered lakehouse | STOKORA: Debezium → Kafka → Spark → Delta |
| **Distributed systems** | Assume crashes: test the failure between two commits, not only the happy path | STOKORA crash-after-commit and replay tests |
| **Software architecture** | Clear service boundaries and short ADRs that record the rejected alternative | Six ADRs in STOKORA, five services in MAINTiDOC |
| **Security by design** | Threat model first, deny by default, tenant scope on every query, TLS and ACLs between services | Kafka SASL_SSL + ACLs, permission checks at retrieval boundaries |
| **DevSecOps** | Dependency, code, secret and image scanning in CI, SBOM, signed images | Pipeline defined in Selia (not yet green) |
| **Engineering quality** | State maturity honestly: implemented, tested, evaluated, deployed, and what is missing | Explicit PARTIAL / FAIL / BLOCKED status in STOKORA and the MAINTiDOC reports |

---

### Experience

**Djin Agency** · Development & AI intern · Casablanca · Jul – Sep 2026
Full-stack development of **Wakala**, a web and mobile car-choice platform for the Moroccan market: vehicle data collection, a hybrid recommendation engine, a chatbot in French, Arabic, Darija and English, and a verified vehicle catalogue.
*FastAPI, React/TypeScript, Expo, PostgreSQL, Neo4j, Qdrant, LLM via OpenRouter · private code*

**AtlantaSanad Assurance** · Development intern · Casablanca · Jul 2025
Oracle data modelling and an auto insurance pricing application in **Oracle APEX**: packs, guarantees, rates and business validations.
*Oracle Database, PL/SQL, Oracle APEX*

---

### Currently building

| Project | What it is | Status |
|---|---|---|
| **MAINTiDOC** | Secure multimodal RAG maintenance assistant | Local academic demonstrator; generation acceptance not passed yet; private repository |
| **STOKORA** | Data foundation for sales forecasting and stock replenishment (academic, team of two) | Secured CDC lakehouse implemented and accepted on synthetic data; learned model, alerts and orchestration still to come |
| **Selia** | Tenant-aware sales platform with permissioned AI agents | Implemented on a review branch; CI and evaluation not yet passing |
<!-- CloudGate AI: unpublished until evidence exists or the owner approves an 'ongoing design project' entry.
| **CloudGate AI** | Academic project on identity and access management for a banking context, with AI-supported access recommendations | Ongoing design and development; nothing published yet |
-->

---

### Selected engineering projects

#### STOKORA — change data to forecasts
[Repository](https://github.com/soubaibiomar/Stokora)

- **Problem:** forecasting needs a reliable copy of operational sales data; exports that rerun after a crash duplicate or lose changes, and tenants must stay isolated.
- **Engineering approach:** PostgreSQL → Debezium Kafka Connect → Kafka → Spark → Delta Bronze/Silver/Gold, as four services on a private Docker network. Six ADRs cover the lambda layout, Delta, PostgreSQL, MLlib, approval and isolation.
- **Implemented:** secured CDC; batch import with provenance and replay; a streaming Bronze ledger with one durable receipt per Kafka position (payload SHA-256); Great Expectations checks and reconciliation in Silver; tenant-scoped, versioned Gold; leakage-checked forecast features and baseline forecasts.
- **My contribution:** academic project for a team of two, designed with a colleague; all commits in the public repository are mine.
- **Security and reliability:** Kafka SASL_SSL with per-topic and per-group ACLs, SCRAM over TLS for PostgreSQL, client certificates on the Connect API, no host ports; the consumer fails closed when Kafka is down.
- **Validation:** steps 01–07 passed the project’s acceptance gate on seeded synthetic data: connector and broker outages, crash after a Delta commit with replay, malformed-event quarantine, denied cross-tenant access, feature-leakage check. Run locally in the Spark container; no CI yet.
- **Target, not built yet:** learned forecasting model, stock-out alerts, human validation of orders, Airflow, MLflow, Grafana, and validation on real sales data.

#### MAINTiDOC — answers from authorized sources
*Private repository · case study on the [portfolio](https://omar-soubaibi-portfolio.soubaibiomar7.workers.dev/#projects)*

- **Problem:** maintenance manuals mix text, scans and diagrams, and access to them is restricted; a generic chatbot can leak content or answer without a source.
- **Engineering approach:** gateway, document, RAG, agent and maintenance services. OCR ingestion (Tesseract, French and English) into PostgreSQL and MinIO, BGE text and CLIP image embeddings in Qdrant, local Qwen via Ollama, LangGraph orchestration.
- **Implementation:** ten documented steps from requirements and threat model to security governance, built with AI coding agents under my direction and review.
- **Security and reliability:** permission checks at document, vector, file and tool boundaries; vectors stay inactive until the source is re-authorized; retrieved content treated as untrusted input; maintenance tickets need human approval and are idempotent.
- **Evaluation:** end-to-end benchmark on a real 9-page French manual, 13 scenarios: 1 correct and 1 partial answer, 5 appropriate abstentions or clarifications, 2 clarifications caused by how the test document was registered, and 4 abstentions where an answer was expected. No unsupported claim was published; index integrity checks found no duplicates and no access-list mismatches.
- **Trade-off:** local models keep manuals on-premises at the cost of latency and recall; abstaining rather than guessing currently makes the assistant too cautious on some questions.
- **Maturity:** local academic demonstrator · text and image retrieval, local inference and citations work · generation acceptance not passed · large-document indexing needs a reliability fix · cross-tenant and document-injection tests still to run · no audio ingestion, speech recognition or voice conversation implemented (voice designed only).

#### Selia — agents behind permissioned tools
[Repository (review branch)](https://github.com/soubaibiomar/Sales-agent/tree/fix/group-a-p0-remediation)

- **Problem:** an AI sales assistant must not change prices, approve discounts or read another tenant’s data on its own.
- **Engineering approach:** FastAPI domain services for CRM, pricing, quotes, orders and inventory; agents reach them only through a tool gateway; local models through Ollama.
- **My contribution:** platform design, backend foundations, model gateway, retrieval service and n8n workflows, built with AI coding agents under my review.
- **Security and reliability:** tenant- and ACL-filtered retrieval; embeddings fail closed when the model is unavailable; CI defines pip-audit, Bandit, Gitleaks, Trivy, an SBOM and Cosign signing.
- **Validation:** test suites for security, agents, contracts and workflows exist; the latest CI runs did not pass and retrieval is not yet evaluated.
- **Maturity:** implemented on a review branch, not yet merged.

#### Kart Clash — neural networks learning to drive
[Live demo](https://soubaibiomar.github.io/Kart-clash/) · [Repository](https://github.com/soubaibiomar/Kart-clash)

- **What it is:** a browser 3D kart game (Three.js) with a track editor and an academy where neural networks learn to drive from border sensors.
- **Implementation:** physics, sensors and collisions in JavaScript; a local Python training server runs network evaluation, selection and mutation on CUDA.
- **Validation:** 65 test files in the repository; GitHub Pages deployment succeeded.
- **Maturity:** live game and editor; training only in a local install; no online multiplayer.

#### Other work
- **Nexora** *(team project with Yassine Baizi)* · [Repository](https://github.com/soubaibiomar/Nexora): expert discovery on a Neo4j knowledge graph with FastAPI, React and scikit-learn. My public commit covers the interface refresh and Docker security fixes. Academic prototype; CI currently fails.
- **Adaptive Call Center Intelligence**: my adaptation of the open-source [Call-Center-Intelligence-System](https://github.com/ANI-IN/Call-Center-Intelligence-System) by its original author (transcription, summaries, weighted QA scoring, sensitive-data masking). Extensions in progress; not my original work.

---

### Technical stack

Only tools used in the projects above, my internships or my coursework.

**AI, LLMs and RAG**
![Python](https://img.shields.io/badge/Python-30363d?style=flat-square&logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-30363d?style=flat-square&logo=scikitlearn&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-30363d?style=flat-square&logo=ollama&logoColor=white)
![Qwen](https://img.shields.io/badge/Qwen-30363d?style=flat-square)
![LangGraph](https://img.shields.io/badge/LangGraph-30363d?style=flat-square&logo=langgraph&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-30363d?style=flat-square&logo=langchain&logoColor=white)
![Qdrant](https://img.shields.io/badge/Qdrant-30363d?style=flat-square&logo=qdrant&logoColor=white)
![faster-whisper](https://img.shields.io/badge/faster--whisper-30363d?style=flat-square)
![OpenRouter](https://img.shields.io/badge/OpenRouter-30363d?style=flat-square&logo=openrouter&logoColor=white)

**Data engineering and analytics**
![Apache Kafka](https://img.shields.io/badge/Apache%20Kafka-30363d?style=flat-square&logo=apachekafka&logoColor=white)
![Apache Spark](https://img.shields.io/badge/Apache%20Spark-30363d?style=flat-square&logo=apachespark&logoColor=white)
![Delta Lake](https://img.shields.io/badge/Delta%20Lake-30363d?style=flat-square)
![Debezium](https://img.shields.io/badge/Debezium-30363d?style=flat-square)
![pandas](https://img.shields.io/badge/pandas-30363d?style=flat-square&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-30363d?style=flat-square&logo=numpy&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-30363d?style=flat-square)

**Databases and storage**
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-30363d?style=flat-square&logo=postgresql&logoColor=white)
![Oracle](https://img.shields.io/badge/Oracle%20%C2%B7%20PL%2FSQL%20%C2%B7%20APEX-30363d?style=flat-square)
![Neo4j](https://img.shields.io/badge/Neo4j-30363d?style=flat-square&logo=neo4j&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-30363d?style=flat-square&logo=redis&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-30363d?style=flat-square&logo=mysql&logoColor=white)
![MinIO](https://img.shields.io/badge/MinIO-30363d?style=flat-square&logo=minio&logoColor=white)

**Backend**
![FastAPI](https://img.shields.io/badge/FastAPI-30363d?style=flat-square&logo=fastapi&logoColor=white)
![Django](https://img.shields.io/badge/Django-30363d?style=flat-square&logo=django&logoColor=white)
![Celery](https://img.shields.io/badge/Celery-30363d?style=flat-square&logo=celery&logoColor=white)
![Java](https://img.shields.io/badge/Java-30363d?style=flat-square&logo=openjdk&logoColor=white)
![Jakarta EE](https://img.shields.io/badge/Jakarta%20EE-30363d?style=flat-square)
![Maven](https://img.shields.io/badge/Maven-30363d?style=flat-square&logo=apachemaven&logoColor=white)

**Frontend and mobile**
![React](https://img.shields.io/badge/React-30363d?style=flat-square&logo=react&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-30363d?style=flat-square&logo=typescript&logoColor=white)
![Expo](https://img.shields.io/badge/Expo-30363d?style=flat-square&logo=expo&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-30363d?style=flat-square&logo=javascript&logoColor=white)
![Three.js](https://img.shields.io/badge/Three.js-30363d?style=flat-square&logo=threedotjs&logoColor=white)
![Vite](https://img.shields.io/badge/Vite-30363d?style=flat-square&logo=vite&logoColor=white)

**Cloud and DevOps**
![Docker](https://img.shields.io/badge/Docker-30363d?style=flat-square&logo=docker&logoColor=white)
![Nginx](https://img.shields.io/badge/Nginx-30363d?style=flat-square&logo=nginx&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-30363d?style=flat-square&logo=githubactions&logoColor=white)
![Git](https://img.shields.io/badge/Git-30363d?style=flat-square&logo=git&logoColor=white)
![Cloudflare Workers](https://img.shields.io/badge/Cloudflare%20Workers-30363d?style=flat-square&logo=cloudflareworkers&logoColor=white)

**Security tooling** *(configured in CI pipelines)*
![Gitleaks](https://img.shields.io/badge/Gitleaks-30363d?style=flat-square)
![Trivy](https://img.shields.io/badge/Trivy-30363d?style=flat-square&logo=trivy&logoColor=white)
![Bandit](https://img.shields.io/badge/Bandit-30363d?style=flat-square)
![pip-audit](https://img.shields.io/badge/pip--audit-30363d?style=flat-square)
![Cosign](https://img.shields.io/badge/Cosign-30363d?style=flat-square)
![detect-secrets](https://img.shields.io/badge/detect--secrets-30363d?style=flat-square)

**Testing**
![Pytest](https://img.shields.io/badge/Pytest-30363d?style=flat-square&logo=pytest&logoColor=white)

---

### Engineering practices

- **Architecture:** a short ADR for every decision that would be expensive to reverse, including the option I rejected.
- **Security:** threat model before code; deny by default; tenant scope enforced in queries, not only in the interface.
- **Testing:** failure paths first, such as crashes between commits, expired credentials, cross-tenant reads and unauthorized tools.
- **Evaluation:** fixed labelled benchmarks and real documents before tuning; synthetic results are reported as synthetic.
- **Reliability:** idempotent writes, durable receipts, fail-closed defaults when a dependency is missing.
- **Documentation:** project write-ups state what is implemented, what is tested, and what is still missing.

---

### Education

**École Marocaine des Sciences de l’Ingénieur (EMSI)**, Casablanca · Engineering cycle, Artificial Intelligence & Big Data · 2022 – present
**Université Côte d’Azur**, France · Master in Applied Artificial Intelligence (IA2) · 2026 – present

**Languages:** Arabic (native) · French (fluent) · English (fluent) · Italian (beginner)

---

<details>
<summary><b>GitHub statistics</b> (public repositories only; activity, not a measure of engineering quality)</summary>
<br>

<img src="https://github-readme-stats.vercel.app/api?username=soubaibiomar&show_icons=true&hide_border=true&bg_color=00000000&title_color=7ee787&icon_color=79c0ff&text_color=8b949e" height="165" alt="GitHub statistics for soubaibiomar">

<img src="https://streak-stats.demolab.com/?user=soubaibiomar&hide_border=true&background=00000000&ring=7ee787&fire=e3b341&currStreakLabel=7ee787&sideLabels=8b949e&dates=8b949e&currStreakNum=8b949e&sideNums=8b949e" alt="Contribution streak on public repositories">

</details>

---

### Contact

Looking for a **2027 end-of-studies internship (PFE) in AI & Data Engineering**. The quickest way to reach me is by email: **soubaibiomar7@gmail.com** · [Portfolio](https://omar-soubaibi-portfolio.soubaibiomar7.workers.dev/) · [CV](https://omar-soubaibi-portfolio.soubaibiomar7.workers.dev/cv/Soubaibi-Omar-CV.pdf)
