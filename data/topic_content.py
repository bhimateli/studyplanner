"""
Short study notes per topic, at two depths: "basic" (plain-language, what it is and why it
matters) and "moderate" (one level deeper - how it's actually applied/the nuance that trips
people up). Keyed by the exact topic string used in data/roles.py and data/common_topics.py.

Coverage: every role and level in data/roles.py, plus every common track every role shares
(Cloud, Kubernetes, CI/CD, Databases, GenAI/LLM/RAG). If a new topic is ever added to roles.py
or common_topics.py without a matching entry here, the Study Plan page just omits the "Topic
notes" section for that one session - it doesn't error.
"""

TOPIC_CONTENT = {
    # ---------------- QA Automation Engineer: Junior ----------------
    "Manual testing fundamentals (STLC, test case design, bug lifecycle)": {
        "basic": "The Software Testing Life Cycle (STLC) is the sequence of phases a tester follows - "
                 "analyzing requirements, planning, designing test cases, executing them, and reporting bugs. "
                 "A bug lifecycle tracks a defect's status from 'New' through 'Fixed' to 'Closed.'",
        "moderate": "Good test case design means deriving cases from requirements using techniques like "
                    "equivalence partitioning and boundary value analysis, not just guessing inputs. A clean bug "
                    "report includes steps to reproduce, expected vs. actual result, and severity/priority - "
                    "vague reports ('it's broken') slow down the whole team.",
    },
    "Programming fundamentals (Java or Python: OOP, collections, exceptions)": {
        "basic": "Automation code is still code: you need classes/objects (OOP), ways to store groups of data "
                 "(lists, maps/dictionaries - 'collections'), and a way to handle errors gracefully "
                 "(try/catch or try/except - 'exceptions') instead of letting the whole test crash.",
        "moderate": "In frameworks, OOP shows up constantly (Page Objects are classes), collections hold test "
                    "data and locators, and deliberate exception handling (e.g., catching a "
                    "`NoSuchElementException` to produce a clear failure message) is what separates a readable "
                    "test failure from a cryptic stack trace.",
    },
    "Selenium WebDriver basics (locators, waits, browser actions)": {
        "basic": "WebDriver is the API that lets code control a real browser. Locators (ID, CSS selector, "
                 "XPath) tell it which element to interact with; waits tell it how long to be patient before "
                 "giving up; actions are things like click, type, and read text.",
        "moderate": "Locator choice affects test stability - prefer stable attributes (`id`, `data-testid`) over "
                    "brittle generated CSS/XPath. Explicit waits (`WebDriverWait` + `ExpectedConditions`) should "
                    "replace hard-coded `sleep()` calls, which are the single most common cause of both flaky and "
                    "needlessly slow suites.",
    },
    "Test framework basics (JUnit/TestNG or PyTest)": {
        "basic": "A test framework is the tool that actually runs your tests, reports pass/fail, and gives you "
                 "annotations like `@Test` or `@BeforeEach` to structure setup and teardown.",
        "moderate": "TestNG/PyTest add things JUnit's basic form doesn't always: data-driven tests "
                    "(parametrization), grouping/tagging tests, and controlling execution order or parallelism - "
                    "features you'll lean on heavily once a framework grows past a handful of tests.",
    },
    "Git & version control workflows": {
        "basic": "Git tracks changes to your code over time and lets multiple people work on the same codebase "
                 "without overwriting each other. Commits, branches, and pull requests are the core vocabulary.",
        "moderate": "In a test automation repo specifically, a clean branching habit (short-lived feature "
                    "branches, small focused commits) matters because test code gets reviewed just like app "
                    "code - a 2,000-line PR adding 50 unrelated tests is nearly unreviewable.",
    },
    "API testing basics (Postman, REST concepts, status codes)": {
        "basic": "Before automating API tests in code, Postman lets you manually send HTTP requests (GET, POST, "
                 "etc.) and inspect responses. Status codes (200, 404, 500...) tell you broadly what happened.",
        "moderate": "Learn to read the *whole* response, not just the status code - headers, body structure, and "
                    "timing all matter. Postman collections can be exported and run via Newman in CI, which is "
                    "often how a team's very first automated API checks get into a pipeline.",
    },
    "Basic SQL for test data validation": {
        "basic": "SQL lets you query a database directly to check that an action in the app (like placing an "
                 "order) actually produced the right data underneath, not just the right screen.",
        "moderate": "`SELECT` with `WHERE`/`JOIN` covers most validation needs - confirm a row exists, confirm a "
                    "foreign key links correctly, confirm a status field updated. Be careful about querying "
                    "production-like data: tests should set up and clean up their own rows, not assume specific "
                    "existing data will always be there.",
    },
    "Writing clear bug reports & test documentation": {
        "basic": "A good bug report lets anyone reproduce the problem without asking you follow-up questions: "
                 "clear steps, expected result, actual result, environment, and severity.",
        "moderate": "Documentation habits (test plans, traceability from requirement to test case) matter more "
                    "as a team scales - they're what lets someone else pick up your test coverage after you move "
                    "to a different project, and what an auditor/compliance reviewer looks for in regulated "
                    "industries.",
    },

    # ---------------- QA Automation Engineer: Mid-level / SDET ----------------
    "Page Object Model & hybrid framework design": {
        "basic": "Page Object Model (POM) means each page/screen of the app gets its own class holding that "
                 "page's locators and actions, so tests call readable methods like `loginPage.login(user, pw)` "
                 "instead of repeating raw Selenium calls everywhere.",
        "moderate": "A 'hybrid' framework layers POM with data-driven and keyword-driven pieces: page objects "
                    "stay dumb (no assertions), the test layer owns assertions, and a utilities layer handles "
                    "config/reporting - this separation is what keeps a 1,000-test suite maintainable instead of "
                    "becoming unmanageable copy-paste.",
    },
    "API automation (RestAssured / Python requests, Newman)": {
        "basic": "These are the tools you use to send and verify API calls from actual test code instead of "
                 "manually in Postman - RestAssured for Java, `requests` for Python, and Newman to run Postman "
                 "collections headlessly in CI.",
        "moderate": "RestAssured's given/when/then syntax and `requests` + `pytest` fixtures both let you build "
                    "reusable API clients; the real skill is structuring request-building and response-validation "
                    "so adding a new endpoint test takes minutes, not an afternoon of boilerplate.",
    },
    "BDD with Cucumber/Behave (Gherkin)": {
        "basic": "Gherkin's Given/When/Then syntax lets you write test scenarios in near-plain English, which "
                 "Cucumber (Java) or Behave (Python) then maps to actual automation code via 'step definitions.'",
        "moderate": "BDD's real value is collaboration - product/business can read and help write scenarios - not "
                    "just syntax. The common failure mode is step definitions that are just as brittle/UI-coupled "
                    "as plain Selenium code underneath, which defeats the readability benefit; keep steps thin and "
                    "push logic into page objects/helpers.",
    },
    "CI integration for test suites (triggering, reporting)": {
        "basic": "Getting your test suite to run automatically on every code change (not just manually on your "
                 "laptop) via a CI tool like Jenkins or GitHub Actions, with results visible to the whole team.",
        "moderate": "Beyond just triggering, think about what gates what: should a PR be blockable by a flaky "
                    "suite? Usually a fast, reliable 'must-pass' tier blocks merges while a larger nightly "
                    "regression tier reports separately, with failures routed somewhere visible (Slack, a "
                    "dashboard) rather than silently sitting in CI logs nobody checks.",
    },
    "Mobile test automation basics (Appium)": {
        "basic": "Appium extends WebDriver-style automation to mobile apps (iOS/Android), letting you tap, "
                 "swipe, and assert on native app elements using similar locator concepts to web testing.",
        "moderate": "Mobile automation adds real-device-vs-emulator trade-offs, app install/build management, "
                    "and platform-specific locator strategies (accessibility ID is usually the most stable). "
                    "Cloud device farms (BrowserStack App Automate, Sauce Labs) are how most teams get broad "
                    "device/OS coverage without owning a device lab.",
    },
    "Performance testing basics (JMeter)": {
        "basic": "JMeter lets you simulate many virtual users hitting an API or page at once, so you can measure "
                 "response time and error rate under load rather than just checking correctness for one user.",
        "moderate": "The skill isn't just building a JMeter test plan - it's picking a realistic load profile "
                    "(ramp-up pattern, think-time between requests) that resembles real traffic, and knowing "
                    "which metric actually matters for the question you're answering (p95/p99 latency usually "
                    "tells you more than the average).",
    },
    "Data-driven & keyword-driven testing": {
        "basic": "Data-driven testing runs the same test logic repeatedly with different input data (from a CSV/"
                 "Excel/DB). Keyword-driven goes further, letting you describe test steps as plain keywords "
                 "('Click', 'EnterText') that a generic engine interprets.",
        "moderate": "Data-driven testing is usually worth it almost everywhere there's more than 2-3 similar "
                    "input variations. Full keyword-driven frameworks are heavier to build/maintain and mostly "
                    "pay off when non-programmers (manual testers, business analysts) need to author test cases "
                    "themselves.",
    },
    "Design patterns for automation (Factory, Singleton, Builder)": {
        "basic": "These are proven, reusable solutions to common framework-design problems: Factory picks which "
                 "concrete object to create (which browser driver), Singleton ensures only one shared instance "
                 "exists (like a config object), and Builder constructs complex objects step-by-step (like test "
                 "data).",
        "moderate": "Each has a sharp edge worth knowing: Singleton breaks under naive parallel execution unless "
                    "made thread-local; Factory is only worth the indirection once you actually have more than "
                    "one variant to create; Builder shines once a constructor would otherwise need 6+ optional "
                    "parameters.",
    },
    "Database/backend validation in automated tests": {
        "basic": "Beyond checking the UI/API response looks right, this means directly verifying the database "
                 "ended up in the correct state after an action - e.g., confirming a new row was actually "
                 "inserted, not just that the app said 'success.'",
        "moderate": "This catches a class of bugs UI/API assertions alone miss (silent write failures, wrong "
                    "field mapping). Keep DB checks read-only in most cases and isolate the connection/credentials "
                    "used so test automation can't accidentally corrupt shared data.",
    },

    # ---------------- QA Automation Engineer: Senior ----------------
    "Scalable framework architecture & parallel execution": {
        "basic": "As a suite grows into the hundreds or thousands of tests, running them one-by-one gets too "
                 "slow. Scalable architecture means designing the framework so tests can run many at once "
                 "(in parallel) without interfering with each other.",
        "moderate": "This requires test isolation at every layer: independent test data per thread, no shared "
                    "mutable state (including a non-thread-safe Singleton driver), and infrastructure that can "
                    "actually provision multiple browser/execution slots (a grid or containerized runners) to "
                    "execute that parallelism.",
    },
    "Selenium Grid / cloud grids (BrowserStack, Sauce Labs)": {
        "basic": "A Grid lets you run browser tests on many machines/browser combinations at once instead of "
                 "just your local machine - cloud grids (BrowserStack, Sauce Labs) provide this as a hosted "
                 "service with huge device/browser coverage.",
        "moderate": "Running against a cloud grid changes your framework's assumptions: network latency to the "
                    "grid, session timeouts, and cost (you're billed per minute of browser time) all need "
                    "accounting for, and video/log capture from the provider becomes your main debugging tool "
                    "since you can't just watch the browser locally.",
    },
    "Advanced CI/CD pipelines for automated test execution": {
        "basic": "Going beyond 'run tests on every commit' to designing multi-stage pipelines: fast checks on "
                 "every PR, fuller regression nightly, and specific gates before a production deploy.",
        "moderate": "Advanced pipelines also handle test sharding across parallel CI jobs, flaky-test retry "
                    "policies (retry once, but *flag* it, don't silently hide it), and promoting the exact same "
                    "tested artifact through each environment rather than rebuilding at each stage.",
    },
    "Containerized test execution (Docker for test infra)": {
        "basic": "Running your test execution environment (browser + driver + dependencies) inside a Docker "
                 "container gives every test run the same clean, reproducible environment instead of 'works on "
                 "my machine' inconsistency.",
        "moderate": "This also enables easy horizontal scaling (spin up N containers for N parallel shards) and "
                    "makes version upgrades (new browser version, new driver) a controlled image change rather "
                    "than a manual update across every CI agent.",
    },
    "Performance & load testing deep dive (JMeter/Gatling/k6)": {
        "basic": "A deeper look at load/performance testing beyond basic JMeter: comparing tools, understanding "
                 "different load patterns (steady load, spike, soak/endurance), and reading results critically.",
        "moderate": "Gatling and k6 use code-based (Scala/JS) test definitions, often easier to version-control "
                    "and integrate into CI than JMeter's XML. A senior-level skill is choosing the *right* test "
                    "type for the question - a spike test answers a different question than a soak test run for "
                    "hours to find memory leaks.",
    },
    "Security testing basics (OWASP Top 10, ZAP)": {
        "basic": "The OWASP Top 10 lists the most common web application security risks (SQL injection, broken "
                 "auth, etc.). OWASP ZAP is a free tool that can scan an app for some of these automatically.",
        "moderate": "Automated scanning catches the low-hanging fruit but isn't a substitute for a real "
                    "penetration test; a QA engineer's realistic role is usually integrating baseline ZAP scans "
                    "into CI to catch regressions, and writing targeted tests for the app's specific known-risky "
                    "areas (auth, file upload, payment).",
    },
    "Microservices testing & contract testing (Pact)": {
        "basic": "When an app is split into many small services calling each other, testing all of them running "
                 "together gets slow and flaky. Contract testing (Pact) lets each service verify it meets the "
                 "expectations of the services that call it, independently.",
        "moderate": "A consumer defines a 'pact' (expected request/response shape); the provider verifies it can "
                    "satisfy that pact in its own CI pipeline, via a shared Pact Broker. This shrinks the need for "
                    "a large, flaky, fully-integrated end-to-end suite down to a small set of true cross-system "
                    "smoke tests.",
    },
    "Risk-based test strategy & planning": {
        "basic": "Not everything can be tested equally - risk-based strategy means prioritizing test effort "
                 "toward the areas most likely to break and most damaging if they do (e.g., payment flow over a "
                 "rarely-used settings page).",
        "moderate": "In practice this means explicitly scoring features by likelihood-of-defect x impact-of-"
                    "defect, and using that score to decide automation depth, regression frequency, and whether "
                    "manual exploratory testing is worth the time for that area before a release.",
    },
    "Reporting/observability (Allure, ExtentReports, dashboards)": {
        "basic": "Test reporting tools turn raw pass/fail logs into readable reports with screenshots, steps, "
                 "and history - Allure and ExtentReports are common choices for this in Java/Python frameworks.",
        "moderate": "Observability goes further than a single run's report: tracking flake rate and runtime "
                    "trends *over time* in a dashboard is what lets a team catch a suite quietly degrading before "
                    "it becomes an unmanageable crisis.",
    },
    "Code reviews & mentoring automation engineers": {
        "basic": "Reviewing a teammate's test code before it merges, and helping less experienced engineers "
                 "improve - a core senior responsibility beyond just writing your own tests.",
        "moderate": "Good automation code review looks for the same things as app code review (readability, "
                    "duplication, correct abstraction level) plus automation-specific smells: hard-coded waits, "
                    "assertions buried inside page objects, and tests that are flaky-by-design (relying on exact "
                    "timing).",
    },

    # ---------------- QA Automation Engineer: Lead ----------------
    "Test automation strategy across multiple teams/products": {
        "basic": "Deciding how automation should work consistently across several teams - shared standards, "
                 "shared tools - rather than every team reinventing its own approach.",
        "moderate": "The hard part is balancing standardization against each team's real differences (a mobile "
                    "team and a backend-API team shouldn't be forced into identical tooling); the goal is shared "
                    "principles and interoperable reporting, not necessarily one single framework for everyone.",
    },
    "Tool evaluation & framework selection criteria": {
        "basic": "Choosing which automation tools/frameworks a team or org should standardize on, based on "
                 "criteria like learning curve, community support, maintenance cost, and fit to the tech stack.",
        "moderate": "A structured evaluation (a scored matrix against criteria, a short proof-of-concept with "
                    "real app code, not just a vendor demo) avoids both 'shiny new tool' bias and sticking with an "
                    "outdated tool purely out of inertia.",
    },
    "Shift-left testing & quality engineering culture": {
        "basic": "'Shift-left' means catching quality issues earlier in development (requirements review, unit "
                    "tests, code review) rather than only at the end via QA - quality becomes everyone's job, not "
                    "just QA's.",
        "moderate": "In practice this means QA engineers get involved in story refinement and API contract design "
                    "before code is written, developers own more of their own test coverage, and QA shifts toward "
                    "enabling and coaching that culture rather than being the sole gatekeeper at the end.",
    },
    "Quality metrics & dashboards (DORA, defect density, escape rate)": {
        "basic": "Concrete numbers used to track whether quality is actually improving: DORA metrics (deployment "
                 "frequency, change failure rate, etc.), defect density (bugs per feature/line of code), and "
                 "escape rate (bugs that reached production vs. caught earlier).",
        "moderate": "The trap is optimizing a metric instead of the outcome it represents - e.g., chasing "
                    "automation coverage % while coverage sits on low-value tests. Good metrics are tied to a "
                    "decision they inform (a release go/no-go, a hiring case) and reviewed as trends, not single "
                    "snapshots.",
    },
    "Stakeholder & cross-functional communication": {
        "basic": "Explaining quality risk, test status, and trade-offs clearly to people who aren't testers - "
                 "engineering managers, product managers, executives - in language they can act on.",
        "moderate": "This means translating technical detail into business impact ('this bug affects 2% of users "
                    "in the checkout flow' rather than a stack trace), and proactively surfacing risk before it "
                    "becomes a surprise at release time.",
    },
    "Resourcing, budgeting, and vendor management for QA": {
        "basic": "Planning how many QA engineers are needed, managing the budget for tools/cloud testing "
                 "services, and handling relationships with external tool/service vendors.",
        "moderate": "This includes build-vs-buy decisions (build an in-house device farm vs. pay for "
                    "BrowserStack), negotiating licensing at scale, and justifying QA headcount/tooling spend "
                    "against the risk it reduces, in terms finance/leadership will accept.",
    },
    "Release readiness & risk sign-off decisions": {
        "basic": "Deciding whether a release is safe enough to ship given known open issues, test coverage, and "
                 "business pressure - and being accountable for that call.",
        "moderate": "A good sign-off process makes the trade-off explicit and documented (what's known broken, "
                    "what's the blast radius, what's the rollback plan) rather than an informal verbal 'looks "
                    "fine to me,' so the decision is defensible after the fact either way.",
    },
    "Coaching leads/seniors and growing a QA org": {
        "basic": "Helping senior engineers develop into leads themselves, and building the processes/culture "
                 "that let a QA organization scale beyond just adding more individual testers.",
        "moderate": "This is less about any single technique and more about delegation, creating growth paths "
                    "(career ladders specific to QA/SDET roles), and knowing when to let someone make and learn "
                    "from a mistake vs. when to step in.",
    },

    # ---------------- QA Automation Engineer: Architect ----------------
    "Enterprise test automation architecture (multi-team, multi-platform)": {
        "basic": "Designing the overall technical architecture for test automation across an entire "
                 "organization - many teams, many platforms (web, mobile, API, backend) - not just one product.",
        "moderate": "This typically means a shared SDK/framework core that individual teams extend rather than "
                    "fork, standardized reporting/observability across all of them, and execution infrastructure "
                    "that scales horizontally as more teams onboard.",
    },
    "Test infrastructure as code & self-service testing platforms": {
        "basic": "Defining test execution infrastructure (grids, environments, pipelines) in version-controlled "
                 "config rather than manual setup, and building a platform teams can use themselves without "
                 "needing a central team to set everything up for them.",
        "moderate": "'Self-service' is the key distinction from just having good infrastructure - it means "
                    "clear documentation, templates, and onboarding so a new team can plug into the shared "
                    "platform in days, not weeks of back-and-forth with a central platform team.",
    },
    "AI/ML in test automation (self-healing locators, visual testing, smart test selection)": {
        "basic": "Newer AI-assisted techniques in test automation: self-healing locators that auto-adjust when "
                 "the UI changes slightly, AI-based visual comparison that's less brittle than pixel-diffing, and "
                 "smart test selection that predicts which tests are most likely to catch a regression for a "
                 "given code change.",
        "moderate": "The architect-level judgment call is trust and auditability: any AI auto-fix should log what "
                    "it changed for human review, with measured false-positive/negative rates before wide "
                    "rollout - otherwise you risk the suite silently masking real regressions.",
    },
    "Distributed/scalable test execution at scale": {
        "basic": "Running test execution across many machines/containers simultaneously at an organization-wide "
                 "scale (thousands of tests across many teams), not just parallelizing one team's suite.",
        "moderate": "At this scale, the problems shift from 'can it run in parallel' to resource scheduling/"
                    "fairness across teams, cost control, and making sure one team's huge test run doesn't starve "
                    "another's - closer to designing a small internal cloud platform than writing test code.",
    },
    "Governance: org-wide standards & best practices": {
        "basic": "Setting and maintaining the standards (coding conventions, tool choices, quality gates) that "
                 "every team's test automation is expected to follow across the organization.",
        "moderate": "Effective governance balances consistency against team autonomy - too rigid and teams route "
                    "around it, too loose and you lose the benefits of standardization; office hours, clear "
                    "documented rationale, and opt-in pilots tend to work better than top-down mandates alone.",
    },
    "GitOps-integrated enterprise CI/CD for QA platforms": {
        "basic": "Managing the QA platform's own infrastructure and deployments through Git (changes reviewed "
                 "and merged like code) rather than manual changes, integrated with the broader enterprise CI/CD.",
        "moderate": "This means the test platform itself is treated as a product with its own pipeline - "
                    "infrastructure changes go through pull requests and automated validation before rolling out "
                    "to the teams depending on it, reducing the risk of a platform change breaking everyone's "
                    "tests at once.",
    },
    "Cost optimization for cloud-based test infrastructure": {
        "basic": "Managing and reducing the cost of cloud resources used for testing (grids, containers, device "
                 "farms) without sacrificing the coverage/speed teams need.",
        "moderate": "Common levers: scaling execution infrastructure down during off-hours, choosing spot/"
                    "preemptible compute for non-critical runs, right-sizing parallelism against actual queue "
                    "wait time, and negotiating/tiering cloud-grid vendor contracts based on real usage data "
                    "rather than guesswork.",
    },
    "Architecture reviews, vendor evaluation, technical leadership": {
        "basic": "Reviewing proposed technical designs for soundness, formally evaluating new tools/vendors "
                 "before adoption, and providing overall technical direction for the QA engineering org.",
        "moderate": "At this level the job is less about personally writing automation and more about asking "
                    "the right hard questions early (does this design scale to 10x the teams/tests, what's the "
                    "migration cost if we're wrong) before the organization commits significant time to a "
                    "direction.",
    },

    # ---------------- Java Developer: Junior ----------------
    "Core Java (OOP, collections, generics, exception handling)": {
        "basic": "Java programs are built from classes and objects (OOP: encapsulation, inheritance, "
                 "polymorphism). Collections (`List`, `Map`, `Set`) store groups of data. Generics "
                 "(`List<String>`) add type safety at compile time. Exceptions handle errors without crashing "
                 "the program.",
        "moderate": "Know when to use which collection (`ArrayList` vs `LinkedList`, `HashMap` vs `TreeMap`) and "
                    "why - interviewers probe time-complexity trade-offs. Checked vs. unchecked exceptions is a "
                    "classic question: checked exceptions force callers to handle or declare them, unchecked "
                    "(like `RuntimeException`) don't.",
    },
    "Basic multithreading (Thread, Runnable, synchronized)": {
        "basic": "A `Thread` lets code run concurrently with other code. `Runnable` is the preferred way to "
                 "define what a thread does (implement the interface rather than extending `Thread`). "
                 "`synchronized` prevents two threads from corrupting shared data at the same time.",
        "moderate": "Understand race conditions concretely: two threads incrementing a shared counter without "
                    "synchronization can lose updates. `synchronized` blocks are simple but can cause contention "
                    "- know that it's a stepping stone to `java.util.concurrent` tools used at mid/senior level.",
    },
    "Build tools (Maven/Gradle) & project structure": {
        "basic": "Maven/Gradle manage your project's dependencies (external libraries) and define how to "
                 "compile, test, and package your code, using a config file (`pom.xml` for Maven, "
                 "`build.gradle` for Gradle) instead of manual scripts.",
        "moderate": "Know the standard Maven directory layout (`src/main/java`, `src/test/java`) and the basic "
                    "lifecycle phases (compile, test, package). Gradle is more flexible/scriptable (Groovy/"
                    "Kotlin DSL) and generally faster via incremental builds and caching.",
    },
    "JDBC basics & simple persistence": {
        "basic": "JDBC is Java's API for talking to relational databases directly: open a connection, run SQL, "
                 "read results. It's the low-level plumbing that ORMs like Hibernate build on top of.",
        "moderate": "Always use `PreparedStatement`, not string-concatenated SQL - it prevents SQL injection and "
                    "lets the database cache the query plan. Remember to close connections/statements (or use "
                    "try-with-resources) to avoid leaking connections from the pool.",
    },
    "Git workflows": {
        "basic": "Git tracks code changes over time; commits, branches, and pull requests are the core daily "
                 "vocabulary for working on a shared codebase without overwriting teammates' work.",
        "moderate": "A clean habit of small, focused commits and short-lived feature branches (vs. one giant "
                    "branch) makes code review and `git bisect`-style debugging dramatically easier later.",
    },
    "Intro to Spring Boot (controllers, beans, dependency injection)": {
        "basic": "Spring Boot is a framework for building Java web services with minimal boilerplate. "
                 "Controllers handle incoming HTTP requests; beans are objects Spring manages for you; "
                 "dependency injection means Spring hands your classes the objects they need instead of you "
                 "constructing them manually.",
        "moderate": "Understand the point of DI: it decouples a class from how its dependencies are built, "
                    "making unit testing far easier (you can inject a mock). `@Autowired`, `@Component`, "
                    "`@Service`, and `@Repository` are the annotations that wire this together.",
    },
    "Unit testing with JUnit": {
        "basic": "JUnit is the standard framework for writing and running unit tests in Java. `@Test` marks a "
                 "test method; assertions (`assertEquals`, etc.) check expected vs. actual results.",
        "moderate": "Good unit tests are isolated (no real database/network calls - use mocks via Mockito for "
                    "that), fast, and test one behavior each. `@BeforeEach`/`@AfterEach` handle setup/teardown "
                    "so tests don't leak state into each other.",
    },

    # ---------------- Java Developer: Mid-level ----------------
    "Spring Boot / Spring MVC in depth": {
        "basic": "Spring MVC is the web layer of Spring: it routes HTTP requests to controller methods, handles "
                 "request/response data binding, and renders responses (usually JSON in a REST API).",
        "moderate": "Know the request lifecycle (DispatcherServlet routes to a controller, which may call a "
                    "service, which may call a repository) and how exception handling (`@ControllerAdvice`, "
                    "`@ExceptionHandler`) centralizes error responses instead of scattering try/catch everywhere.",
    },
    "Spring Data JPA & Hibernate": {
        "basic": "Hibernate is an ORM (Object-Relational Mapper) - it maps Java objects to database rows so you "
                 "write Java, not raw SQL, for most CRUD operations. Spring Data JPA adds repository interfaces "
                 "that generate that code for you.",
        "moderate": "The N+1 query problem (lazy-loading a collection triggers one query per parent row) is a "
                    "classic interview topic and a classic production performance bug - know how fetch joins or "
                    "`@EntityGraph` fix it. Also know the difference between lazy and eager fetching.",
    },
    "REST API design & versioning": {
        "basic": "REST APIs expose resources (like `/users/123`) over HTTP using standard verbs (GET, POST, PUT, "
                 "DELETE). Versioning (`/v1/users`) lets you change an API without breaking existing clients.",
        "moderate": "Good REST design uses HTTP status codes meaningfully (201 for created, 404 for not found, "
                    "409 for conflict - not everything is 200 or 500) and is consistent about pagination, error "
                    "response shape, and naming. URL versioning is simplest; header-based versioning is more "
                    "flexible but less discoverable.",
    },
    "Design patterns (Strategy, Factory, Observer, Decorator)": {
        "basic": "Strategy swaps an algorithm at runtime (e.g., different pricing rules behind one interface). "
                 "Factory centralizes object creation. Observer notifies subscribers when something changes. "
                 "Decorator adds behavior to an object without changing its class.",
        "moderate": "Interviewers want you to recognize *when* to reach for a pattern, not just recite "
                    "definitions - e.g., Spring's `ApplicationEventPublisher` is Observer in disguise, and "
                    "`InputStream` wrapping (`BufferedInputStream` around a `FileInputStream`) is Decorator in "
                    "the JDK itself.",
    },
    "Microservices fundamentals": {
        "basic": "A microservices architecture splits a system into small, independently deployable services, "
                 "each owning its own data, instead of one large monolith. Services talk over the network "
                 "(usually REST or messaging).",
        "moderate": "The trade-off is operational complexity (network calls can fail, data consistency across "
                    "services is harder) for independent scaling/deployment. Know the basics of service "
                    "boundaries - split by business capability, not by technical layer.",
    },
    "Unit & integration testing (JUnit 5, Mockito, Testcontainers)": {
        "basic": "JUnit 5 runs unit tests; Mockito creates fake ('mock') versions of dependencies so you can "
                 "test a class in isolation; Testcontainers spins up real Docker containers (like a real "
                 "Postgres) for integration tests that need to be realistic.",
        "moderate": "Know the difference in intent: unit tests with mocks are fast and isolate logic; "
                    "Testcontainers-based integration tests are slower but catch real issues (SQL dialect "
                    "quirks, actual constraint violations) that mocks can't.",
    },
    "Concurrency (ExecutorService, CompletableFuture)": {
        "basic": "`ExecutorService` manages a pool of threads so you don't manually create/destroy them. "
                 "`CompletableFuture` represents a value that will be available later, letting you chain async "
                 "operations without blocking.",
        "moderate": "Know common pitfalls: forgetting to shut down an `ExecutorService` (thread leak), and "
                    "`CompletableFuture` chains that silently swallow exceptions unless you explicitly handle "
                    "them with `.exceptionally()` or `.handle()`.",
    },
    "Messaging basics (Kafka/RabbitMQ)": {
        "basic": "Message queues/brokers let services communicate asynchronously - a producer sends a message, "
                 "a consumer processes it later, decoupling the two in time and allowing retries/buffering under "
                 "load.",
        "moderate": "Kafka is a distributed log built for high-throughput streaming and replay (consumers track "
                    "their own offset); RabbitMQ is a traditional message broker built around queues and routing "
                    "rules. Know the trade-off: Kafka scales better for event streaming, RabbitMQ is simpler for "
                    "classic task queues.",
    },

    # ---------------- Java Developer: Senior ----------------
    "System design fundamentals (scalability, availability, consistency)": {
        "basic": "Scalability is handling more load (usually by adding more machines - horizontal scaling). "
                 "Availability is staying up despite failures. Consistency is whether every read sees the latest "
                 "write. These three often trade off against each other.",
        "moderate": "Be ready to reason about concrete trade-offs out loud: a cache improves read scalability "
                    "but risks serving stale data (consistency trade-off); adding replicas improves availability "
                    "but raises the question of how they stay in sync.",
    },
    "Microservices architecture (service discovery, API gateway, circuit breaker)": {
        "basic": "Service discovery lets services find each other's network location dynamically (since "
                 "instances come and go). An API gateway is the single entry point that routes external "
                 "requests to the right service. A circuit breaker stops calling a failing downstream service "
                 "so one outage doesn't cascade.",
        "moderate": "Know the failure-handling angle well: circuit breakers (open/half-open/closed states) "
                    "combined with timeouts and retries-with-backoff are what keep one slow dependency from "
                    "taking down an entire call chain.",
    },
    "Distributed systems concepts (CAP theorem, consensus, idempotency)": {
        "basic": "CAP theorem says a distributed system can't guarantee Consistency, Availability, and Partition "
                 "tolerance all at once during a network split - you pick two. Consensus (e.g., Raft) is how "
                 "nodes agree on a single value. Idempotency means doing an operation twice has the same effect "
                 "as doing it once.",
        "moderate": "Idempotency is the most practically useful of these day-to-day: designing APIs/consumers so "
                    "retries (which are inevitable in distributed systems) are safe, usually via an idempotency "
                    "key or upsert-style writes instead of blind inserts.",
    },
    "JVM internals & performance tuning (GC, heap, profiling)": {
        "basic": "The JVM manages memory for you via garbage collection (GC), which periodically reclaims memory "
                 "from objects no longer in use. Heap is where objects live. Profiling tools show you where "
                 "time/memory is actually being spent, rather than guessing.",
        "moderate": "Know GC pause trade-offs at a high level (different collectors like G1 or ZGC optimize for "
                    "throughput vs. low pause time) and that a memory leak in Java usually means objects are "
                    "unintentionally still referenced (e.g., a growing static collection), not a classic C-style "
                    "leak.",
    },
    "Security (OAuth2, JWT, Spring Security)": {
        "basic": "OAuth2 is a standard flow for delegated authorization (letting an app access resources on a "
                 "user's behalf without seeing their password). A JWT (JSON Web Token) is a signed, self-"
                 "contained token often used to carry identity/claims. Spring Security is the framework that "
                 "enforces auth rules in a Spring app.",
        "moderate": "Know that a JWT's signature proves it wasn't tampered with, but a leaked JWT is just as "
                    "dangerous as a leaked password until it expires - short expiry + refresh tokens is the "
                    "standard mitigation.",
    },
    "Advanced concurrency & reactive programming (WebFlux)": {
        "basic": "Reactive programming (Spring WebFlux) handles requests asynchronously and non-blockingly, so "
                 "a small number of threads can serve a large number of concurrent, I/O-heavy requests, unlike "
                 "traditional one-thread-per-request servers.",
        "moderate": "The trade-off is complexity: reactive code (`Mono`/`Flux`) is harder to debug (stack traces "
                    "are less linear) and only pays off when your bottleneck is actually I/O-bound, not CPU-bound.",
    },
    "Event-driven architecture & streaming": {
        "basic": "In an event-driven architecture, services publish events (facts about things that happened) "
                 "and other services react to them, instead of directly calling each other - this loosens "
                 "coupling between services.",
        "moderate": "Know the trade-off: it's great for decoupling and scaling independently, but debugging a "
                    "business flow that spans several asynchronous event hops is harder than following a "
                    "synchronous call stack - good tracing/correlation IDs become essential.",
    },
    "Observability (metrics, distributed tracing, structured logging)": {
        "basic": "Metrics are numeric time-series (request count, latency). Distributed tracing follows a single "
                 "request as it hops across multiple services. Structured logging means logs are "
                 "machine-parseable (JSON) key-value data, not free-text sentences.",
        "moderate": "A trace ID propagated through every service a request touches is what actually lets you "
                    "answer 'why was this one request slow' in a microservices system - metrics alone only tell "
                    "you something, somewhere, is slow.",
    },

    # ---------------- Python Developer: Junior ----------------
    "Python fundamentals (data structures, OOP, comprehensions)": {
        "basic": "Python's core data structures are lists, dicts, sets, and tuples. OOP lets you define classes "
                 "with attributes/methods. Comprehensions (`[x*2 for x in items]`) build a new list/dict/set "
                 "concisely in one line.",
        "moderate": "Know when a comprehension helps readability vs. when it hurts it (a deeply nested "
                    "comprehension is often worse than a plain loop), and the practical differences between "
                    "list/tuple (mutable vs. immutable) and dict/set (key-based, unordered-by-identity lookups).",
    },
    "Virtual environments & pip/poetry": {
        "basic": "A virtual environment is an isolated Python installation per project, so each project's "
                 "dependencies don't conflict with each other or the system Python. `pip` installs packages; "
                 "Poetry additionally manages dependency resolution and packaging.",
        "moderate": "Know why you need this: without isolation, upgrading a library for Project A can silently "
                    "break Project B. Poetry's lock file pins exact versions so a team/CI reproduces the same "
                    "environment every time, unlike a loose `requirements.txt`.",
    },
    "File I/O & basic scripting": {
        "basic": "Reading/writing files with `open()` (ideally via `with open(...) as f:` so it's always closed "
                 "properly), and stitching together small scripts that automate a repetitive task.",
        "moderate": "Always use context managers (`with`) for files/resources - it guarantees cleanup even if an "
                    "exception happens partway through, which a manual `f.close()` doesn't.",
    },
    "Unit testing (unittest/pytest)": {
        "basic": "`pytest` (the more popular modern choice) and `unittest` (built into Python) both let you "
                 "write test functions with assertions that verify your code behaves as expected.",
        "moderate": "pytest's fixtures (reusable setup/teardown) and plain `assert` statements (vs. "
                    "`self.assertEqual` boilerplate in unittest) are why most teams prefer it; `unittest` is "
                    "still common in legacy codebases and is the stdlib default.",
    },
    "Git workflows": {
        "basic": "Git tracks code changes over time; commits, branches, and pull requests are the core daily "
                 "vocabulary for working on a shared codebase without overwriting teammates' work.",
        "moderate": "A clean habit of small, focused commits and short-lived feature branches (vs. one giant "
                    "branch) makes code review and bisecting a regression dramatically easier later.",
    },
    "Working with JSON/CSV & basic data handling": {
        "basic": "`json` and `csv` are standard-library modules for reading/writing those common data formats - "
                 "most APIs speak JSON, most spreadsheet exports are CSV.",
        "moderate": "Watch for the common gotchas: CSV quoting/encoding issues (use the `csv` module rather than "
                    "manually splitting on commas) and JSON's lack of a native date type (dates usually travel "
                    "as ISO-8601 strings that you parse yourself).",
    },

    # ---------------- Python Developer: Mid-level ----------------
    "Web frameworks (Django / Flask / FastAPI)": {
        "basic": "Django is a full-featured 'batteries included' framework (ORM, admin panel, auth built in). "
                 "Flask is a minimal, flexible microframework you assemble yourself. FastAPI is a modern async "
                 "framework built around type hints and automatic request validation/docs.",
        "moderate": "Pick based on the project: Django for a full app needing an admin panel and ORM fast; Flask "
                    "for something small/custom; FastAPI when you want async performance and automatic OpenAPI "
                    "docs for free from your type hints.",
    },
    "REST API design & serialization (Pydantic, DRF serializers)": {
        "basic": "Serialization converts Python objects to/from a transport format like JSON. Pydantic "
                 "(FastAPI) and DRF serializers (Django REST Framework) both validate incoming data against a "
                 "schema and convert model objects to JSON for responses.",
        "moderate": "Pydantic's main selling point is that validation errors are automatic and detailed (and "
                    "doubles as your API documentation via type hints); DRF serializers integrate tightly with "
                    "Django models for quick CRUD APIs.",
    },
    "ORMs (SQLAlchemy / Django ORM)": {
        "basic": "An ORM lets you query/manipulate database rows using Python objects/classes instead of writing "
                 "raw SQL. SQLAlchemy is the standalone/flexible option; Django ORM is tightly integrated with "
                 "Django's models.",
        "moderate": "The N+1 query problem (looping over related objects triggers one query per object) is the "
                    "classic ORM performance trap - `select_related`/`prefetch_related` (Django) or eager "
                    "loading (SQLAlchemy) fix it by fetching related data in fewer queries.",
    },
    "Async programming (asyncio, async/await)": {
        "basic": "`async`/`await` lets a single thread handle many I/O-bound operations (network calls, DB "
                 "queries) concurrently by switching to other work while waiting, instead of blocking.",
        "moderate": "Know the catch: async only helps for I/O-bound work. A CPU-bound task inside an async "
                    "function still blocks the whole event loop - that needs a separate process/thread, not "
                    "`async def`.",
    },
    "Testing & mocking (pytest fixtures, unittest.mock)": {
        "basic": "Fixtures provide reusable setup (like a test database connection) that pytest injects into "
                 "test functions. Mocking replaces a real dependency (an external API call) with a fake one so "
                 "tests are fast and deterministic.",
        "moderate": "Over-mocking is a real failure mode - if you mock too much, your tests verify that your "
                    "mocks work, not that your code works. Mock at the boundary (the network/DB call), not deep "
                    "inside your own business logic.",
    },
    "Packaging & dependency management": {
        "basic": "Packaging turns your code into an installable distributable unit (a wheel/package), with "
                 "declared dependencies, so others can `pip install` it instead of copying source files around.",
        "moderate": "Pin dependency versions for applications (reproducibility) but keep ranges looser for "
                    "libraries you publish (so you don't force version conflicts on everyone who depends on "
                    "you) - this distinction trips up a lot of people.",
    },
    "Task queues (Celery, RQ)": {
        "basic": "Task queues run work in the background, outside the request/response cycle - e.g., sending an "
                 "email shouldn't make the user wait. Celery (feature-rich, needs a broker like Redis/RabbitMQ) "
                 "and RQ (simpler, Redis-only) are the common Python choices.",
        "moderate": "Design tasks to be idempotent and retry-safe - a worker can crash mid-task and the queue "
                    "will redeliver it, so a task that isn't safe to run twice (like 'charge the card') needs "
                    "extra guarding (idempotency keys).",
    },
    "Design patterns in Python": {
        "basic": "Classic OOP patterns (Factory, Singleton, Strategy, Decorator) apply in Python too, though "
                 "Python's dynamic typing and first-class functions often make them lighter-weight than in Java.",
        "moderate": "Know the Pythonic shortcuts: a module-level object is often a simpler Singleton than a "
                    "class with locking; Python's `@decorator` syntax is literally the Decorator pattern baked "
                    "into the language.",
    },

    # ---------------- Python Developer: Senior ----------------
    "System design fundamentals": {
        "basic": "System design is about reasoning at a high level about how components (services, databases, "
                 "caches, queues) fit together to meet scalability, availability, and latency requirements.",
        "moderate": "Practice narrating trade-offs out loud, not just naming components: why a cache here, why "
                    "a queue there, what breaks first under 10x load, and how you'd detect that before it pages "
                    "someone.",
    },
    "Microservices with Python (service boundaries, contracts)": {
        "basic": "Service boundaries define what each microservice owns (its own data, its own deploy "
                 "lifecycle). Contracts are the agreed interface (API schema/events) between services that lets "
                 "them evolve independently without breaking each other.",
        "moderate": "Split services by business capability, not technical layer - a boundary that requires two "
                    "services to always deploy together isn't really a boundary. Contract testing helps catch "
                    "breaking changes before they hit production.",
    },
    "Performance optimization (profiling, GIL, multiprocessing)": {
        "basic": "Profiling measures where time is actually spent before optimizing (guessing is usually wrong). "
                 "The GIL (Global Interpreter Lock) means only one thread runs Python bytecode at a time, so "
                 "CPU-bound parallelism needs `multiprocessing` (separate processes), not threads.",
        "moderate": "Know the GIL's real-world implication clearly: threads still help for I/O-bound work "
                    "(they release the GIL while waiting), but for CPU-bound work you need multiple processes or "
                    "a native extension that releases the GIL.",
    },
    "Distributed systems concepts": {
        "basic": "Distributed systems span multiple machines, which introduces problems that don't exist on a "
                 "single machine: partial failures, network delays, and nodes disagreeing about current state.",
        "moderate": "Idempotency (safe to retry) and eventual consistency (a read right after a write might not "
                    "see it yet) are the two concepts that come up constantly in practice, not just in theory "
                    "questions.",
    },
    "Security best practices (secrets, input validation, auth)": {
        "basic": "Secrets (API keys, DB passwords) should never be hardcoded or committed to source control - "
                 "use environment variables or a secrets manager. Input validation rejects malformed/malicious "
                 "input before it reaches business logic. Auth verifies who's making a request and what they're "
                 "allowed to do.",
        "moderate": "Validate at the boundary (API input) rather than scattering checks deep inside business "
                    "logic, and always use parameterized queries - never string-format user input directly into "
                    "SQL or shell commands.",
    },
    "Event-driven architectures (Kafka, SNS/SQS)": {
        "basic": "Kafka is a distributed log for high-throughput event streaming with replay. SNS/SQS are "
                 "AWS's pub/sub (SNS, fan-out to many subscribers) and queue (SQS, point-to-point) primitives.",
        "moderate": "Know the fan-out pattern: SNS can publish one event to multiple SQS queues so several "
                    "independent consumers each process it at their own pace, without the publisher knowing or "
                    "caring who's listening.",
    },
    "Scalability patterns & caching strategies": {
        "basic": "Caching stores a copy of expensive-to-compute or frequently-read data somewhere faster "
                 "(memory/Redis) to avoid recomputing/refetching it every time. Scalability patterns include "
                 "horizontal scaling, sharding, and load balancing.",
        "moderate": "Cache invalidation is the hard part, not the caching itself - know the basic strategies "
                    "(TTL expiry, write-through, cache-aside) and what staleness window each one accepts.",
    },
    "Observability & architecture decision records": {
        "basic": "Observability (metrics, logs, traces) tells you what's happening in a running system. "
                 "Architecture Decision Records (ADRs) are short written documents capturing why a significant "
                 "technical decision was made, for future readers.",
        "moderate": "An ADR's value is mostly in the 'why not the alternatives' section - writing down the "
                    "options you rejected and why saves the next person (often you) from re-litigating the same "
                    "debate in six months.",
    },

    # ---------------- Data Scientist: Junior ----------------
    "Statistics fundamentals (distributions, hypothesis testing, p-values)": {
        "basic": "A distribution describes how values of a variable are spread (e.g., normal/bell curve). "
                 "Hypothesis testing checks whether an observed effect is likely real or just random noise. A "
                 "p-value is the probability of seeing a result this extreme if there were actually no effect.",
        "moderate": "A small p-value doesn't prove practical significance - a tiny, meaningless effect can be "
                    "'statistically significant' with a huge sample size. Always look at effect size alongside "
                    "the p-value, not just whether it crosses 0.05.",
    },
    "Python for data science (NumPy, Pandas)": {
        "basic": "NumPy provides fast array operations (vectorized math on whole arrays at once, instead of "
                 "slow Python loops). Pandas builds on top of it for labeled, table-like data (DataFrames) - "
                 "think a spreadsheet you can code against.",
        "moderate": "Vectorize operations instead of looping row-by-row over a DataFrame - a `.apply()` with a "
                    "Python function is often 10-100x slower than the equivalent vectorized Pandas/NumPy "
                    "operation.",
    },
    "Data visualization (Matplotlib/Seaborn)": {
        "basic": "Matplotlib is the foundational, highly customizable plotting library. Seaborn sits on top of "
                 "it with nicer defaults and statistical plot types (box plots, heatmaps) built in.",
        "moderate": "Choose the chart type for the question you're answering (distribution → histogram, "
                    "relationship → scatter, comparison → bar) rather than defaulting to whatever's easiest to "
                    "code - a misleading chart is worse than no chart.",
    },
    "SQL fundamentals for analysis": {
        "basic": "SQL lets you query, filter, join, and aggregate data stored in a relational database - the "
                 "most common way analysts pull the data they actually need before analyzing it further.",
        "moderate": "`GROUP BY` + aggregate functions (`COUNT`, `AVG`, `SUM`) combined with `HAVING` for "
                    "filtering on aggregated results is the core pattern behind most analytical SQL queries.",
    },
    "Basic ML algorithms (linear/logistic regression, decision trees, kNN)": {
        "basic": "Linear regression predicts a number; logistic regression predicts a probability/class. "
                 "Decision trees split data on feature thresholds to make predictions. kNN classifies a point "
                 "based on its nearest labeled neighbors.",
        "moderate": "Know each algorithm's bias/interpretability trade-off: linear/logistic models are simple "
                    "and interpretable but assume a fairly simple relationship; decision trees capture "
                    "non-linearity but overfit easily if left unpruned.",
    },
    "Data cleaning & EDA workflows": {
        "basic": "Exploratory Data Analysis (EDA) means looking at your data before modeling - checking for "
                 "missing values, outliers, and odd distributions. Data cleaning fixes or removes the problems "
                 "you find.",
        "moderate": "Decide deliberately how to handle missing data (drop, impute with mean/median, or flag it "
                    "as its own category) rather than defaulting to one approach everywhere - the right choice "
                    "depends on *why* the data is missing.",
    },
    "Jupyter-based iterative workflows": {
        "basic": "Jupyter notebooks let you run code in small cells and see results immediately, which fits how "
                 "data science work actually happens - explore, plot, adjust, repeat.",
        "moderate": "Notebooks are great for exploration but bad for production/reproducibility (hidden state "
                    "from out-of-order cell execution is a classic bug source) - plan to move finalized logic "
                    "into regular, tested Python modules.",
    },

    # ---------------- Data Scientist: Mid-level ----------------
    "Feature engineering & selection": {
        "basic": "Feature engineering creates new input variables from raw data that help a model learn better "
                 "(e.g., extracting 'day of week' from a timestamp). Feature selection narrows down to the "
                 "features that actually help, dropping noisy/redundant ones.",
        "moderate": "Good features often matter more than model choice - a simple model with well-engineered "
                    "features regularly beats a complex model fed raw, unprocessed data.",
    },
    "Model evaluation & validation (cross-validation, metrics, calibration)": {
        "basic": "Cross-validation splits data into multiple train/test folds to get a more reliable estimate of "
                 "model performance than a single split. Metrics (accuracy, precision/recall, AUC) quantify how "
                 "good the model is. Calibration checks whether predicted probabilities match real-world "
                 "frequencies.",
        "moderate": "Pick the metric for the business problem, not by default: accuracy is misleading on "
                    "imbalanced data (99% accuracy predicting a rare 1% event by always guessing 'no'), so use "
                    "precision/recall or AUC instead.",
    },
    "Ensemble methods & boosting (Random Forest, XGBoost/LightGBM)": {
        "basic": "Ensembles combine many simple models (usually decision trees) to get a stronger prediction "
                 "than any single one. Random Forest averages many independent trees. Boosting (XGBoost/"
                 "LightGBM) builds trees sequentially, each correcting the previous ones' errors.",
        "moderate": "Boosted trees usually outperform Random Forest on tabular data but are more prone to "
                    "overfitting and need more careful hyperparameter tuning (learning rate, tree depth, "
                    "regularization) to control that.",
    },
    "ML pipelines (scikit-learn Pipeline, feature stores basics)": {
        "basic": "A Pipeline chains preprocessing steps (scaling, encoding) and a model together as one object, "
                 "so the same transformations are applied consistently to training and new data. A feature "
                 "store centrally manages and serves features so training and production use identical "
                 "definitions.",
        "moderate": "Train/serve skew (features computed differently in training vs. production) is a classic, "
                    "hard-to-detect bug - Pipelines and feature stores both exist specifically to prevent that "
                    "mismatch.",
    },
    "Intro to deep learning (NNs, backprop, PyTorch/TensorFlow basics)": {
        "basic": "A neural network is layers of simple math units that learn patterns from data. Backpropagation "
                 "is the algorithm that adjusts the network's internal weights based on how wrong its "
                 "predictions were. PyTorch/TensorFlow are the libraries used to build and train these networks.",
        "moderate": "Know the practical gotchas: learning rate too high diverges, too low trains forever; "
                    "overfitting shows up as training loss dropping while validation loss rises - that's when "
                    "you add regularization or more data, not more epochs.",
    },
    "A/B testing & experiment design": {
        "basic": "A/B testing randomly splits users into groups shown different versions of something, then "
                 "compares an outcome metric to see which version performs better, with statistics to check the "
                 "difference isn't just noise.",
        "moderate": "Decide your sample size and test duration *before* running the test (power analysis) - "
                    "peeking at results early and stopping as soon as you see significance inflates your false "
                    "positive rate ('p-hacking').",
    },
    "Data storytelling & stakeholder communication": {
        "basic": "Data storytelling means presenting findings in a way non-technical stakeholders can act on - "
                 "leading with the conclusion and business impact, not the methodology.",
        "moderate": "Tailor depth to audience: an executive needs the one-sentence takeaway and recommendation; "
                    "another analyst may want the methodology and caveats. Burying the conclusion under "
                    "technical detail is the most common mistake.",
    },

    # ---------------- Data Scientist: Senior ----------------
    "MLOps (model deployment, CI/CD for models, monitoring, retraining)": {
        "basic": "MLOps applies DevOps-style discipline to ML: automated deployment pipelines for models, "
                 "monitoring their live performance (not just at training time), and retraining them as data "
                 "drifts over time.",
        "moderate": "Model performance degrades silently over time as the real-world data distribution shifts "
                    "('drift') - production monitoring needs to track prediction distributions and outcome "
                    "metrics, not just that the service is 'up'.",
    },
    "Deep learning architectures (CNN/RNN/Transformers)": {
        "basic": "CNNs (Convolutional Neural Networks) excel at spatial data like images. RNNs process "
                 "sequences step by step (useful for time series/text, though largely superseded). Transformers "
                 "use attention to process whole sequences at once and power most modern LLMs.",
        "moderate": "Know *why* transformers won over RNNs for most sequence tasks: attention lets every "
                    "position see every other position directly (better long-range dependencies) and the "
                    "computation parallelizes across the sequence, unlike RNNs' inherently sequential steps.",
    },
    "Big data tooling (Spark, distributed training)": {
        "basic": "Apache Spark processes datasets too large for one machine's memory by distributing the work "
                 "across a cluster. Distributed training splits model training itself across multiple machines/"
                 "GPUs when a single machine can't hold the data or model.",
        "moderate": "Know the difference between data parallelism (same model, different data shards, "
                    "gradients combined) and model parallelism (the model itself is split across devices because "
                    "it's too large for one) - most practical large-scale training uses data parallelism.",
    },
    "Model serving at scale & feature stores": {
        "basic": "Model serving is exposing a trained model so applications can get predictions from it, "
                 "usually via a low-latency API. Feature stores ensure the exact same feature computations used "
                 "in training are available and consistent at serving time.",
        "moderate": "Latency budget matters a lot here - a model that's great offline but too slow to serve "
                    "within the application's latency budget is unusable, which drives decisions like "
                    "model distillation or caching predictions.",
    },
    "Responsible AI: bias, fairness, interpretability (SHAP/LIME)": {
        "basic": "Bias means a model systematically performs worse or unfairly for certain groups, often because "
                 "training data reflected historical inequities. SHAP/LIME are tools that explain *why* a model "
                 "made a specific prediction, in terms of feature contributions.",
        "moderate": "Fairness isn't one fixed metric - 'equal accuracy across groups' and 'equal false positive "
                    "rates across groups' can conflict mathematically, so the right fairness criterion depends "
                    "on the specific harm you're trying to prevent.",
    },
    "System design for ML systems": {
        "basic": "Designing an ML system means reasoning about the whole pipeline, not just the model: data "
                 "ingestion, feature computation, training, serving, and monitoring, and how each piece scales "
                 "and fails.",
        "moderate": "Be ready to discuss train/serve skew, latency budgets, and fallback behavior (what the "
                    "system does when the model is unavailable or low-confidence) - these operational concerns "
                    "are what separates a senior-level answer from a pure modeling answer.",
    },
    "Leading cross-functional analytics initiatives": {
        "basic": "At a senior level, you're often coordinating across data engineering, product, and business "
                 "stakeholders to land an analytics project, not just doing the analysis yourself.",
        "moderate": "The hard part is usually translation in both directions - turning a vague business question "
                    "into a well-defined analytical problem, and turning statistical nuance back into a "
                    "decision stakeholders can actually act on.",
    },

    # ---------------- DevOps Engineer: Junior ----------------
    "Linux fundamentals & shell scripting": {
        "basic": "Most servers run Linux, so comfort with the command line (navigating, permissions, processes) "
                 "and writing small shell scripts to automate repetitive tasks is foundational DevOps work.",
        "moderate": "Know file permissions (`chmod`/`chown`), process management (`ps`, `kill`, `systemctl`), "
                    "and basic scripting constructs (loops, conditionals, piping commands together) well enough "
                    "to debug a misbehaving service quickly under pressure.",
    },
    "Git workflows & branching strategies": {
        "basic": "Branching strategies (like trunk-based development or Gitflow) define how a team organizes "
                 "feature work, releases, and hotfixes across branches so changes integrate cleanly.",
        "moderate": "Trunk-based development (short-lived branches merged frequently) suits CI/CD-heavy teams "
                    "well; Gitflow (long-lived develop/release branches) suits teams with scheduled, versioned "
                    "releases - know the trade-off is deploy frequency vs. release stability control.",
    },
    "Basic networking (DNS, TCP/IP, load balancing concepts)": {
        "basic": "DNS translates domain names to IP addresses. TCP/IP is the core protocol stack that gets data "
                 "between machines reliably. A load balancer distributes incoming traffic across multiple "
                 "backend servers.",
        "moderate": "Know the practical debugging angle: a DNS propagation delay, a load balancer health check "
                    "misconfiguration, or a TCP connection timeout are three very different root causes that all "
                    "look like 'the site is down' - knowing which layer to check first saves time.",
    },
    "Intro to CI/CD concepts": {
        "basic": "Continuous Integration automatically builds/tests code on every change. Continuous "
                 "Delivery/Deployment automatically gets that change into a deployable (or deployed) state, "
                 "catching problems fast instead of discovering them at release time.",
        "moderate": "The real value is fast feedback - the sooner a broken change is caught (ideally within "
                    "minutes of a push), the cheaper it is to fix compared to finding it after it's already "
                    "merged and built on top of.",
    },
    "Docker basics (images, containers, Dockerfile)": {
        "basic": "A Dockerfile defines how to build an image (a packaged snapshot of an app + its dependencies). "
                 "A container is a running instance of that image, isolated from the host and other containers.",
        "moderate": "Keep images small and layers cacheable - order Dockerfile instructions from least to most "
                    "frequently changing (dependencies before app code) so Docker's build cache actually helps "
                    "instead of invalidating on every tiny code change.",
    },
    "Cloud fundamentals (AWS/Azure/GCP core services)": {
        "basic": "Every major cloud provides the same basic building blocks under different names: virtual "
                 "machines (EC2/VM/Compute Engine), object storage (S3/Blob/Cloud Storage), and managed "
                 "databases (RDS/SQL Database/Cloud SQL).",
        "moderate": "Focus on concepts that transfer across providers (IAM-based access control, the "
                    "shared-responsibility security model, pay-for-what-you-use pricing) rather than memorizing "
                    "one provider's console - the underlying ideas are what interviews actually probe.",
    },
    "Monitoring basics (logs, metrics, alerts)": {
        "basic": "Logs record discrete events ('what happened'). Metrics are numeric measurements over time "
                 "('how much/how often'). Alerts fire automatically when a metric crosses a threshold, so "
                 "someone finds out before a user complains.",
        "moderate": "Alert on symptoms that matter to users (high error rate, high latency) rather than every "
                    "internal metric - too many low-value alerts causes alert fatigue, where real problems get "
                    "ignored along with the noise.",
    },

    # ---------------- DevOps Engineer: Mid-level ----------------
    "CI/CD pipeline design (Jenkins/GitHub Actions/GitLab CI)": {
        "basic": "A pipeline defines the automated steps (build, test, deploy) that run on each code change. "
                 "Jenkins is a flexible, self-hosted automation server; GitHub Actions/GitLab CI are integrated "
                 "directly into their respective platforms.",
        "moderate": "Design pipelines to fail fast and give clear feedback - run the quickest, most likely-to-"
                    "fail checks (linting, unit tests) before slow ones (full integration tests, deployment), "
                    "so a broken change is caught in seconds, not twenty minutes in.",
    },
    "Docker deep dive (multi-stage builds, networking, volumes)": {
        "basic": "Multi-stage builds use one stage to compile/build and a separate, smaller final stage to run - "
                 "keeping the shipped image lean. Docker networking connects containers to each other and the "
                 "outside world. Volumes persist data beyond a container's lifecycle.",
        "moderate": "Multi-stage builds are the standard fix for 'my image is 2GB because it has the whole "
                    "build toolchain in it' - the final stage only copies the compiled artifact, not the "
                    "compiler.",
    },
    "Kubernetes fundamentals": {
        "basic": "Kubernetes orchestrates containers across a cluster of machines - scheduling them, restarting "
                 "them if they crash, and exposing them via Services, using Pods as the basic deployable unit.",
        "moderate": "Understand the reconciliation loop concept: you declare desired state (e.g., '3 replicas "
                    "running'), and Kubernetes continuously works to make reality match that - it doesn't just "
                    "run a command once and stop watching.",
    },
    "Infrastructure as Code (Terraform/Ansible)": {
        "basic": "Infrastructure as Code means defining servers/networks/resources in version-controlled config "
                 "files instead of clicking through a console. Terraform provisions infrastructure (declarative: "
                 "describe the end state). Ansible is more about configuring existing machines (often "
                 "procedural: run these steps).",
        "moderate": "Terraform's state file (tracking what it believes exists) is a common source of real-world "
                    "pain - drift between actual infrastructure and Terraform's state (someone changed something "
                    "manually) causes confusing plan/apply errors.",
    },
    "Configuration management": {
        "basic": "Configuration management keeps servers in a consistent, known state (installed packages, "
                 "config files, running services) automatically, instead of manually SSHing in to tweak things "
                 "server by server.",
        "moderate": "The key property to aim for is idempotency - running the same configuration twice should "
                    "produce the same end state both times, not duplicate or re-apply changes destructively.",
    },
    "Logging & monitoring stacks (ELK, Prometheus/Grafana)": {
        "basic": "ELK (Elasticsearch, Logstash, Kibana) centralizes and searches logs from many services. "
                 "Prometheus collects and stores time-series metrics; Grafana visualizes them in dashboards.",
        "moderate": "Know the split in purpose: Prometheus/Grafana answer 'is something wrong and how bad' "
                    "(metrics, dashboards, alerting), while ELK answers 'what exactly happened' once you know "
                    "where to look (detailed log search).",
    },
    "Cloud services deep dive (compute, storage, IAM, networking)": {
        "basic": "Going deeper than basics: compute options beyond plain VMs (containers, serverless), storage "
                 "tiers with different cost/latency trade-offs, fine-grained IAM policies, and networking "
                 "constructs like VPCs and security groups.",
        "moderate": "IAM least-privilege is the recurring interview and real-world theme - grant only the "
                    "specific permissions a service/person needs, scoped as narrowly as practical, rather than "
                    "broad admin access 'to be safe.'",
    },

    # ---------------- DevOps Engineer: Senior ----------------
    "Kubernetes at scale (Helm, Operators, service mesh/Istio)": {
        "basic": "Helm packages Kubernetes configuration into reusable, parameterized 'charts.' Operators "
                 "automate operational knowledge for complex applications (e.g., how to safely upgrade a "
                 "database cluster). A service mesh (Istio) adds a uniform layer for traffic control, security, "
                 "and observability between services.",
        "moderate": "A service mesh's sidecar-proxy model means it handles cross-cutting concerns (retries, "
                    "mTLS, traffic shifting) without each service implementing them individually - the trade-off "
                    "is added operational complexity and resource overhead per pod.",
    },
    "Advanced IaC & GitOps (ArgoCD/Flux)": {
        "basic": "GitOps means the desired state of your infrastructure/deployments lives in a Git repo, and a "
                 "tool (ArgoCD/Flux) continuously syncs the live cluster to match it - Git becomes the single "
                 "source of truth.",
        "moderate": "The key benefit over a traditional push-based pipeline is auditability and drift "
                    "correction: every change is a Git commit (full history, easy rollback via revert), and the "
                    "GitOps controller actively corrects any manual drift back to what Git says.",
    },
    "SRE practices (SLO/SLI, error budgets, incident response)": {
        "basic": "An SLI (Service Level Indicator) is a measured metric (like latency or availability). An SLO "
                 "(Service Level Objective) is the target for that metric. An error budget is how much you're "
                 "allowed to miss the SLO before it demands action.",
        "moderate": "The error budget's real power is as a decision tool: if you've burned your budget, you "
                    "pause risky releases and focus on reliability; if you have budget to spare, you can take "
                    "more deployment risk - it turns 'be reliable' into an actionable, quantified policy.",
    },
    "DevSecOps & secrets management (Vault, policy-as-code)": {
        "basic": "DevSecOps integrates security checks into the pipeline itself (scanning, policy checks) rather "
                 "than as a separate gate at the end. Vault (HashiCorp) centrally manages secrets with access "
                 "control and auditing. Policy-as-code encodes security/compliance rules as automatically "
                 "enforced, version-controlled checks.",
        "moderate": "Secrets should be dynamically issued and short-lived where possible (Vault can generate "
                    "temporary database credentials per request) rather than long-lived static credentials that "
                    "are hard to rotate and dangerous if leaked.",
    },
    "Multi-cloud/hybrid architecture": {
        "basic": "Multi-cloud means running workloads across more than one cloud provider; hybrid means "
                 "splitting between on-premises infrastructure and the cloud, often for cost, compliance, or "
                 "avoiding vendor lock-in.",
        "moderate": "Be honest about the real trade-off in interviews: multi-cloud sounds good for avoiding "
                    "lock-in, but it multiplies operational complexity (different APIs, different networking "
                    "models) - many teams find it's only worth it for very specific compliance or redundancy "
                    "requirements.",
    },
    "Cost optimization (FinOps)": {
        "basic": "FinOps brings financial accountability to cloud spending - tracking what's costing money, "
                 "tagging resources by team/project, and right-sizing or shutting down waste (idle instances, "
                 "oversized VMs, unused storage).",
        "moderate": "The biggest easy wins are usually boring: unattached storage volumes, oversized instances "
                    "running at low utilization, and forgetting to use reserved/spot pricing for predictable or "
                    "interruptible workloads.",
    },
    "On-call practices & postmortems": {
        "basic": "On-call means someone is responsible for responding to production alerts outside normal "
                 "hours. A postmortem is a written review after an incident - what happened, why, and what "
                 "changes will prevent a repeat.",
        "moderate": "Good postmortems are blameless - they focus on systemic/process causes ('our alert "
                    "threshold was too high', 'we had no runbook for this') rather than individual fault, "
                    "because blame makes people hide problems instead of surfacing them.",
    },
    "Platform engineering & developer experience": {
        "basic": "Platform engineering builds internal tools/self-service platforms that let application "
                 "developers deploy and operate their services without needing deep infrastructure expertise "
                 "themselves.",
        "moderate": "The measure of success is developer experience, not infrastructure elegance - a platform "
                    "that's technically sophisticated but still takes a developer two days and five tickets to "
                    "deploy a new service has failed its actual purpose.",
    },

    # ---------------- Scrum Master: Associate ----------------
    "Scrum fundamentals (roles, events, artifacts)": {
        "basic": "Scrum has three roles (Product Owner, Scrum Master, Developers), five events (Sprint, "
                 "Sprint Planning, Daily Scrum, Sprint Review, Sprint Retrospective), and three artifacts "
                 "(Product Backlog, Sprint Backlog, Increment).",
        "moderate": "Each event has a specific purpose that's easy to blur in practice - e.g., the Daily Scrum "
                    "is for the Developers to re-plan their own next 24 hours, not a status report to the Scrum "
                    "Master, and keeping that distinction is a common real-world coaching challenge.",
    },
    "Agile Manifesto & principles vs. other frameworks (Kanban, XP)": {
        "basic": "The Agile Manifesto values things like working software over documentation and responding to "
                 "change over following a rigid plan. Scrum is one framework implementing agile values; Kanban "
                 "(continuous flow, WIP limits, no fixed sprints) and XP (engineering practices like pair "
                 "programming, TDD) are others.",
        "moderate": "Know the practical distinction: Scrum is cadence-based (fixed sprints), Kanban is "
                    "flow-based (continuous delivery, limit work-in-progress instead of time-boxing) - many "
                    "real teams actually run a hybrid ('Scrumban').",
    },
    "Facilitation skills & effective meetings": {
        "basic": "Facilitation means guiding a meeting so it stays focused, everyone who should speak gets heard, "
                 "and it ends with a clear outcome - without the facilitator dominating the conversation "
                 "themselves.",
        "moderate": "A good facilitator actively manages airtime (drawing out quiet voices, gently redirecting "
                    "dominant ones) and keeps a visible parking lot for off-topic points, so the meeting doesn't "
                    "derail but nothing valuable gets lost either.",
    },
    "Backlog refinement basics & story slicing": {
        "basic": "Backlog refinement is the ongoing activity of clarifying, estimating, and breaking down "
                 "backlog items so they're ready for a future sprint. Story slicing breaks a large story into "
                 "smaller, still-valuable, independently deliverable pieces.",
        "moderate": "A well-sliced story is still vertically sliced (touches all layers needed to deliver real "
                    "user value end-to-end) rather than horizontally sliced by technical layer ('build the "
                    "database part' as its own story) - the latter means nothing is actually shippable until "
                    "every slice is done.",
    },
    "Core metrics (velocity, burndown/burnup)": {
        "basic": "Velocity is how much work (in story points) a team completes per sprint on average. A "
                 "burndown chart shows remaining work trending down over a sprint; a burnup chart shows "
                 "completed work trending up against a total scope line.",
        "moderate": "Velocity is for that team's own forecasting, not for comparing teams against each other - "
                    "point scales aren't standardized across teams, so using velocity as a cross-team performance "
                    "metric is a well-known anti-pattern.",
    },
    "Conflict resolution & team dynamics basics": {
        "basic": "Teams inevitably have disagreements - about approach, priorities, or working style. A Scrum "
                 "Master helps surface and resolve these constructively rather than letting them fester silently "
                 "or escalate unnecessarily.",
        "moderate": "Focus on the underlying interest behind a conflict, not just the stated positions - two "
                    "people arguing about *how* to build something are often actually disagreeing about *what* "
                    "'done' or 'good enough' means, which is the real thing to resolve.",
    },
    "Tooling (Jira/Confluence/Azure DevOps)": {
        "basic": "Jira (and similar tools) track backlog items, sprints, and workflow status. Confluence (or "
                 "similar) holds documentation and meeting notes. These support the process - they don't replace "
                 "actual team conversation and collaboration.",
        "moderate": "Watch for the common trap of over-configuring the tool (excessive custom fields, workflow "
                    "states, mandatory rituals inside Jira) to the point that updating tickets becomes more "
                    "overhead than the work itself.",
    },

    # ---------------- Scrum Master: Senior / Agile Coach ----------------
    "Scaling agile (SAFe, LeSS, Scrum@Scale)": {
        "basic": "These are frameworks for coordinating agile practices across many teams working on the same "
                 "product/program - SAFe is the most structured/prescriptive, LeSS emphasizes minimal extra "
                 "process, Scrum@Scale focuses on scaling Scrum's own structures.",
        "moderate": "Be ready to discuss trade-offs honestly: SAFe gives more out-of-the-box structure (useful "
                    "for very large, previously non-agile organizations) but is criticized for adding heavy "
                    "process overhead - the right choice genuinely depends on organizational size and starting "
                    "culture.",
    },
    "Coaching & mentoring Scrum Masters and teams": {
        "basic": "At a senior/coach level, you're often developing other Scrum Masters' skills and judgment, not "
                 "just running ceremonies for one team yourself.",
        "moderate": "Good coaching asks questions that help someone reach their own conclusion rather than "
                    "handing them the answer directly - it builds their judgment for next time instead of "
                    "creating dependency on you.",
    },
    "Organizational change management": {
        "basic": "Driving agile adoption across an organization is a change management problem as much as a "
                 "process problem - people resist change for real reasons (fear of losing status, genuine "
                 "workflow disruption), not just stubbornness.",
        "moderate": "Address the real sources of resistance directly (what does this change cost a specific "
                    "person/team, and how do you mitigate that) rather than just repeating why agile is "
                    "beneficial in the abstract - abstract benefits rarely overcome concrete, personal costs.",
    },
    "Advanced flow metrics (cumulative flow, cycle time, WIP limits)": {
        "basic": "A cumulative flow diagram shows how much work is in each stage (to-do/in-progress/done) over "
                 "time, revealing bottlenecks visually. Cycle time is how long an item takes once work starts on "
                 "it. WIP (work-in-progress) limits cap how many items can be in a stage at once.",
        "moderate": "A widening band on a cumulative flow diagram at one stage is the visual signature of a "
                    "bottleneck - that's usually a more honest signal than velocity for where a team is actually "
                    "stuck.",
    },
    "Stakeholder & executive management": {
        "basic": "At this level you're regularly communicating agile progress, risk, and trade-offs to "
                 "executives who may not care about process details - they care about outcomes, timelines, and "
                 "risk.",
        "moderate": "Translate agile concepts into business language - 'we reduced cycle time by 30%' lands "
                    "with executives; 'our WIP limits improved flow efficiency' usually doesn't, even though it's "
                    "the same underlying fact.",
    },
    "Servant leadership & psychological safety": {
        "basic": "Servant leadership means the Scrum Master's job is to serve the team's effectiveness (removing "
                 "obstacles, protecting focus) rather than directing them top-down. Psychological safety means "
                 "team members feel safe raising problems, disagreeing, or admitting mistakes without fear of "
                 "punishment.",
        "moderate": "Psychological safety is the single most-cited predictor of high-performing teams in agile "
                    "coaching literature - a team that can't safely say 'this sprint commitment is unrealistic' "
                    "out loud will quietly under-deliver or burn out instead.",
    },
    "Cross-team dependency management & Agile transformation": {
        "basic": "When multiple teams depend on each other's work, coordinating those dependencies (sequencing, "
                 "shared interfaces, joint planning) becomes its own discipline. Agile transformation is the "
                 "broader, often multi-year effort of shifting an organization's culture and structure toward "
                 "agile ways of working.",
        "moderate": "Visualize cross-team dependencies explicitly (a dependency board/map) rather than relying on "
                    "informal hallway conversations - at scale, invisible dependencies are the most common "
                    "cause of missed commitments that nobody saw coming.",
    },

    # ---------------- Product Manager: Associate ----------------
    "Product lifecycle fundamentals": {
        "basic": "Products move through stages - discovery/ideation, development, launch, growth, maturity, and "
                 "eventually decline/sunset - and a PM's priorities shift depending on which stage a product or "
                 "feature is in.",
        "moderate": "Know what 'good' looks like at each stage: discovery favors fast, cheap validation over "
                    "polish; growth favors scaling what already works; maturity favors optimization and "
                    "defending market position rather than big new bets.",
    },
    "User research basics (interviews, surveys, personas)": {
        "basic": "Interviews give deep, qualitative insight from a few users. Surveys give broader, quantitative "
                 "signal from many users but less depth. Personas summarize patterns across users into "
                 "representative archetypes to guide decisions.",
        "moderate": "Watch for leading questions in interviews ('wouldn't you like a faster checkout?' primes a "
                    "yes) - ask about past behavior and specific pain points instead of hypothetical future "
                    "preferences, which people are notoriously bad at predicting accurately.",
    },
    "Writing user stories & PRDs": {
        "basic": "A user story captures a need in a simple format ('As a [user], I want [goal], so that "
                 "[benefit]'). A PRD (Product Requirements Document) describes a feature's problem, goals, "
                 "scope, and success criteria in more detail for the team building it.",
        "moderate": "A good PRD states the problem and success metric clearly but leaves the *how* to the "
                    "engineering/design team - a PRD that over-specifies implementation details is usually a "
                    "sign the PM is designing the solution instead of defining the problem.",
    },
    "Prioritization frameworks (RICE, MoSCoW, Kano)": {
        "basic": "RICE scores ideas by Reach, Impact, Confidence, and Effort. MoSCoW sorts requirements into "
                 "Must/Should/Could/Won't have. Kano categorizes features by how they affect satisfaction "
                 "(basic expectations vs. delighters).",
        "moderate": "No framework replaces judgment - they're structured ways to make trade-offs explicit and "
                    "defensible to stakeholders, not a formula that spits out the one 'correct' answer "
                    "automatically.",
    },
    "Core metrics (AARRR funnel, OKRs)": {
        "basic": "The AARRR funnel (Acquisition, Activation, Retention, Referral, Revenue) tracks a user's "
                 "journey through a product. OKRs (Objectives and Key Results) set a qualitative goal (Objective) "
                 "with measurable targets (Key Results) to track progress against it.",
        "moderate": "Good Key Results are outcome metrics (user behavior/business impact), not output metrics "
                    "(features shipped) - 'ship 5 features' is an output; 'increase week-4 retention by 10%' is "
                    "an outcome, and only the latter tells you if it actually worked.",
    },
    "Roadmapping basics": {
        "basic": "A roadmap communicates planned direction and priorities over time, balancing stakeholder "
                 "expectations with realistic delivery capacity.",
        "moderate": "A theme/outcome-based roadmap ('improve onboarding conversion this quarter') ages much "
                    "better than a fixed date-and-feature roadmap, which tends to become a broken promise the "
                    "moment priorities or estimates shift - and they always do.",
    },
    "Agile/Scrum collaboration from a PM's seat": {
        "basic": "In Scrum, the Product Owner role (often filled by a PM) owns the backlog and decides what gets "
                 "built next, working closely with the Scrum Master (who owns the process) and the development "
                 "team (who own the how).",
        "moderate": "A healthy PM/engineering relationship means the PM clearly owns the 'what and why' "
                    "(problem, priority, success criteria) while trusting engineering to own the 'how' "
                    "(technical approach) - PMs who dictate implementation details usually erode that trust.",
    },

    # ---------------- Product Manager: Senior ----------------
    "Product strategy & vision setting": {
        "basic": "Product strategy connects company goals to concrete product bets - deciding what to build "
                 "(and explicitly what not to build) to win in a market. Vision is the longer-term aspirational "
                 "picture that strategy works toward.",
        "moderate": "A strategy is only useful if it's falsifiable and specific enough to say no to things - a "
                    "strategy so broad that almost any feature 'fits' it isn't actually guiding any decisions.",
    },
    "Market & competitive analysis": {
        "basic": "Market analysis sizes the opportunity and understands customer needs/trends. Competitive "
                 "analysis looks at what alternatives (direct and indirect) customers currently use and why.",
        "moderate": "The most useful competitive analysis focuses on *why* customers choose or switch away from "
                    "a competitor (the actual job they're hiring the product to do), not just a feature-by-"
                    "feature checklist comparison, which often misses the real decision driver.",
    },
    "Advanced prioritization & trade-off decisions": {
        "basic": "At senior level, prioritization increasingly means saying no to good ideas because of limited "
                 "resources, and explicitly reasoning about trade-offs between competing strategic bets, not "
                 "just scoring a backlog.",
        "moderate": "Make the trade-off explicit and visible to stakeholders ('doing X means we're not doing Y "
                    "this quarter') rather than silently deprioritizing - silent deprioritization is what erodes "
                    "stakeholder trust fastest.",
    },
    "Go-to-market strategy": {
        "basic": "Go-to-market (GTM) strategy plans how a product/feature actually reaches and is adopted by "
                 "customers - positioning, pricing, channels, launch sequencing, and sales/marketing enablement.",
        "moderate": "A common failure mode is treating GTM as an afterthought handled entirely by marketing "
                    "after the product is built - the best GTM plans are shaped in parallel with the product "
                    "itself, informing scope and timing.",
    },
    "Pricing & monetization models": {
        "basic": "Pricing models include subscription (recurring fee), usage-based (pay per unit consumed), "
                 "freemium (free tier + paid upgrade), and one-time purchase - each shapes customer behavior and "
                 "revenue predictability differently.",
        "moderate": "Pricing changes have second-order effects beyond revenue - they shift which customer "
                    "segments you attract and retain, so a pricing decision is really a positioning decision in "
                    "disguise.",
    },
    "Data-driven decision making (experimentation, A/B testing)": {
        "basic": "Using experiments (like A/B tests) and quantitative data to validate decisions rather than "
                 "relying purely on intuition or the loudest opinion in the room.",
        "moderate": "Know the limits too - not everything is testable quickly (brand perception, long-term "
                    "retention effects) or ethical to test (pricing changes on existing customers without "
                    "disclosure), so data-driven doesn't mean test-everything.",
    },
    "Cross-functional & executive leadership": {
        "basic": "Senior PMs lead through influence across engineering, design, marketing, sales, and executives "
                 "- without direct authority over most of those people - to align everyone behind a shared "
                 "product direction.",
        "moderate": "Influence without authority comes mainly from being the person who's done the homework - "
                    "bringing clear data, a well-reasoned recommendation, and an honest account of the "
                    "trade-offs, rather than relying on title or forceful persuasion.",
    },
    "Platform/ecosystem strategy": {
        "basic": "Platform strategy thinks beyond a single product to how multiple products/features, internal "
                 "teams, or even external third parties (via APIs/integrations) build on shared capabilities.",
        "moderate": "The hard trade-off is flexibility vs. coherence - a platform open enough for many teams/"
                    "partners to build on tends to pull toward inconsistent user experience unless deliberately "
                    "governed, which is its own ongoing strategic cost.",
    },

    # ---------------- Common: Cloud ----------------
    "Core cloud concepts (regions/AZs, IAM, shared responsibility model)": {
        "basic": "Regions/AZs are the physical locations cloud resources run in (for redundancy/latency). IAM "
                 "controls who/what can access which resources. The shared responsibility model splits security "
                 "duties between the cloud provider and you.",
        "moderate": "For testing purposes, understanding IAM matters most directly - test automation often needs "
                    "its own scoped service account/role (least privilege) rather than reusing a broad admin "
                    "credential, both for security and so test failures don't accidentally have production-wide "
                    "blast radius.",
    },
    "Compute services (EC2/VMs, autoscaling groups)": {
        "basic": "EC2/VMs are rentable virtual servers; autoscaling groups automatically add/remove them based on "
                 "load, so capacity roughly matches demand without manual intervention.",
        "moderate": "When testing a system that autoscales, consider testing the scaling behavior itself (does "
                    "it scale up fast enough under a traffic spike, does it scale down without killing in-flight "
                    "requests) rather than only testing the application logic in isolation.",
    },
    "Storage & databases overview (S3/Blob, managed DB services)": {
        "basic": "S3/Blob storage holds files/objects (images, backups, logs) cheaply at scale. Managed database "
                 "services (RDS, Cloud SQL) run databases for you without managing the underlying server.",
        "moderate": "Managed services shift testing focus away from infra-level failure modes (disk full, OS "
                    "patching) and toward the provider's specific behaviors - connection limits, failover "
                    "timing, and how your app handles a managed-service maintenance window.",
    },
    "Networking basics (VPC, subnets, security groups, load balancers)": {
        "basic": "A VPC is your own isolated network in the cloud; subnets divide it up; security groups act as "
                 "firewalls; load balancers distribute traffic across multiple servers.",
        "moderate": "For test environments, a common real-world issue is a test environment's security group "
                    "not matching production's rules closely enough, making some tests pass in staging but fail "
                    "(or hide real issues) once live - worth explicitly verifying parity.",
    },
    "Serverless (Lambda/Functions, API Gateway)": {
        "basic": "Serverless functions (Lambda/Azure Functions) run your code on-demand without you managing a "
                 "server; API Gateway routes HTTP requests to trigger them.",
        "moderate": "Testing serverless adds specific concerns: cold-start latency (first invocation after "
                    "idle is slower), execution time limits, and local emulation tools (SAM local, LocalStack) "
                    "to test without deploying to the cloud for every iteration.",
    },
    "Cost management & tagging strategy": {
        "basic": "Tracking and controlling what cloud resources actually cost, using tags (labels) on resources "
                 "to attribute spend to the right team/project/environment.",
        "moderate": "For QA specifically, untagged or forgotten test infrastructure (grids, environments left "
                    "running) is a very common source of wasted cloud spend - tagging test resources clearly and "
                    "automating their teardown avoids this.",
    },
    "Cloud security basics (KMS, encryption, least privilege)": {
        "basic": "KMS manages encryption keys; encryption protects data at rest and in transit; least privilege "
                 "means giving every identity only the minimum access it actually needs.",
        "moderate": "Test automation credentials are a common least-privilege blind spot - a CI pipeline's "
                    "stored cloud credentials often get broader permissions than the tests actually need, which "
                    "becomes a real risk if that pipeline config leaks.",
    },

    # ---------------- Common: Kubernetes ----------------
    "Core objects: Pods, Deployments, ReplicaSets, Services": {
        "basic": "A Pod is the smallest deployable unit (one or more containers). A Deployment manages a set of "
                 "identical Pods (via a ReplicaSet) and handles rolling updates. A Service gives them a stable "
                 "network address.",
        "moderate": "When testing an app running on Kubernetes, knowing this hierarchy helps you debug: if a Pod "
                    "is failing, check the Deployment/ReplicaSet events for why it won't stabilize, and confirm "
                    "the Service's label selector actually matches the Pods you expect it to route to.",
    },
    "ConfigMaps & Secrets": {
        "basic": "ConfigMaps hold non-sensitive configuration; Secrets hold sensitive values (passwords, keys) - "
                 "both get injected into Pods as environment variables or mounted files.",
        "moderate": "A common test-environment bug source is a ConfigMap/Secret value that's correct in one "
                    "environment but stale/missing in another after a config change - worth a quick sanity check "
                    "when a test behaves differently across environments for no obvious code reason.",
    },
    "Helm charts & templating": {
        "basic": "Helm packages a set of Kubernetes manifests into a reusable, templated 'chart,' so you can "
                 "deploy the same application with different configuration values per environment.",
        "moderate": "For testing, Helm makes it practical to spin up a disposable, consistent test environment "
                    "on demand (e.g., for a PR's own isolated environment) by just changing a values file rather "
                    "than hand-editing manifests.",
    },
    "Scaling & autoscaling (HPA/VPA, cluster autoscaler)": {
        "basic": "HPA (Horizontal Pod Autoscaler) adds/removes Pod replicas based on load; VPA adjusts resource "
                 "requests per Pod; the cluster autoscaler adds/removes whole nodes as needed.",
        "moderate": "If you're load-testing an app on Kubernetes, results are meaningless without accounting for "
                    "autoscaling lag - a load test that ramps up faster than HPA can react will show artificially "
                    "poor results that don't reflect real sustained traffic.",
    },
    "Networking & Ingress controllers": {
        "basic": "An Ingress is a single entry point that routes external HTTP(S) traffic to the right Service "
                 "based on host/path, implemented by an Ingress controller (NGINX, etc.).",
        "moderate": "When debugging why a test can't reach an endpoint, the chain to check is: Ingress rule -> "
                    "Service -> Pod labels/readiness - a failure at any link produces a similar-looking "
                    "'connection refused/timeout' from the test's point of view.",
    },
    "Storage (PV/PVC, StorageClasses)": {
        "basic": "A PersistentVolume (PV) is actual storage; a PersistentVolumeClaim (PVC) is a Pod's request "
                 "for some of that storage; a StorageClass defines what kind of storage gets provisioned.",
        "moderate": "Stateful test scenarios (a test database running in-cluster) need to account for PVC "
                    "lifecycle - data can persist across Pod restarts but needs explicit cleanup between test "
                    "runs if you want a clean-state guarantee.",
    },
    "Troubleshooting (describe/logs/events, readiness vs liveness probes)": {
        "basic": "`kubectl describe` and `kubectl logs` are your first stops when something's wrong. Readiness "
                 "probes control whether a Pod receives traffic; liveness probes control whether it gets "
                 "restarted.",
        "moderate": "A Pod stuck 'not ready' (readiness failing) but never restarting (liveness passing) often "
                    "means the app started but a dependency isn't available yet - different root cause and fix "
                    "than a true crash loop, so check which probe is actually failing before assuming the worst.",
    },

    # ---------------- Common: CI/CD ----------------
    "Pipeline concepts: build, test, package, deploy": {
        "basic": "The standard stages a change goes through: build (compile/assemble), test (automated checks), "
                 "package (produce a deployable artifact), and deploy (ship it to an environment).",
        "moderate": "A key design principle is building the artifact once and promoting that exact same artifact "
                    "through test -> staging -> prod, rather than rebuilding at each stage - otherwise you're "
                    "never fully sure what you tested is what you shipped.",
    },
    "Git branching strategies (trunk-based, GitFlow)": {
        "basic": "Trunk-based development keeps everyone merging small, frequent changes into one main branch. "
                 "GitFlow uses longer-lived branches (develop, release, feature) with more structure/ceremony.",
        "moderate": "Trunk-based generally pairs better with fast CI/CD and feature flags (hide incomplete work "
                    "behind a flag instead of a long branch); GitFlow can suit teams needing strict release "
                    "trains/versioning, at the cost of bigger, riskier merges.",
    },
    "Pipeline tools (Jenkins, GitHub Actions, GitLab CI)": {
        "basic": "These are the platforms that actually execute your CI/CD pipeline - watching for code changes "
                 "and running the defined build/test/deploy steps.",
        "moderate": "Jenkins is self-hosted and highly flexible (plugin ecosystem, but more maintenance burden); "
                    "GitHub Actions/GitLab CI are integrated directly into the code-hosting platform with less "
                    "setup overhead but a somewhat more constrained execution model.",
    },
    "Deployment strategies (blue-green, canary, rolling)": {
        "basic": "Blue-green keeps two full environments and switches traffic all at once. Canary shifts a "
                 "small % of traffic to the new version first. Rolling gradually replaces old instances with new "
                 "ones.",
        "moderate": "Each needs different testing emphasis: blue-green needs fast, confident rollback testing; "
                    "canary needs good metrics/monitoring to decide whether to proceed; rolling needs the app to "
                    "tolerate two versions running simultaneously during the transition.",
    },
    "Artifact management (Docker registries, package repos)": {
        "basic": "Built artifacts (Docker images, library packages) get stored in a registry/repository "
                 "(Docker Hub, Artifactory, npm/PyPI-style repos) so they can be pulled reliably by later "
                 "pipeline stages or other teams.",
        "moderate": "Versioning/tagging discipline here matters for testability - immutable, clearly-versioned "
                    "tags (not just `latest`) let you know exactly which build a given test run or environment is "
                    "actually running.",
    },
    "Pipeline security (secrets handling, SAST/dependency scanning)": {
        "basic": "Keeping credentials out of code/logs (secrets handling) and automatically scanning code/"
                 "dependencies for known vulnerabilities (SAST, dependency scanning) as part of the pipeline.",
        "moderate": "A common QA-relevant gap: test automation's own credentials (API keys, test account "
                    "passwords) get hard-coded into test code or CI config instead of a secrets manager, which "
                    "scanning tools should flag but teams often exempt 'just test code' from the same scrutiny as "
                    "production code.",
    },

    # ---------------- Common: Databases ----------------
    "SQL fundamentals & query optimization": {
        "basic": "Core SQL (`SELECT`, `JOIN`, `WHERE`, `GROUP BY`) for reading/writing data, plus the basics of "
                 "making queries fast (mainly: use the right indexes).",
        "moderate": "For test data validation specifically, write targeted queries rather than `SELECT *` "
                    "dumps, and be aware that a slow validation query against a large table can itself make your "
                    "test suite slow - index the columns your tests actually filter on if you're querying a "
                    "realistic-sized dataset.",
    },
    "Schema design & normalization": {
        "basic": "Normalization organizes data to avoid duplication/inconsistency (e.g., storing a customer's "
                 "address once, referenced by ID, rather than copy-pasted on every order row).",
        "moderate": "When writing test data setup, understanding the schema's foreign-key relationships is what "
                    "lets you create valid, realistic test fixtures instead of hitting constraint-violation errors "
                    "or accidentally creating orphaned rows that make results hard to interpret.",
    },
    "Indexing & query performance": {
        "basic": "An index lets the database find rows quickly without scanning the whole table, similar to an "
                 "index at the back of a book.",
        "moderate": "Indexes speed up reads but slow down writes (every insert/update must also update the "
                    "index) - if you're performance-testing a write-heavy flow, check whether over-indexing the "
                    "underlying table is itself part of what you're measuring.",
    },
    "Transactions & ACID vs. BASE": {
        "basic": "A transaction groups multiple database operations so they all succeed or all fail together. "
                 "ACID databases guarantee strict consistency; BASE systems trade some consistency for "
                 "availability/scale.",
        "moderate": "When testing a multi-step operation (e.g., transfer funds between two accounts), explicitly "
                    "test the partial-failure case - does a failure midway roll back cleanly, or can you end up "
                    "with money debited from one account but never credited to the other?",
    },
    "NoSQL concepts (document, key-value, column-family)": {
        "basic": "NoSQL databases store data differently than relational tables: documents (JSON-like, "
                 "MongoDB), key-value (simple lookups, Redis), or column-family (wide rows, Cassandra) - chosen "
                 "based on access pattern rather than a fixed schema.",
        "moderate": "Testing against NoSQL often needs different validation habits than SQL - e.g., checking a "
                    "document's nested structure matches expected shape (schema validation libraries help here) "
                    "rather than writing JOIN-style queries that don't exist in the same form.",
    },
    "Replication, sharding & basic DB administration": {
        "basic": "Replication keeps copies of data on multiple servers (for redundancy/read scaling). Sharding "
                 "splits data across multiple database instances (for write scaling). Basic admin covers backups, "
                 "monitoring, and access control.",
        "moderate": "A subtle testing trap: if your app reads from a replica that lags slightly behind the "
                    "primary, a test that writes then immediately reads can flakily fail due to replication lag, "
                    "not a real bug - worth knowing this failure mode exists before chasing a phantom defect.",
    },

    # ---------------- Common: GenAI / LLM / RAG ----------------
    "LLM fundamentals (tokens, context window, prompting basics)": {
        "basic": "LLMs process text broken into 'tokens' (word-ish chunks), have a maximum 'context window' "
                 "(how much text they can consider at once), and respond based on the prompt (instructions/"
                 "input) you give them.",
        "moderate": "For anyone testing LLM-powered features, context-window limits matter directly - if "
                    "relevant information gets pushed out of the window (too much irrelevant text included), the "
                    "model simply can't use it, which looks like a 'wrong answer' bug but is really a prompt/"
                    "context-construction issue.",
    },
    "Embeddings & vector databases": {
        "basic": "An embedding turns text into a list of numbers representing its meaning; a vector database "
                 "stores these and can quickly find 'similar meaning' text by comparing those number lists.",
        "moderate": "Testing a search/RAG feature built on embeddings means testing relevance (does a query "
                    "retrieve the genuinely-relevant documents), not just that the vector DB returns *something* "
                    "- a response can be technically successful and still practically useless.",
    },
    "RAG architecture (chunking, retrieval, re-ranking)": {
        "basic": "Retrieval-Augmented Generation breaks documents into chunks, retrieves the most relevant "
                 "chunks for a query, optionally re-ranks them for better relevance, then feeds them to the LLM "
                 "to generate an answer.",
        "moderate": "Each stage is a separate thing to validate: are the right chunks even in the knowledge base "
                    "(data completeness), does retrieval actually surface the right chunks for representative "
                    "queries, and does the final answer faithfully reflect the retrieved content rather than "
                    "drifting/hallucinating.",
    },
    "Prompt engineering & evaluation": {
        "basic": "Prompt engineering is deliberately designing the instructions/examples given to an LLM to get "
                 "more reliable, useful output. Evaluation is how you measure whether a prompt change actually "
                 "helped.",
        "moderate": "Treat prompt changes like code changes: keep a fixed evaluation set of representative "
                    "inputs with pass/fail or scored criteria, and re-run it whenever the prompt changes, so you "
                    "catch regressions instead of relying on a few manual spot-checks.",
    },
    "Fine-tuning vs. RAG vs. prompting trade-offs": {
        "basic": "Three ways to make an LLM better at your task: prompting (cheapest, fastest), RAG (adds "
                 "external/current knowledge without retraining), and fine-tuning (retrains the model itself - "
                 "slowest, most expensive, best for teaching style/format).",
        "moderate": "From a testing angle, each failure mode looks different: a prompting issue often shows up "
                    "as inconsistent behavior across similar inputs, a RAG issue shows up as factually wrong "
                    "answers despite good retrieval design (or right answers with wrong/missing citations), and a "
                    "fine-tuning issue shows up as a consistent but wrong *style or pattern* baked into every "
                    "response.",
    },
    "Testing & evaluating LLM applications (hallucination, guardrails)": {
        "basic": "Because LLM output isn't exactly reproducible, testing it means checking properties (is a "
                 "specific fact present, does it stay on-topic, does it avoid saying X) rather than exact-string "
                 "matching, and watching for hallucination (confidently stated but false information).",
        "moderate": "Build a living regression set of representative prompts with pass/fail criteria (not exact "
                    "text), track pass rate as a trend over time, and add any real production failure you find "
                    "back into that set - the same discipline as a flaky-but-trending metric rather than a hard "
                    "gate.",
    },
    "AI agents & tool use (function calling, MCP)": {
        "basic": "An 'agent' is an LLM that can take actions, not just produce text - by calling defined "
                 "functions/tools (function calling), using a standard way to describe those tools across "
                 "applications (MCP - Model Context Protocol).",
        "moderate": "Testing an agent means testing both the LLM's decision-making (did it call the right tool "
                    "with the right arguments for this scenario) and the tool execution itself - and specifically "
                    "testing the failure/edge cases where it might call a destructive tool incorrectly, which "
                    "matters far more here than in a plain text-generation feature.",
    },
    "Responsible AI basics for LLM apps (bias, safety, prompt injection)": {
        "basic": "Being deliberate about fairness (bias in model outputs across different groups), safety "
                 "(preventing harmful content), and security (prompt injection - malicious instructions hidden in "
                 "input trying to hijack the model's behavior) when building LLM features.",
        "moderate": "From a QA angle this means adding adversarial test cases on purpose - deliberately trying "
                    "prompt-injection attempts, biased/edge-case inputs, and unsafe requests as part of the "
                    "regular test suite, not just testing the happy path a well-behaved user would try.",
    },
}
