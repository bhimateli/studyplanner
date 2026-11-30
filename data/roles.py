"""
Role & level curriculum definitions.

Each role maps to an ordered list of levels. Each level has:
  - name: display name
  - weeks_hint: suggested minimum weeks to cover this level's core topics well
  - topics: ordered list of topic strings (studied roughly in this order)
  - focus: one-line summary of what interviewers probe for at this level
"""

ROLES = {
    "QA Automation Engineer": {
        "icon": "🧪",
        "levels": {
            "Junior": {
                "weeks_hint": 4,
                "focus": "Can write and maintain automated tests for well-defined features with guidance.",
                "topics": [
                    "Manual testing fundamentals (STLC, test case design, bug lifecycle)",
                    "Programming fundamentals (Java or Python: OOP, collections, exceptions)",
                    "Selenium WebDriver basics (locators, waits, browser actions)",
                    "Test framework basics (JUnit/TestNG or PyTest)",
                    "Git & version control workflows",
                    "API testing basics (Postman, REST concepts, status codes)",
                    "Basic SQL for test data validation",
                    "Writing clear bug reports & test documentation",
                ],
            },
            "Mid-level / SDET": {
                "weeks_hint": 5,
                "focus": "Builds and extends automation frameworks; automates APIs and integrates with CI.",
                "topics": [
                    "Page Object Model & hybrid framework design",
                    "API automation (RestAssured / Python requests, Newman)",
                    "BDD with Cucumber/Behave (Gherkin)",
                    "CI integration for test suites (triggering, reporting)",
                    "Mobile test automation basics (Appium)",
                    "Performance testing basics (JMeter)",
                    "Data-driven & keyword-driven testing",
                    "Design patterns for automation (Factory, Singleton, Builder)",
                    "Database/backend validation in automated tests",
                ],
            },
            "Senior": {
                "weeks_hint": 6,
                "focus": "Owns test architecture for a product area; drives strategy, not just scripts.",
                "topics": [
                    "Scalable framework architecture & parallel execution",
                    "Selenium Grid / cloud grids (BrowserStack, Sauce Labs)",
                    "Advanced CI/CD pipelines for automated test execution",
                    "Containerized test execution (Docker for test infra)",
                    "Performance & load testing deep dive (JMeter/Gatling/k6)",
                    "Security testing basics (OWASP Top 10, ZAP)",
                    "Microservices testing & contract testing (Pact)",
                    "Risk-based test strategy & planning",
                    "Reporting/observability (Allure, ExtentReports, dashboards)",
                    "Code reviews & mentoring automation engineers",
                ],
            },
            "Lead": {
                "weeks_hint": 5,
                "focus": "Aligns QA strategy across teams; balances speed, quality, cost, and risk.",
                "topics": [
                    "Test automation strategy across multiple teams/products",
                    "Tool evaluation & framework selection criteria",
                    "Shift-left testing & quality engineering culture",
                    "Quality metrics & dashboards (DORA, defect density, escape rate)",
                    "Stakeholder & cross-functional communication",
                    "Resourcing, budgeting, and vendor management for QA",
                    "Release readiness & risk sign-off decisions",
                    "Coaching leads/seniors and growing a QA org",
                ],
            },
            "Architect": {
                "weeks_hint": 6,
                "focus": "Designs enterprise-wide test platforms; sets standards and technical direction.",
                "topics": [
                    "Enterprise test automation architecture (multi-team, multi-platform)",
                    "Test infrastructure as code & self-service testing platforms",
                    "AI/ML in test automation (self-healing locators, visual testing, smart test selection)",
                    "Distributed/scalable test execution at scale",
                    "Governance: org-wide standards & best practices",
                    "GitOps-integrated enterprise CI/CD for QA platforms",
                    "Cost optimization for cloud-based test infrastructure",
                    "Architecture reviews, vendor evaluation, technical leadership",
                ],
            },
        },
    },
    "Java Developer": {
        "icon": "☕",
        "levels": {
            "Junior": {
                "weeks_hint": 4,
                "focus": "Writes correct, idiomatic Java for well-scoped tasks.",
                "topics": [
                    "Core Java (OOP, collections, generics, exception handling)",
                    "Basic multithreading (Thread, Runnable, synchronized)",
                    "Build tools (Maven/Gradle) & project structure",
                    "JDBC basics & simple persistence",
                    "Git workflows",
                    "Intro to Spring Boot (controllers, beans, dependency injection)",
                    "Unit testing with JUnit",
                ],
            },
            "Mid-level": {
                "weeks_hint": 5,
                "focus": "Builds production services end-to-end using the Spring ecosystem.",
                "topics": [
                    "Spring Boot / Spring MVC in depth",
                    "Spring Data JPA & Hibernate",
                    "REST API design & versioning",
                    "Design patterns (Strategy, Factory, Observer, Decorator)",
                    "Microservices fundamentals",
                    "Unit & integration testing (JUnit 5, Mockito, Testcontainers)",
                    "Concurrency (ExecutorService, CompletableFuture)",
                    "Messaging basics (Kafka/RabbitMQ)",
                ],
            },
            "Senior": {
                "weeks_hint": 6,
                "focus": "Designs distributed systems; reasons about trade-offs, performance, and failure modes.",
                "topics": [
                    "System design fundamentals (scalability, availability, consistency)",
                    "Microservices architecture (service discovery, API gateway, circuit breaker)",
                    "Distributed systems concepts (CAP theorem, consensus, idempotency)",
                    "JVM internals & performance tuning (GC, heap, profiling)",
                    "Security (OAuth2, JWT, Spring Security)",
                    "Advanced concurrency & reactive programming (WebFlux)",
                    "Event-driven architecture & streaming",
                    "Observability (metrics, distributed tracing, structured logging)",
                ],
            },
        },
    },
    "Python Developer": {
        "icon": "🐍",
        "levels": {
            "Junior": {
                "weeks_hint": 4,
                "focus": "Writes clean, correct Python scripts and small modules.",
                "topics": [
                    "Python fundamentals (data structures, OOP, comprehensions)",
                    "Virtual environments & pip/poetry",
                    "File I/O & basic scripting",
                    "Unit testing (unittest/pytest)",
                    "Git workflows",
                    "Working with JSON/CSV & basic data handling",
                ],
            },
            "Mid-level": {
                "weeks_hint": 5,
                "focus": "Ships web services/APIs and understands the libraries behind them.",
                "topics": [
                    "Web frameworks (Django / Flask / FastAPI)",
                    "REST API design & serialization (Pydantic, DRF serializers)",
                    "ORMs (SQLAlchemy / Django ORM)",
                    "Async programming (asyncio, async/await)",
                    "Testing & mocking (pytest fixtures, unittest.mock)",
                    "Packaging & dependency management",
                    "Task queues (Celery, RQ)",
                    "Design patterns in Python",
                ],
            },
            "Senior": {
                "weeks_hint": 6,
                "focus": "Designs scalable Python systems and diagnoses deep performance issues.",
                "topics": [
                    "System design fundamentals",
                    "Microservices with Python (service boundaries, contracts)",
                    "Performance optimization (profiling, GIL, multiprocessing)",
                    "Distributed systems concepts",
                    "Security best practices (secrets, input validation, auth)",
                    "Event-driven architectures (Kafka, SNS/SQS)",
                    "Scalability patterns & caching strategies",
                    "Observability & architecture decision records",
                ],
            },
        },
    },
    "Data Scientist": {
        "icon": "📊",
        "levels": {
            "Junior": {
                "weeks_hint": 5,
                "focus": "Can explore data, build baseline models, and communicate simple findings.",
                "topics": [
                    "Statistics fundamentals (distributions, hypothesis testing, p-values)",
                    "Python for data science (NumPy, Pandas)",
                    "Data visualization (Matplotlib/Seaborn)",
                    "SQL fundamentals for analysis",
                    "Basic ML algorithms (linear/logistic regression, decision trees, kNN)",
                    "Data cleaning & EDA workflows",
                    "Jupyter-based iterative workflows",
                ],
            },
            "Mid-level": {
                "weeks_hint": 5,
                "focus": "Builds validated, production-aware models and designs experiments.",
                "topics": [
                    "Feature engineering & selection",
                    "Model evaluation & validation (cross-validation, metrics, calibration)",
                    "Ensemble methods & boosting (Random Forest, XGBoost/LightGBM)",
                    "ML pipelines (scikit-learn Pipeline, feature stores basics)",
                    "Intro to deep learning (NNs, backprop, PyTorch/TensorFlow basics)",
                    "A/B testing & experiment design",
                    "Data storytelling & stakeholder communication",
                ],
            },
            "Senior": {
                "weeks_hint": 6,
                "focus": "Owns ML systems end-to-end, including deployment, monitoring, and responsible AI.",
                "topics": [
                    "MLOps (model deployment, CI/CD for models, monitoring, retraining)",
                    "Deep learning architectures (CNN/RNN/Transformers)",
                    "Big data tooling (Spark, distributed training)",
                    "Model serving at scale & feature stores",
                    "Responsible AI: bias, fairness, interpretability (SHAP/LIME)",
                    "System design for ML systems",
                    "Leading cross-functional analytics initiatives",
                ],
            },
        },
    },
    "DevOps Engineer": {
        "icon": "⚙️",
        "levels": {
            "Junior": {
                "weeks_hint": 4,
                "focus": "Operates existing pipelines and infrastructure with supervision.",
                "topics": [
                    "Linux fundamentals & shell scripting",
                    "Git workflows & branching strategies",
                    "Basic networking (DNS, TCP/IP, load balancing concepts)",
                    "Intro to CI/CD concepts",
                    "Docker basics (images, containers, Dockerfile)",
                    "Cloud fundamentals (AWS/Azure/GCP core services)",
                    "Monitoring basics (logs, metrics, alerts)",
                ],
            },
            "Mid-level": {
                "weeks_hint": 5,
                "focus": "Designs and maintains CI/CD pipelines and container platforms independently.",
                "topics": [
                    "CI/CD pipeline design (Jenkins/GitHub Actions/GitLab CI)",
                    "Docker deep dive (multi-stage builds, networking, volumes)",
                    "Kubernetes fundamentals",
                    "Infrastructure as Code (Terraform/Ansible)",
                    "Configuration management",
                    "Logging & monitoring stacks (ELK, Prometheus/Grafana)",
                    "Cloud services deep dive (compute, storage, IAM, networking)",
                ],
            },
            "Senior": {
                "weeks_hint": 6,
                "focus": "Builds reliable platforms at scale and owns production reliability.",
                "topics": [
                    "Kubernetes at scale (Helm, Operators, service mesh/Istio)",
                    "Advanced IaC & GitOps (ArgoCD/Flux)",
                    "SRE practices (SLO/SLI, error budgets, incident response)",
                    "DevSecOps & secrets management (Vault, policy-as-code)",
                    "Multi-cloud/hybrid architecture",
                    "Cost optimization (FinOps)",
                    "On-call practices & postmortems",
                    "Platform engineering & developer experience",
                ],
            },
        },
    },
    "Scrum Master": {
        "icon": "🧭",
        "levels": {
            "Associate": {
                "weeks_hint": 3,
                "focus": "Facilitates core Scrum events and supports one team well.",
                "topics": [
                    "Scrum fundamentals (roles, events, artifacts)",
                    "Agile Manifesto & principles vs. other frameworks (Kanban, XP)",
                    "Facilitation skills & effective meetings",
                    "Backlog refinement basics & story slicing",
                    "Core metrics (velocity, burndown/burnup)",
                    "Conflict resolution & team dynamics basics",
                    "Tooling (Jira/Confluence/Azure DevOps)",
                ],
            },
            "Senior / Agile Coach": {
                "weeks_hint": 4,
                "focus": "Coaches multiple teams and drives organizational agility.",
                "topics": [
                    "Scaling agile (SAFe, LeSS, Scrum@Scale)",
                    "Coaching & mentoring Scrum Masters and teams",
                    "Organizational change management",
                    "Advanced flow metrics (cumulative flow, cycle time, WIP limits)",
                    "Stakeholder & executive management",
                    "Servant leadership & psychological safety",
                    "Cross-team dependency management & Agile transformation",
                ],
            },
        },
    },
    "Product Manager": {
        "icon": "🧩",
        "levels": {
            "Associate": {
                "weeks_hint": 4,
                "focus": "Owns a feature area; executes with guidance from senior PMs.",
                "topics": [
                    "Product lifecycle fundamentals",
                    "User research basics (interviews, surveys, personas)",
                    "Writing user stories & PRDs",
                    "Prioritization frameworks (RICE, MoSCoW, Kano)",
                    "Core metrics (AARRR funnel, OKRs)",
                    "Roadmapping basics",
                    "Agile/Scrum collaboration from a PM's seat",
                ],
            },
            "Senior": {
                "weeks_hint": 5,
                "focus": "Owns product strategy and drives measurable business outcomes.",
                "topics": [
                    "Product strategy & vision setting",
                    "Market & competitive analysis",
                    "Advanced prioritization & trade-off decisions",
                    "Go-to-market strategy",
                    "Pricing & monetization models",
                    "Data-driven decision making (experimentation, A/B testing)",
                    "Cross-functional & executive leadership",
                    "Platform/ecosystem strategy",
                ],
            },
        },
    },
}

ROLE_NAMES = list(ROLES.keys())


def get_levels(role: str):
    return list(ROLES[role]["levels"].keys())


def get_level_data(role: str, level: str):
    return ROLES[role]["levels"][level]
