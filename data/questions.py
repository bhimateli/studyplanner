"""
Interview question bank per role (tagged by level) and per common track.
Each entry: {"level": str, "q": str, "a": str, "diagram": Optional[mermaid code]}
"""

INTERVIEW_QUESTIONS = {
    "QA Automation Engineer": [
        {"level": "Junior", "q": "What is the difference between smoke, sanity, and regression testing?",
         "a": "Smoke testing is a quick check that the build is stable enough to test further (build verification). "
              "Sanity testing is a narrow, focused check that a specific bug fix or feature works as expected. "
              "Regression testing re-runs a broader suite to confirm existing functionality still works after a change. "
              "Smoke is broad-but-shallow and run first; sanity is narrow-but-deep; regression is broad and run before release.",
         "diagram": None},
        {"level": "Junior", "q": "Explain explicit vs. implicit waits in Selenium and why implicit waits are discouraged.",
         "a": "An implicit wait sets a default poll timeout applied to every findElement call for the life of the WebDriver "
              "session, which can hide timing issues and slow down failing tests (it waits the full timeout before failing). "
              "An explicit wait (WebDriverWait + ExpectedConditions) waits only for a specific condition on a specific "
              "element, is more precise, and composes better with custom conditions. Mixing both causes unpredictable "
              "wait times, so most teams standardize on explicit waits (or fluent waits) only.",
         "diagram": None},
        {"level": "Junior", "q": "How would you design a test case for a login feature, including edge cases?",
         "a": "Cover: valid credentials (happy path), invalid username/password, empty fields, SQL-injection/XSS attempts, "
              "case sensitivity, locked/disabled accounts, password with special characters, session/token expiry, "
              "concurrent logins, and UI behaviors (error messages, rate limiting/captcha after repeated failures). "
              "Good answers show a mix of functional, security, and boundary thinking, not just the happy path.",
         "diagram": None},
        {"level": "Mid-level / SDET", "q": "How do you design a maintainable automation framework from scratch?",
         "a": "Separate concerns into layers: a driver/config layer (browser/session setup), a Page Object / component "
              "layer (locators + actions, no assertions), a test layer (business flows + assertions), and a utilities "
              "layer (data, reporting, retries). Externalize config (env, URLs) and test data. Use a design pattern "
              "(Page Object Model or Screenplay) consistently, integrate with CI, and add reporting (Allure) so failures "
              "are triageable without re-running locally.",
         "diagram": "graph TD\n  Config[Config/Env Layer] --> Driver[Driver/Session Factory]\n  Driver --> Pages[Page Objects / Components]\n  Pages --> Tests[Test Layer: Flows + Assertions]\n  Data[Test Data Layer] --> Tests\n  Tests --> Reporting[Reporting: Allure/Extent]\n  Tests --> CI[CI Pipeline Trigger]"},
        {"level": "Mid-level / SDET", "q": "How would you automate testing for a REST API, and what do you validate beyond status codes?",
         "a": "Validate status code, response schema (contract), response time/SLAs, headers (content-type, auth), "
              "pagination, error payloads for negative cases, idempotency for PUT/DELETE, and side effects (DB state "
              "after a POST). Use a tool like RestAssured/requests, run against a seeded test environment, and "
              "consider contract tests (Pact) when multiple services depend on the API shape.",
         "diagram": None},
        {"level": "Mid-level / SDET", "q": "What's the difference between data-driven and keyword-driven testing frameworks?",
         "a": "Data-driven testing separates test data from test logic — the same test script runs repeatedly with "
              "different data sets (e.g., from CSV/Excel/DB). Keyword-driven testing goes further, externalizing the "
              "actions themselves into keywords (e.g., 'Click', 'EnterText') interpreted by an engine, letting "
              "non-programmers author tests. Keyword-driven frameworks are more flexible but heavier to build and maintain.",
         "diagram": None},
        {"level": "Senior", "q": "How do you scale test execution across hundreds of tests without exploding build time?",
         "a": "Parallelize at multiple levels: shard tests across machines/containers (e.g., via Selenium Grid or cloud "
              "grids), parallelize within a run using the framework's parallel runner (TestNG/pytest-xdist), isolate "
              "test data per thread to avoid collisions, and split suites by risk/tag (critical-path on every commit, "
              "full regression nightly). Pair with containerized, disposable environments so runs don't interfere.",
         "diagram": "graph LR\n  CI[CI Trigger] --> Orchestrator[Test Orchestrator]\n  Orchestrator --> N1[Node 1: Shard A]\n  Orchestrator --> N2[Node 2: Shard B]\n  Orchestrator --> N3[Node 3: Shard C]\n  N1 --> Report[Aggregated Report]\n  N2 --> Report\n  N3 --> Report"},
        {"level": "Senior", "q": "How would you introduce contract testing for a microservices architecture with flaky integration tests?",
         "a": "Replace broad, flaky end-to-end integration tests with consumer-driven contract tests (e.g., Pact): each "
              "consumer defines the interactions it expects from a provider; the provider verifies those contracts in "
              "its own pipeline against a contract broker. This catches breaking changes at build time without "
              "needing all services running together, shrinking the expensive E2E suite to a small set of true "
              "cross-system smoke tests.",
         "diagram": "graph TD\n  Consumer[Consumer Service] -->|defines expectations| Pact[Pact Contract]\n  Pact --> Broker[Pact Broker]\n  Provider[Provider Service] -->|verifies against| Broker\n  Broker -->|can-i-deploy| CI[CI/CD Gate]"},
        {"level": "Senior", "q": "A critical regression suite takes 3 hours and blocks releases. How do you fix it?",
         "a": "Profile the suite to find the slowest tests and biggest offenders (usually UI tests hitting real "
              "networks/sleeps). Push logic-heavy checks down the pyramid (replace UI assertions with API/unit checks "
              "where possible). Parallelize execution, remove hard sleeps in favor of explicit waits, dedupe redundant "
              "coverage, and split into a fast 'must-pass-before-merge' tier and a slower nightly tier. Track suite "
              "runtime as a tracked metric so it doesn't silently regress again.",
         "diagram": None},
        {"level": "Lead", "q": "How do you decide what NOT to automate?",
         "a": "Weigh automation ROI: frequency of execution, stability of the UI/requirements, cost to build/maintain "
              "vs. manual execution cost, and risk if a defect slips through. Exploratory testing, one-off migrations, "
              "highly volatile UI in early development, and subjective UX checks are often poor automation candidates. "
              "A lead should frame this as a cost/risk trade-off, not an absolute rule.",
         "diagram": None},
        {"level": "Lead", "q": "How would you build a quality dashboard that engineering leadership actually trusts and uses?",
         "a": "Pick a small set of outcome metrics over vanity ones: escaped defect rate, change failure rate, mean "
              "time to detect/recover, flaky test rate, and automation coverage of critical paths. Tie each metric to "
              "a decision it informs (e.g., release go/no-go), automate data collection from CI/bug tracker rather "
              "than manual updates, and review trends in a recurring forum so it drives action, not just reporting.",
         "diagram": None},
        {"level": "Architect", "q": "Design a self-service test automation platform for 30+ product teams.",
         "a": "Provide a shared platform with: a common framework/SDK (so teams don't reinvent POM/reporting), "
              "centralized but multi-tenant execution infrastructure (containerized runners, autoscaled grids), "
              "standardized CI integration points (pipeline templates teams plug into), unified reporting/observability, "
              "and a governance layer (standards, onboarding docs, office hours) instead of a central team writing "
              "every team's tests. Treat the platform itself as a product with its own roadmap and SLAs.",
         "diagram": "graph TD\n  subgraph Teams\n  T1[Team A Tests]\n  T2[Team B Tests]\n  T3[Team C Tests]\n  end\n  SDK[Shared Automation SDK/Framework] --> T1\n  SDK --> T2\n  SDK --> T3\n  T1 --> Exec[Elastic Execution Grid]\n  T2 --> Exec\n  T3 --> Exec\n  Exec --> Observability[Central Reporting & Dashboards]\n  Governance[Standards & Governance] --> SDK"},
        {"level": "Architect", "q": "How would you evaluate and introduce AI-assisted self-healing tests without losing trust in the suite?",
         "a": "Pilot on a low-risk suite first; self-healing (auto-updating brittle locators) should log every auto-fix "
              "for human review rather than silently changing behavior. Measure false-positive/negative rates before "
              "wide rollout, keep a manual override path, and set a policy for when a 'healed' locator must be "
              "reviewed and committed vs. auto-applied. The goal is reducing maintenance toil without masking real "
              "application regressions.",
         "diagram": None},

        # ---------------- API Testing ----------------
        {"level": "Junior", "category": "API Testing", "q": "What's the difference between PUT and PATCH?",
         "a": "PUT replaces the entire resource with the payload provided (idempotent - sending the same PUT twice "
              "leaves the resource in the same state). PATCH applies a partial update, only modifying the fields "
              "included in the request body. Testing PUT should verify fields NOT in the payload get cleared/"
              "defaulted; testing PATCH should verify fields not included are left untouched.",
         "diagram": None},
        {"level": "Junior", "category": "API Testing", "q": "What status code would you expect for a successful POST that creates a resource, and why does it differ from a successful GET?",
         "a": "A successful POST that creates a resource should return 201 Created (often with a Location header "
              "pointing to the new resource), while a successful GET returns 200 OK. The distinction matters because "
              "test assertions that blanket-check for 200 will silently miss a creation endpoint that's returning "
              "the wrong status, or hide a POST that's incorrectly returning 200 instead of 201.",
         "diagram": None},
        {"level": "Junior", "category": "API Testing", "q": "How do you test API authentication such as an API key vs. a Bearer token?",
         "a": "Verify the happy path (valid key/token succeeds), then negative cases: missing header, malformed "
              "token, expired token, revoked token, and a valid token for the wrong scope/resource (should be 403, "
              "not 401 - test that the two are not confused). Also confirm the credential isn't echoed back in "
              "responses or logs.",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "API Testing", "q": "How do you validate a JSON response schema automatically instead of asserting field-by-field?",
         "a": "Define a JSON Schema (or OpenAPI spec) for the response and validate the actual response against it "
              "in a single assertion (e.g., with `jsonschema` in Python or a schema-validation matcher in "
              "RestAssured). This catches structural regressions (missing/renamed/wrong-typed fields) without "
              "needing to update dozens of individual field assertions whenever a new field is added.",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "API Testing", "q": "How do you test pagination behavior in a REST API?",
         "a": "Check first/last/middle pages, an out-of-range page (should return empty, not error), consistent "
              "total-count metadata across pages, that page size limits are enforced server-side even if a larger "
              "value is requested, and that items don't duplicate or get skipped if records are added/removed "
              "between page requests (cursor-based pagination handles this better than offset-based - worth testing "
              "which your API uses).",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "API Testing", "q": "How would you test that rate limiting is enforced correctly on an API?",
         "a": "Send requests up to the documented limit and confirm they succeed, then confirm the next request "
              "returns 429 with a Retry-After header. Test that the limit resets after the window elapses, that "
              "limits are scoped correctly (per API key, not globally shared by accident), and that limit headers "
              "(X-RateLimit-Remaining) accurately reflect remaining quota.",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "API Testing", "q": "How do you keep API tests independent when they rely on shared test data?",
         "a": "Each test should create its own data in setup (via API calls, not direct DB inserts, to also "
              "exercise the real creation path) and clean it up in teardown, using unique identifiers (UUIDs/"
              "timestamps) to avoid collisions when tests run in parallel. Avoid a shared 'golden' test account that "
              "many tests mutate - it causes order-dependent flakiness.",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "API Testing", "q": "How does testing a SOAP API differ from testing a REST API?",
         "a": "SOAP is a strict XML-based protocol with a WSDL contract, so most structural validation can be "
              "generated from the WSDL/XSD; testing centers on envelope structure, SOAP faults (SOAP's equivalent "
              "of error responses), and strict schema compliance. REST is more flexible (JSON, varied status-code "
              "conventions), so testing relies more on each API's own documented contract and status-code "
              "conventions rather than one rigid schema format.",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "API Testing", "q": "How do you automate testing a file-upload endpoint (multipart/form-data)?",
         "a": "Use your HTTP client's multipart support (RestAssured's `multiPart()`, Python requests' `files=`) to "
              "send real small sample files, and test: correct content-type handling, file-size limits (just under/"
              "over), rejected file types, and that the uploaded file's content is retrievable/intact afterward - "
              "not just that the endpoint returned 200.",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "API Testing", "q": "How would you reliably test an asynchronous webhook callback?",
         "a": "Stand up a test receiver (a local HTTP listener or a tool like ngrok/webhook.site in CI) that the "
              "system under test can call, trigger the action that should fire the webhook, then poll/await with a "
              "timeout for the callback to arrive rather than a fixed sleep. Also test retry behavior (what happens "
              "if your receiver returns a 500 - does the sender retry with backoff?) and payload signature "
              "verification if the webhook is signed.",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "API Testing", "q": "How do you test an API that depends on a third-party service you don't control?",
         "a": "Use contract/stub testing (WireMock, a recorded-response mock server) for most test runs so they're "
              "fast and deterministic, reserving a small number of true integration tests against the real "
              "third-party sandbox/staging environment to catch drift. Explicitly test your own system's behavior "
              "when the third party is slow, down, or returns unexpected data - that resilience is often more "
              "important than the happy path.",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "API Testing", "q": "How do you validate response headers like Cache-Control or ETag for correctness?",
         "a": "Assert the headers are present with sensible values (e.g., Cache-Control matches the resource's "
              "intended cacheability, ETag changes when the resource content changes), and test the behavior they "
              "enable - e.g., send a conditional GET with If-None-Match and confirm a 304 Not Modified comes back "
              "when the resource hasn't changed, not just that the header exists.",
         "diagram": None},
        {"level": "Senior", "category": "API Testing", "q": "How would you design resilience/chaos testing for an API gateway (timeouts, dependency failures)?",
         "a": "Use fault-injection tooling (Toxiproxy, a service mesh's fault-injection rules, or a chaos engine) "
              "to simulate a slow or failing downstream dependency and verify the gateway's timeout, circuit "
              "breaker, and fallback behavior actually trigger as designed - not just that the happy path works. "
              "Run this in a dedicated environment, start with the blast radius small, and pair it with monitoring "
              "so you can observe exactly how the system degrades.",
         "diagram": None},
        {"level": "Senior", "category": "API Testing", "q": "How do you approach API performance testing without a dedicated performance environment?",
         "a": "Run smaller-scale load tests (k6/Gatling/JMeter) against staging at a known fraction of production "
              "traffic and extrapolate carefully, focusing on relative regressions (did this release get slower "
              "than the last baseline?) rather than claiming absolute production-scale numbers from a smaller "
              "environment. Flag the limitation explicitly to stakeholders so results aren't over-trusted.",
         "diagram": None},
        {"level": "Senior", "category": "API Testing", "q": "How would you test a GraphQL API differently from a REST API?",
         "a": "Because clients choose exactly which fields/nested relations to query, testing needs to cover "
              "query-shape variations (over-fetching deeply nested relations, querying non-existent fields), "
              "N+1 query performance issues on the resolver side, authorization checks per-field (not just "
              "per-endpoint, since one query can touch many resolvers), and malicious/overly complex query "
              "protection (query depth/cost limiting).",
         "diagram": None},
        {"level": "Senior", "category": "API Testing", "q": "How do you test API versioning and backward compatibility?",
         "a": "Maintain a contract test suite that runs against both the old and new version during a migration "
              "window, verify that old clients calling the new version still get the shape they expect (additive "
              "changes only, no removed/renamed fields without a major version bump), and test the deprecation "
              "path itself (old version still works but returns a deprecation warning/header).",
         "diagram": None},
        {"level": "Senior", "category": "API Testing", "q": "How would you test that idempotency keys work correctly on a payment API?",
         "a": "Send the same request twice with the same idempotency key and confirm only one charge occurs and "
              "both responses return the same result; send the same key with a *different* payload and confirm the "
              "API rejects it (key reuse with mismatched payload should be an error, not silently ignored); and "
              "test key expiry so an old key can't be replayed indefinitely.",
         "diagram": None},
        {"level": "Senior", "category": "API Testing", "q": "How do you approach testing gRPC services, given they're not plain HTTP/JSON?",
         "a": "Use a gRPC-aware client (grpcurl, or generated client stubs from the .proto file) rather than trying "
              "to hand-craft requests; validate against the protobuf contract directly (schema changes are caught "
              "by proto compatibility rules), and specifically test streaming RPCs (client-streaming, server-"
              "streaming, bidirectional) which behave very differently from simple request/response REST calls.",
         "diagram": None},

        # ---------------- UI Testing ----------------
        {"level": "Junior", "category": "UI Testing", "q": "How do you select an option from a native HTML dropdown in Selenium?",
         "a": "Wrap the `<select>` WebElement in Selenium's `Select` class, then use `selectByVisibleText(...)`, "
              "`selectByValue(...)`, or `selectByIndex(...)` depending on what's most stable to locate by. "
              "`selectByVisibleText` is usually the most readable and resilient to backend value changes, while "
              "`selectByIndex` is fragile if the option order changes.",
         "diagram": None},
        {"level": "Junior", "category": "UI Testing", "q": "How do you handle a custom dropdown that isn't a native `<select>` element (e.g., a React-based combobox)?",
         "a": "Selenium's `Select` class only works on real `<select>` tags, so for a custom div/li-based dropdown "
              "you click the element that opens it, wait for the option list container to become visible, then "
              "locate and click the specific option element by its text/test-id. Always wait for the options "
              "container to be visible/interactable before clicking - these often animate open.",
         "diagram": None},
        {"level": "Junior", "category": "UI Testing", "q": "How would you verify a dropdown's full list of options matches an expected set?",
         "a": "Locate all option elements (`Select.getOptions()` for native dropdowns, or all matching option-row "
              "elements for custom ones), extract their visible text into a list, and compare that list (and "
              "optionally its order) against the expected list - asserting both that nothing unexpected is present "
              "and nothing expected is missing.",
         "diagram": None},
        {"level": "Junior", "category": "UI Testing", "q": "How do you handle JavaScript alerts, confirms, and prompts in Selenium?",
         "a": "Use `driver.switchTo().alert()` to get a handle on the open dialog, then call `.accept()`, "
              "`.dismiss()`, or `.sendKeys(text)` + `.accept()` for a prompt. You must interact with it immediately "
              "after it appears - normal element-finding calls will throw `UnhandledAlertException` while a native "
              "browser dialog is blocking the page.",
         "diagram": None},
        {"level": "Junior", "category": "UI Testing", "q": "How do you handle file upload and download in UI automation?",
         "a": "For upload, send the absolute file path directly to the `<input type=\"file\">` element's "
              "`sendKeys()` - this bypasses the native OS file picker dialog, which Selenium can't interact with. "
              "For download, configure the browser profile to auto-save downloads to a known directory (disabling "
              "the save dialog), then poll that directory for the expected filename and verify its contents/size.",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "UI Testing", "q": "How would you automate validating that a table/grid is sorted correctly after clicking a column header?",
         "a": "Capture the column's values before the click, click the header, re-read the column's values, and "
              "assert the new list equals the expected sorted order (`sorted(values)` for ascending, reversed for "
              "descending) - comparing against a known-good sort rather than just eyeballing a few rows. Be careful "
              "with type-aware sorting (numeric columns sorted as numbers, not as strings like '10' before '2').",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "UI Testing", "q": "How would you validate multi-criteria sorting in a UI, such as sort by status then by date?",
         "a": "Read the full rendered column set after the sort is applied, then independently compute the "
              "expected order in your test code using the same multi-key sort logic (e.g., sort by status, "
              "then within each status group by date), and assert the UI's rendered order matches - this catches "
              "bugs where the secondary sort key is ignored or applied in the wrong direction.",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "UI Testing", "q": "How do you validate data consistency between a UI table and the underlying API or database?",
         "a": "Fetch the same data directly via the API/DB in the test setup, render the UI, extract the table's "
              "displayed rows, and assert they match after normalizing formatting differences (date formats, "
              "currency symbols, rounding). This catches silent UI-layer bugs (stale caching, wrong field mapping) "
              "that a UI-only assertion against hardcoded expected values would miss.",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "UI Testing", "q": "How do you test drag-and-drop functionality in the UI?",
         "a": "Use the framework's native drag-and-drop support (Selenium's `Actions.dragAndDrop()`, or Playwright's "
              "`dragTo()`) rather than manually firing mouse events, since many drag-and-drop widgets rely on HTML5 "
              "drag events or precise mouse-move sequences that simple click simulation won't trigger. Verify the "
              "result by checking the final DOM state/order, not just that no error was thrown.",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "UI Testing", "q": "How do you handle dynamic web elements whose locators change between page loads?",
         "a": "Avoid brittle auto-generated IDs/classes; prefer stable attributes like `data-testid` that the dev "
              "team adds specifically for testing, or relative locators (relative to a stable parent/label text). "
              "If you can't change the app, use the most semantically stable attribute available (ARIA role, "
              "visible text) rather than positional/index-based locators, which break on any layout change.",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "UI Testing", "q": "How would you test a multi-select dropdown or checkbox list for correct selection state?",
         "a": "Select a known subset, then read back the actual selected state (checked checkboxes, or the "
              "multi-select's selected-options list) and assert it exactly matches what was selected - including "
              "testing 'select all', 'deselect all', and that selecting a new item doesn't accidentally clear "
              "previous selections if the control is meant to be additive.",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "UI Testing", "q": "How do you test infinite-scroll or lazy-loaded lists?",
         "a": "Scroll (or dispatch the scroll event) toward the bottom of the container, wait for the loading "
              "indicator to disappear and new items to render, and assert the item count increased and no "
              "duplicates were introduced. Also test the boundary - what happens when you reach the actual end of "
              "the data (loading indicator should stop appearing, not spin forever).",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "UI Testing", "q": "How do you validate client-side form validation messages (required fields, invalid email, etc.)?",
         "a": "Submit the form with each invalid input in isolation (empty required field, malformed email, "
              "out-of-range number) and assert the specific error message appears next to the specific field - not "
              "just that *some* error appeared. Also verify valid input clears a previously shown error, and that "
              "client-side validation isn't the only check (confirm the server rejects it too if someone bypasses "
              "the UI).",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "UI Testing", "q": "How would you test a date-picker component?",
         "a": "Test direct text-entry (if allowed) alongside calendar-click selection, navigating month/year "
              "controls to reach a date outside the initially visible range, boundary dates (min/max allowed date "
              "enforcement), and locale/format edge cases (DD/MM vs MM/DD) if the app supports multiple locales.",
         "diagram": None},
        {"level": "Senior", "category": "UI Testing", "q": "How do you design cross-browser UI coverage without duplicating every test per browser?",
         "a": "Parametrize the test suite to run against a browser matrix (via a grid or cloud provider) rather "
              "than writing separate test files per browser, and reserve full cross-browser runs for a smaller "
              "critical-path smoke suite - the full regression suite usually only needs to run on one primary "
              "browser per commit, with the full matrix nightly, since most cross-browser bugs cluster around "
              "specific risky areas (CSS layout, JS API support) rather than being evenly distributed.",
         "diagram": None},
        {"level": "Senior", "category": "UI Testing", "q": "How would you incorporate visual regression testing into a UI suite without it becoming noisy?",
         "a": "Use a visual-diff tool (Percy, Applitools, or Playwright's screenshot comparison) scoped to stable, "
              "high-value components rather than full-page screenshots everywhere, mask or exclude dynamic regions "
              "(timestamps, ads, animations), pin font-rendering/anti-aliasing consistency (same OS/browser version "
              "in CI every run), and require a human review step for intentional visual changes instead of just "
              "failing the build outright.",
         "diagram": None},
        {"level": "Senior", "category": "UI Testing", "q": "How do you incorporate accessibility (a11y) checks into UI automation?",
         "a": "Run an automated a11y scanner (axe-core via `@axe-core/playwright` or similar) against key pages as "
              "part of the regular suite to catch objective violations (missing alt text, insufficient color "
              "contrast, missing ARIA labels), but treat it as a floor, not a ceiling - automated tools catch a "
              "minority of real accessibility issues, so pair it with periodic manual keyboard-navigation and "
              "screen-reader testing.",
         "diagram": None},
        {"level": "Senior", "category": "UI Testing", "q": "How would you test a UI that behaves differently based on feature flags?",
         "a": "Parametrize tests to run with the flag both on and off where the behavior genuinely diverges (don't "
              "double every test blindly), control the flag deterministically in the test environment (via an "
              "override API/header rather than relying on real rollout percentages), and add a check that flags "
              "scheduled for full rollout/cleanup don't leave dead test coverage for a flag that no longer exists.",
         "diagram": None},
        {"level": "Senior", "category": "UI Testing", "q": "How do you test elements inside iframes or shadow DOM?",
         "a": "For iframes, explicitly switch context (`driver.switchTo().frame(...)` in Selenium; Playwright's "
              "`frameLocator()` handles it inline) before locating elements inside them, and switch back to the "
              "main document afterward. For shadow DOM, you generally can't pierce it with a normal CSS selector "
              "from outside - Playwright's locators pierce open shadow roots automatically, while Selenium needs "
              "explicit JS execution (`element.shadowRoot`) to reach inside.",
         "diagram": None},
        {"level": "Senior", "category": "UI Testing", "q": "How would you validate responsive UI behavior across screen sizes in automation?",
         "a": "Set the browser viewport to each breakpoint you care about (mobile/tablet/desktop widths) and assert "
              "the specific responsive behavior expected at that size (nav collapses to a hamburger menu below X "
              "px, a column layout reflows to single-column), rather than just taking screenshots and eyeballing "
              "them - pair automated breakpoint assertions with targeted visual snapshots for the handful of "
              "layouts that are hardest to assert programmatically.",
         "diagram": None},

        # ---------------- Design Patterns ----------------
        {"level": "Mid-level / SDET", "category": "Design Patterns", "q": "Explain the Singleton pattern and where you'd use it in a test automation framework.",
         "a": "Singleton guarantees a class has exactly one instance, globally accessible. In a framework it's "
              "commonly used for things that are genuinely global and expensive to recreate: a loaded config "
              "object, a logger, or (carefully) a WebDriver manager. Overuse makes code harder to test/reason about "
              "since it introduces hidden global state, so reach for it only when 'exactly one, shared everywhere' "
              "is a real requirement, not just a convenience.",
         "diagram": None},
        {"level": "Senior", "category": "Design Patterns", "q": "What's a risk of using Singleton for the WebDriver instance when running tests in parallel, and how do you fix it?",
         "a": "A naive Singleton shares one WebDriver instance across all threads, so parallel tests collide on "
              "the same browser session - clicking and asserting against whatever the other thread just navigated "
              "to. The fix is a thread-local singleton (one instance per thread, e.g. via `ThreadLocal<WebDriver>` "
              "in Java or a dict keyed by thread id in Python) so each parallel worker gets its own isolated driver "
              "while still avoiding accidental duplicate instantiation within a single thread.",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "Design Patterns", "q": "Explain the Factory pattern and how it applies to creating WebDriver instances for different browsers.",
         "a": "A Factory centralizes object creation behind a method that decides which concrete class to "
              "instantiate based on input (e.g., `DriverFactory.create(\"chrome\")` returns a ChromeDriver, "
              "`create(\"firefox\")` returns a FirefoxDriver), so calling code depends only on the WebDriver "
              "interface, not on browser-specific constructors scattered throughout the test suite. Adding a new "
              "browser later means changing the factory in one place, not every test file.",
         "diagram": "graph TD\n  Test[Test Code] --> Factory[DriverFactory.create(browserType)]\n  Factory -->|chrome| Chrome[ChromeDriver]\n  Factory -->|firefox| Firefox[FirefoxDriver]\n  Factory -->|webkit| WebKit[WebKitDriver]"},
        {"level": "Mid-level / SDET", "category": "Design Patterns", "q": "How would a Factory pattern help support multiple API client types (REST vs. GraphQL) in one framework?",
         "a": "Define a common `ApiClient` interface (methods like `get`, `post`, `execute`) and a factory that "
              "returns a `RestApiClient` or `GraphQLApiClient` implementation based on configuration, so test code "
              "written against the interface doesn't change when the underlying protocol does - useful when a "
              "product is migrating from REST to GraphQL and both need coverage during the transition.",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "Design Patterns", "q": "Explain the Builder pattern and how you'd use it to construct complex test data or request payloads.",
         "a": "Builder constructs a complex object step-by-step via chained, readable method calls "
              "(`UserBuilder.withName(\"Alice\").withRole(\"admin\").withEmail(\"...\").build()`), supplying "
              "sensible defaults for fields the test doesn't care about so each test only specifies what's relevant "
              "to it. This avoids giant constructors with a dozen positional arguments and makes test intent "
              "obvious at a glance.",
         "diagram": None},
        {"level": "Senior", "category": "Design Patterns", "q": "When would you combine Builder and Factory patterns in a test framework, with an example?",
         "a": "Use a Factory when you need to pick *which type* of object to create (which browser driver, which "
              "API client), and a Builder when you need to configure the *details* of a single complex object once "
              "you know its type - e.g., a `RequestFactory` decides you need an authenticated POST request client, "
              "and a `RequestBuilder` then lets you fluently set headers, query params, and body for that specific "
              "request. They solve different problems (which concrete type vs. how to configure it) and compose "
              "cleanly together.",
         "diagram": None},

        # ---------------- Playwright ----------------
        {"level": "Mid-level / SDET", "category": "Playwright", "q": "What are the key advantages of Playwright over Selenium?",
         "a": "Playwright has built-in auto-waiting (no explicit waits needed for most interactions), a single API "
              "that drives Chromium, Firefox, and WebKit without separate driver binaries, native support for "
              "network interception/mocking, a Trace Viewer for step-by-step debugging with screenshots/DOM "
              "snapshots, and first-class parallel test isolation via browser contexts - all of which tends to "
              "produce noticeably less flaky suites out of the box than a typical Selenium setup.",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "Playwright", "q": "Explain Playwright's auto-waiting mechanism and how it reduces flaky tests.",
         "a": "Before performing an action (click, fill, etc.), Playwright automatically waits for the target "
              "element to be attached, visible, stable (not mid-animation), enabled, and able to receive events - "
              "retrying these checks until an action timeout elapses. This eliminates the most common source of "
              "Selenium flakiness (clicking an element that's technically present in the DOM but not yet "
              "interactable) without needing manual explicit waits scattered through the test.",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "Playwright", "q": "What is a Playwright fixture, and how do the built-in `page` and `browser` fixtures work?",
         "a": "A fixture is a reusable piece of test setup/teardown that Playwright Test injects into a test "
              "function by parameter name. The built-in `browser` fixture launches once per worker process and is "
              "reused across tests for speed; the `page` fixture creates a fresh, isolated browser context and "
              "page for every single test, so tests don't leak cookies/localStorage/state into each other even "
              "though they share the same underlying browser process.",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "Playwright", "q": "How does Playwright's locator API differ from Selenium's find_element, and why does it matter for reliability?",
         "a": "A Selenium `find_element` call resolves to a specific DOM element at that instant - if the DOM "
              "re-renders, the reference can go stale. A Playwright `Locator` is a lazy, re-resolvable description "
              "of how to find an element; every action re-queries the DOM fresh and auto-waits, so it tolerates "
              "re-renders and async updates far better without extra retry logic in test code.",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "Playwright", "q": "How do you run Playwright tests in parallel, and how is isolation achieved between them?",
         "a": "Playwright Test parallelizes across worker processes by default (configurable via `workers` in the "
              "config), and within a worker each test gets a brand-new browser context (an isolated 'incognito' "
              "session with its own cookies/storage) via the `page` fixture - so parallelism doesn't require any "
              "manual thread-local driver management the way Selenium often does.",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "Playwright", "q": "What is the Playwright Trace Viewer, and how do you use it to debug a failing test?",
         "a": "Enabling `trace: 'on'` (or `'retain-on-failure'`) records a timeline of every action, network "
              "request, console log, and DOM snapshot during a test run. Opening the trace file in the Trace "
              "Viewer lets you scrub through the test step-by-step, see exactly what the page looked like at each "
              "action, and inspect the DOM/network at the moment of failure - usually far faster than reproducing "
              "the failure locally from scratch.",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "Playwright", "q": "How do you intercept and mock network requests in Playwright?",
         "a": "Use `page.route(urlPattern, handler)` to intercept matching requests before they hit the network, "
              "then either `route.fulfill()` with a custom mocked response, `route.continue_()` to let it through "
              "(optionally modifying it), or `route.abort()` to simulate a failed request - useful for testing "
              "error states, slow-network behavior, or third-party dependencies without needing them to actually "
              "respond.",
         "diagram": None},
        {"level": "Mid-level / SDET", "category": "Playwright", "q": "How do you handle authentication once and reuse it across many tests in Playwright?",
         "a": "Log in once in a setup project/test, then save the authenticated session via "
              "`context.storageState({ path })`, and have other tests load that saved storage state when creating "
              "their browser context instead of repeating the login UI flow every single test - cutting both test "
              "time and the flakiness surface of the login form itself.",
         "diagram": None},
        {"level": "Senior", "category": "Playwright", "q": "How does Playwright support testing across Chromium, Firefox, and WebKit from one API?",
         "a": "Playwright ships its own patched builds of each engine and exposes one consistent high-level API "
              "regardless of which you launch, so the same test code runs against all three by just changing the "
              "configured `browserName` - unlike Selenium, which needs a separate vendor-specific driver binary per "
              "browser and sometimes subtly different behavior to work around.",
         "diagram": None},
        {"level": "Senior", "category": "Playwright", "q": "How would you integrate Playwright tests into CI with sharding across multiple machines?",
         "a": "Use Playwright Test's built-in `--shard=i/n` flag to split the test suite across N CI jobs/machines "
              "running in parallel, each responsible for a slice of the total tests, then merge the resulting "
              "reports (e.g., via the blob reporter + merge-reports command) into one combined HTML report so the "
              "team sees a single pass/fail result instead of N separate ones.",
         "diagram": "graph LR\n  CI[CI Trigger] --> S1[Shard 1/4]\n  CI --> S2[Shard 2/4]\n  CI --> S3[Shard 3/4]\n  CI --> S4[Shard 4/4]\n  S1 --> Merge[Merge Reports]\n  S2 --> Merge\n  S3 --> Merge\n  S4 --> Merge"},
        {"level": "Senior", "category": "Playwright", "q": "How do you use Playwright's APIRequestContext to combine UI and API checks in a single test?",
         "a": "`request.newContext()` gives you an HTTP client sharing cookies/auth with the browser context, so a "
              "test can set up state quickly via a direct API call (e.g., create a test order), then drive the UI "
              "to verify it renders correctly, and tear down via another API call - avoiding slow, flaky UI-only "
              "setup steps while still testing the real UI rendering path end-to-end.",
         "diagram": None},
        {"level": "Senior", "category": "Playwright", "q": "What causes flaky visual screenshot comparisons in Playwright, and how do you reduce them?",
         "a": "Common causes: font-rendering differences across OS/CI environments, animations/transitions still "
              "running at capture time, dynamic content (timestamps, ads, randomized data), and anti-aliasing "
              "differences between local and CI machines. Mitigate by running screenshot tests only in a pinned "
              "CI environment (Docker image matching Playwright's recommended browsers), disabling animations "
              "(`prefers-reduced-motion` or CSS overrides), masking dynamic regions, and using a reasonable pixel-"
              "diff threshold rather than requiring a pixel-perfect match.",
         "diagram": None},

        # ---------------- Playwright Agents / AI-driven browser automation ----------------
        {"level": "Senior", "category": "Playwright Agents", "q": "What is Playwright MCP (Model Context Protocol), and how does it let an LLM-based agent control a browser?",
         "a": "Playwright MCP exposes browser actions (navigate, click, fill, read accessibility tree, screenshot) "
              "as structured tools an LLM agent can call through the Model Context Protocol, instead of the agent "
              "having to generate raw Playwright code. The agent reads the page's accessibility tree to decide what "
              "to do next, calls a tool like 'click element X', and the MCP server executes it via real Playwright "
              "- letting an LLM drive a real browser through a safe, bounded tool interface rather than arbitrary "
              "code execution.",
         "diagram": "graph LR\n  LLM[LLM Agent] -->|tool call: click/fill/navigate| MCP[Playwright MCP Server]\n  MCP --> Browser[Real Browser via Playwright]\n  Browser -->|accessibility tree / screenshot| MCP\n  MCP -->|observation| LLM"},
        {"level": "Senior", "category": "Playwright Agents", "q": "How would you design guardrails for an AI agent that autonomously drives a Playwright session in a testing or RPA context?",
         "a": "Scope the agent's available tools tightly (no arbitrary JS execution, no navigation outside an "
              "allow-listed domain set), require explicit confirmation or a dry-run mode before any destructive "
              "action (payments, deletions), cap the number of steps/time per task to bound runaway loops, log "
              "every tool call for audit, and run the agent against a sandboxed/staging environment by default, "
              "never production, unless specifically approved.",
         "diagram": None},
        {"level": "Senior", "category": "Playwright Agents", "q": "What's the difference between a deterministic Playwright test script and an agentic, LLM-driven browser-automation flow, and when would you choose each?",
         "a": "A deterministic script encodes an exact, repeatable sequence of actions and assertions - ideal for "
              "regression testing where you need the same precise check every run and a clear pass/fail signal. An "
              "agentic flow lets an LLM decide the next action dynamically based on what it observes on the page - "
              "useful for exploratory testing, handling UIs that change often, or tasks too varied to hard-code, "
              "but it trades determinism and cheap debuggability for flexibility, so it's a poor fit for a CI gate "
              "that must be 100% reproducible.",
         "diagram": None},
        {"level": "Senior", "category": "Playwright Agents", "q": "How do you add observability when an AI agent, not a fixed script, is issuing the Playwright actions, so failures are debuggable?",
         "a": "Record a full Playwright trace as usual, but also log the agent's reasoning/decision at each step "
              "(what it believed the page state was, why it chose that action) alongside the corresponding trace "
              "event, so a failure can be diagnosed as either 'the agent reasoned incorrectly' or 'the action "
              "itself failed' - these require very different fixes (prompt/tool-design changes vs. a real app bug "
              "or a locator issue).",
         "diagram": None},
    ],

    "Java Developer": [
        {"level": "Junior", "q": "Explain the difference between == and .equals() in Java.",
         "a": "== compares references for objects (whether two variables point to the same memory location) and "
              "primitive values directly for primitives. .equals() is a method that can be overridden to compare "
              "logical/content equality (e.g., String.equals compares character sequences). Without overriding, "
              "Object.equals() defaults to reference comparison, same as ==.",
         "diagram": None},
        {"level": "Junior", "q": "What is the difference between ArrayList and LinkedList?",
         "a": "ArrayList is backed by a dynamic array: O(1) indexed access, but O(n) insert/remove in the middle "
              "(and occasional resize cost). LinkedList is a doubly-linked list: O(1) insert/remove at the ends, "
              "O(n) indexed access. In practice ArrayList is preferred for most use cases due to better cache "
              "locality; LinkedList is rarely the right default.",
         "diagram": None},
        {"level": "Junior", "q": "What happens if you don't override hashCode() when you override equals()?",
         "a": "You break the equals/hashCode contract: equal objects must have equal hash codes. If only equals() is "
              "overridden, two logically equal objects can land in different hash buckets, so HashMap/HashSet lookups "
              "will fail to find an entry that should logically exist, causing subtle bugs in collections.",
         "diagram": None},
        {"level": "Mid-level", "q": "Explain Spring's dependency injection and the difference between constructor and field injection.",
         "a": "Spring's IoC container creates and wires beans instead of classes instantiating their own dependencies. "
              "Constructor injection passes dependencies via the constructor, making them immutable and required — "
              "easier to unit test without the container and makes missing dependencies fail fast. Field injection "
              "(@Autowired on a field) is more concise but hides dependencies, hinders testability, and allows partially "
              "constructed objects; most teams prefer constructor injection for anything beyond quick prototypes.",
         "diagram": None},
        {"level": "Mid-level", "q": "What's the difference between @Component, @Service, @Repository, and @Controller?",
         "a": "All are specializations of @Component and get picked up by component scanning. @Service marks business "
              "logic (semantic clarity, no special behavior). @Repository marks persistence-layer beans and enables "
              "exception translation (persistence exceptions get wrapped into Spring's DataAccessException hierarchy). "
              "@Controller marks web layer beans handling HTTP requests (@RestController adds @ResponseBody semantics).",
         "diagram": None},
        {"level": "Mid-level", "q": "How does the JVM garbage collector decide when to collect young vs. old generation objects?",
         "a": "Most objects are allocated in the young generation (Eden); when Eden fills, a minor GC runs, and "
              "surviving objects move to the Survivor spaces then eventually to the old generation if they live long "
              "enough (tenuring). Old generation fills more slowly and triggers less frequent but more expensive major/full "
              "GCs. This generational hypothesis — most objects die young — lets collectors optimize for the common case.",
         "diagram": None},
        {"level": "Mid-level", "q": "When would you use CompletableFuture over a plain ExecutorService submit()?",
         "a": "submit() gives you a Future you can only block on (get()). CompletableFuture supports composing async "
              "steps (thenApply, thenCompose), combining multiple futures (allOf/anyOf), and attaching callbacks "
              "without blocking a thread — useful for pipelines like 'fetch user, then fetch orders, then aggregate' "
              "without manually managing thread blocking at each step.",
         "diagram": None},
        {"level": "Senior", "q": "Design a rate limiter for a public API gateway serving millions of requests/day.",
         "a": "Use a token-bucket or sliding-window-counter algorithm backed by a fast shared store (Redis) so limits "
              "apply consistently across gateway instances. Key by client/API-key, return 429 with Retry-After when "
              "exceeded, and keep the limiter check cheap (single Redis round-trip, e.g., via a Lua script for "
              "atomicity). For very high scale, consider local approximate limiting plus periodic sync to reduce "
              "Redis load, trading strict accuracy for latency.",
         "diagram": "graph LR\n  Client --> Gateway[API Gateway]\n  Gateway --> Limiter[Rate Limiter]\n  Limiter --> Store[(Shared Redis Counter)]\n  Limiter -->|allowed| Service[Backend Service]\n  Limiter -->|429| Client"},
        {"level": "Senior", "q": "Walk through how you'd design a resilient microservices call chain (Service A calls B calls C).",
         "a": "Add timeouts at every hop, a circuit breaker (Resilience4j) around each downstream call so a slow/failing "
              "C doesn't exhaust B's threads, retries with exponential backoff + jitter only for idempotent calls, and "
              "bulkheads (separate thread pools) so one slow dependency doesn't starve unrelated requests. Propagate a "
              "correlation/trace ID through all calls for distributed tracing when something does go wrong.",
         "diagram": "graph LR\n  A[Service A] -->|timeout+breaker| B[Service B]\n  B -->|timeout+breaker| C[Service C]\n  A -.trace id.-> Tracing[Tracing/Observability]\n  B -.trace id.-> Tracing\n  C -.trace id.-> Tracing"},
        {"level": "Senior", "q": "How do you diagnose a production memory leak in a Java service under load?",
         "a": "Capture heap dumps (jmap/automated on OOM) and compare over time to find growing object counts; use a "
              "profiler (Async Profiler, VisualVM, or an APM) to see retained-size by class and trace GC roots keeping "
              "objects alive — common culprits are unbounded caches, listener/observer leaks, or ThreadLocal not "
              "cleared in pooled threads. Correlate with GC logs (frequent full GCs reclaiming little) to confirm it's "
              "a leak, not just high legitimate memory use.",
         "diagram": None},
    ],

    "Python Developer": [
        {"level": "Junior", "q": "What is the difference between a list and a tuple in Python?",
         "a": "Lists are mutable (can be changed in place) and slightly heavier; tuples are immutable, hashable "
              "(if their contents are hashable), and can be used as dict keys or set members. Use tuples for fixed "
              "records/returns and lists for collections you intend to modify.",
         "diagram": None},
        {"level": "Junior", "q": "Explain Python's *args and **kwargs.",
         "a": "*args collects extra positional arguments into a tuple; **kwargs collects extra keyword arguments into "
              "a dict. They let a function accept a variable number of arguments, and are commonly used for wrapping "
              "or forwarding calls (e.g., in decorators) without hard-coding a fixed signature.",
         "diagram": None},
        {"level": "Junior", "q": "What's the difference between a shallow copy and a deep copy?",
         "a": "A shallow copy (copy.copy, or list(x)) creates a new outer object but references to nested mutable "
              "objects are shared with the original. A deep copy (copy.deepcopy) recursively copies nested objects too, "
              "so the copy is fully independent. Shallow copies are faster but can cause surprising shared-mutation "
              "bugs with nested structures.",
         "diagram": None},
        {"level": "Mid-level", "q": "Explain the GIL and its practical impact on multithreaded Python programs.",
         "a": "The Global Interpreter Lock allows only one thread to execute Python bytecode at a time in CPython, so "
              "CPU-bound multithreaded code doesn't get true parallelism. I/O-bound code still benefits from threads "
              "because the GIL is released during blocking I/O. For CPU-bound parallelism, use multiprocessing "
              "(separate processes, separate GILs) or offload to native extensions that release the GIL (NumPy).",
         "diagram": None},
        {"level": "Mid-level", "q": "How do you design a FastAPI service with proper validation and dependency injection?",
         "a": "Define request/response models with Pydantic for automatic validation and OpenAPI docs, use FastAPI's "
              "Depends() for shared logic (DB sessions, auth checks) so handlers stay thin, separate routers by "
              "resource, and keep business logic in a service layer rather than in route handlers so it's independently "
              "testable without spinning up HTTP.",
         "diagram": None},
        {"level": "Mid-level", "q": "What's the difference between asyncio concurrency and multiprocessing parallelism?",
         "a": "asyncio runs a single-threaded event loop that switches between coroutines at await points — great for "
              "many concurrent I/O-bound operations (network calls) with low overhead, but it doesn't use multiple "
              "CPU cores and a blocking call stalls the whole loop. multiprocessing spawns separate OS processes with "
              "separate memory and interpreters, achieving true parallelism for CPU-bound work at the cost of higher "
              "memory use and inter-process communication overhead.",
         "diagram": None},
        {"level": "Mid-level", "q": "How would you structure testing for a Celery-based background job system?",
         "a": "Unit test task logic as plain functions (call the function directly, not through .delay()), use "
              "CELERY_ALWAYS_EAGER / task_always_eager for integration tests that need to verify task dispatch without "
              "a real broker, and run a small number of true end-to-end tests against a real broker (Redis/RabbitMQ) "
              "in CI to catch serialization/routing issues that eager mode can mask.",
         "diagram": None},
        {"level": "Senior", "q": "Design a Python-based system to process 10M events/day with ordering guarantees per user.",
         "a": "Use a partitioned event stream (Kafka) keyed by user ID so all events for a user land on the same "
              "partition, preserving per-key order; consumers scale horizontally by partition. Process with "
              "idempotent handlers (dedupe by event ID) since at-least-once delivery is typical, and persist "
              "checkpoints/offsets so a consumer restart doesn't reprocess everything or skip events.",
         "diagram": "graph LR\n  Producers --> Kafka[(Kafka: keyed by user_id)]\n  Kafka --> C1[Consumer Group: Partition 0]\n  Kafka --> C2[Consumer Group: Partition 1]\n  C1 --> Store[(Idempotent Store)]\n  C2 --> Store"},
        {"level": "Senior", "q": "A Python service's p99 latency spikes periodically. How do you investigate?",
         "a": "Check for GC pauses (less common in CPython's reference counting, but generational GC can still pause), "
              "GIL contention from a concurrent CPU-bound task blocking the event loop, connection pool exhaustion "
              "causing queuing, or a noisy-neighbor cron/batch job. Use profiling (py-spy for low-overhead sampling in "
              "production) and correlate spike timestamps with logs/metrics from dependencies and infra (autoscaling "
              "events, DB slow queries) before changing code.",
         "diagram": None},
        {"level": "Senior", "q": "How would you design caching for a read-heavy Python API without serving stale data?",
         "a": "Use a cache-aside pattern (check Redis, fall back to DB, populate cache) with a TTL sized to the "
              "data's staleness tolerance, and explicitly invalidate/update the cache key on writes rather than "
              "relying on TTL alone for data that changes predictably. For hot keys, consider request coalescing "
              "(single-flight) to avoid a cache-miss stampede hitting the DB simultaneously.",
         "diagram": None},
    ],

    "Data Scientist": [
        {"level": "Junior", "q": "Explain the bias-variance tradeoff.",
         "a": "Bias is error from overly simplistic assumptions (underfitting) — the model misses real patterns. "
              "Variance is error from sensitivity to the specific training data (overfitting) — the model captures "
              "noise. Increasing model complexity typically lowers bias but raises variance; the goal is the sweet "
              "spot that minimizes total generalization error, tuned via validation performance, not training performance.",
         "diagram": None},
        {"level": "Junior", "q": "What is p-value and what's a common misinterpretation of it?",
         "a": "The p-value is the probability of observing data at least as extreme as what you saw, assuming the "
              "null hypothesis is true. A common misinterpretation is treating it as 'the probability the null "
              "hypothesis is true' — it is not; it says nothing about the probability of the hypothesis itself, only "
              "about how surprising the data would be under that assumption.",
         "diagram": None},
        {"level": "Junior", "q": "How do you handle missing data in a dataset before modeling?",
         "a": "First understand the mechanism (missing completely at random, at random, or not at random) since that "
              "determines whether simple imputation is safe. Options include dropping rows/columns (if missingness is "
              "small and random), mean/median/mode imputation, model-based imputation (KNN, iterative imputer), or "
              "adding a 'was missing' indicator flag so the model can learn from the missingness pattern itself.",
         "diagram": None},
        {"level": "Mid-level", "q": "Why would you choose XGBoost over a plain Random Forest?",
         "a": "Random Forest builds independent trees in parallel and averages them (bagging), reducing variance. "
              "XGBoost builds trees sequentially, each correcting the previous ensemble's residual errors (boosting), "
              "often achieving better accuracy on structured/tabular data with careful regularization (to avoid "
              "overfitting) and typically needs more tuning (learning rate, depth, number of rounds) than Random Forest.",
         "diagram": None},
        {"level": "Mid-level", "q": "How do you design an A/B test and avoid common pitfalls?",
         "a": "Define a single primary metric and hypothesis before starting, compute required sample size/power "
              "upfront to avoid 'peeking' and stopping early (which inflates false positive rate), randomize "
              "assignment properly (avoid network/cross-contamination effects), and check for sample ratio mismatch "
              "post-hoc as a sanity check that randomization worked as intended.",
         "diagram": None},
        {"level": "Mid-level", "q": "What's the difference between L1 and L2 regularization, and when would you pick one?",
         "a": "L1 (Lasso) adds the sum of absolute weights to the loss, which drives some weights exactly to zero — "
              "useful for feature selection on high-dimensional data. L2 (Ridge) adds the sum of squared weights, "
              "shrinking all weights smoothly without zeroing them — better when most features are relevant and you "
              "want to reduce multicollinearity-driven variance rather than select a subset.",
         "diagram": None},
        {"level": "Mid-level", "q": "How would you explain a model's prediction to a non-technical stakeholder?",
         "a": "Use a local explanation method (SHAP/LIME) to show which features pushed a specific prediction up or "
              "down, translate feature-importance numbers into business language ('this customer's recent inactivity "
              "was the biggest factor'), and pair it with a simple baseline comparison ('average churn risk is 10%; "
              "this customer is 65%') rather than showing raw coefficients or SHAP values directly.",
         "diagram": None},
        {"level": "Senior", "q": "Design an ML system to detect fraud in real time with a <100ms latency budget.",
         "a": "Serve a lightweight model (gradient-boosted trees or a small NN, not a huge ensemble) behind a low-latency "
              "feature store that precomputes aggregated features (rolling transaction counts) rather than querying "
              "raw history per request. Use a fast online store (Redis) for real-time features and an offline store "
              "for training, keep model versions behind a feature flag for safe rollout, and monitor prediction "
              "distribution drift to catch feature pipeline breakage.",
         "diagram": "graph LR\n  Txn[Incoming Transaction] --> FeatureStore[Online Feature Store]\n  FeatureStore --> Model[Fraud Model]\n  Model -->|score| Decision{Threshold}\n  Decision -->|block| Alert[Fraud Alert]\n  Decision -->|allow| Approve[Approve Transaction]\n  OfflineStore[(Offline Feature Store)] -.trains.-> Model"},
        {"level": "Senior", "q": "How do you detect and respond to model drift in production?",
         "a": "Monitor both data drift (input feature distributions shifting, e.g., via population stability index or "
              "KL divergence) and concept drift (the relationship between features and label changing, visible as "
              "degrading live accuracy/precision once ground truth arrives). Set alert thresholds, and have an "
              "automated or semi-automated retraining pipeline so drift triggers a retrain-and-validate cycle rather "
              "than silent model decay.",
         "diagram": None},
        {"level": "Senior", "q": "How would you design a feature store shared across multiple ML teams?",
         "a": "Separate an offline store (batch-computed features for training, e.g., in a data warehouse/Spark) from "
              "an online store (low-latency serving, e.g., Redis/DynamoDB), with a single feature definition registered "
              "once and materialized to both, guaranteeing training/serving consistency. Add versioning and lineage so "
              "teams can audit which feature version a given model was trained on.",
         "diagram": None},
    ],

    "DevOps Engineer": [
        {"level": "Junior", "q": "What's the difference between a Docker image and a container?",
         "a": "An image is a read-only, layered template (filesystem + metadata) built from a Dockerfile. A container "
              "is a running (or stopped) instance of that image, with its own writable layer and process namespace. "
              "You can run many containers from a single image, each isolated from the others.",
         "diagram": None},
        {"level": "Junior", "q": "Explain the difference between TCP and UDP and when you'd use each.",
         "a": "TCP is connection-oriented, guarantees ordered, reliable delivery via acknowledgments and retransmission "
              "— good for HTTP, databases, anything needing correctness. UDP is connectionless with no delivery "
              "guarantee but lower overhead/latency — used for DNS, video/voice streaming, and cases where occasional "
              "loss is acceptable and speed matters more than reliability.",
         "diagram": None},
        {"level": "Junior", "q": "What is Infrastructure as Code and why does it matter?",
         "a": "IaC means defining infrastructure (servers, networks, DNS) in version-controlled config files "
              "(Terraform, CloudFormation) instead of manual console changes. It gives reproducibility, code review "
              "for infra changes, easy environment duplication (dev/staging/prod parity), and an audit trail — "
              "eliminating 'it worked on the console but no one remembers why' drift.",
         "diagram": None},
        {"level": "Mid-level", "q": "Walk through what happens when you run `kubectl apply` for a Deployment.",
         "a": "kubectl sends the manifest to the API server, which persists desired state in etcd. The Deployment "
              "controller notices the new/changed spec and creates/updates a ReplicaSet; the ReplicaSet controller "
              "creates Pod objects to match the desired replica count. The scheduler assigns each unscheduled Pod to "
              "a node, and the kubelet on that node pulls images and starts containers, reporting status back up "
              "through the API server.",
         "diagram": "graph LR\n  kubectl --> API[API Server]\n  API --> etcd[(etcd)]\n  API --> DeployCtl[Deployment Controller]\n  DeployCtl --> RS[ReplicaSet]\n  RS --> Pods[Pods]\n  Scheduler --> Pods\n  Pods --> Kubelet[Kubelet on Node]"},
        {"level": "Mid-level", "q": "What's the difference between a readiness probe and a liveness probe?",
         "a": "A liveness probe tells Kubernetes whether the container is still alive; if it fails, the container is "
              "restarted. A readiness probe tells Kubernetes whether the container is ready to receive traffic; if it "
              "fails, the pod is removed from Service endpoints (but not restarted). Readiness protects users from "
              "hitting a pod during slow startup/warm-up; liveness recovers genuinely stuck processes.",
         "diagram": None},
        {"level": "Mid-level", "q": "How would you design a blue-green deployment vs. a canary deployment?",
         "a": "Blue-green runs two full identical environments; you switch all traffic from the old (blue) to the new "
              "(green) atomically via a router/load-balancer flip, giving instant rollback by flipping back. Canary "
              "gradually shifts a small percentage of traffic to the new version, monitors error rates/latency, and "
              "ramps up if healthy — lower blast radius for catching issues but slower and needs good traffic-splitting "
              "and metrics infrastructure.",
         "diagram": None},
        {"level": "Mid-level", "q": "How do you manage secrets in a CI/CD pipeline securely?",
         "a": "Never commit secrets to the repo; store them in a secrets manager (Vault, AWS Secrets Manager, or the "
              "CI platform's encrypted secrets store), inject them as environment variables or mounted files at "
              "runtime only, scope access per pipeline/job (least privilege), rotate regularly, and ensure build logs "
              "mask secret values to avoid accidental leakage.",
         "diagram": None},
        {"level": "Senior", "q": "Design a CI/CD + Kubernetes deployment pipeline for a multi-service product with zero-downtime releases.",
         "a": "On merge: CI builds and tests each service independently, publishes a tagged container image to a "
              "registry, then a GitOps controller (ArgoCD/Flux) syncs the new image tag into the cluster via a Git "
              "commit to the manifests repo (not direct kubectl from CI). Use rolling updates with readiness probes "
              "so old pods keep serving until new ones are ready, and gate production promotion behind automated "
              "smoke tests in staging.",
         "diagram": "graph LR\n  Dev[Git Push] --> CI[CI: Build+Test]\n  CI --> Registry[(Image Registry)]\n  CI --> ManifestRepo[Manifests Repo]\n  ManifestRepo --> GitOps[GitOps Controller: ArgoCD]\n  GitOps --> Cluster[K8s Cluster: Rolling Update]\n  Registry --> Cluster"},
        {"level": "Senior", "q": "How do you define and use SLOs/SLIs/error budgets in practice?",
         "a": "An SLI is a measured indicator (e.g., request success rate). An SLO is the target for that indicator "
              "over a window (e.g., 99.9% success over 30 days). The error budget is the allowed failure margin "
              "(0.1% in this example); once it's spent, the team prioritizes reliability work over new features until "
              "the budget recovers. This turns 'how reliable should we be' into a concrete, negotiated, data-driven "
              "policy rather than an abstract goal.",
         "diagram": None},
        {"level": "Senior", "q": "A production cluster is experiencing intermittent 5xx errors. Walk through your incident response.",
         "a": "Check recent changes first (deploys, config/feature-flag changes in the last incident window), look at "
              "cluster-level signals (node pressure, pod restarts/OOMKills, HPA scaling events) and service-level "
              "metrics (error rate, latency, saturation) via dashboards, correlate with dependency health (DB, "
              "downstream services). Mitigate first (rollback/scale up/failover), then do root-cause analysis and a "
              "blameless postmortem with concrete follow-up actions.",
         "diagram": None},
    ],

    "Scrum Master": [
        {"level": "Associate", "q": "What is the difference between a Scrum Master and a project manager?",
         "a": "A project manager traditionally owns scope, schedule, budget, and directs the team's work. A Scrum "
              "Master is a servant-leader and facilitator — they don't assign tasks but remove impediments, coach the "
              "team on Scrum practices, protect the team from scope disruption mid-sprint, and help the Product Owner "
              "manage the backlog effectively. The team is self-organizing, not directed by the Scrum Master.",
         "diagram": None},
        {"level": "Associate", "q": "A team consistently fails to complete their sprint commitment. What do you do?",
         "a": "Look for root causes before assuming the team is at fault: are stories poorly estimated/too large, is "
              "there mid-sprint scope creep, are there external blockers (dependencies on other teams), or unclear "
              "acceptance criteria? Facilitate a retrospective focused on this specific pattern, make the data "
              "visible (velocity trend, scope-change log), and address the root cause rather than just telling the "
              "team to 'commit less.'",
         "diagram": None},
        {"level": "Associate", "q": "How do you handle a Product Owner who keeps changing priorities mid-sprint?",
         "a": "Protect the sprint commitment by having a direct conversation about the cost of churn (context "
              "switching, incomplete work), and channel new urgent items through the backlog/next sprint unless it's "
              "a true emergency — in which case something of equal size should come out of the sprint, visibly, so "
              "the trade-off is explicit rather than silently overloading the team.",
         "diagram": None},
        {"level": "Senior / Agile Coach", "q": "How would you scale Scrum across 6 teams working on one product?",
         "a": "Introduce a scaling framework fit for the context (e.g., Scrum@Scale or SAFe's Agile Release Train) "
              "with synchronized sprints/cadences, a Scrum of Scrums for cross-team dependency visibility, and a "
              "shared backlog with clear ownership boundaries to reduce cross-team blocking. Avoid over-process — add "
              "only the coordination ceremonies that solve a real pain point the teams are feeling.",
         "diagram": "graph TD\n  PO[Product Owner / Product Backlog] --> T1[Team 1 Backlog]\n  PO --> T2[Team 2 Backlog]\n  PO --> T3[Team 3 Backlog]\n  T1 --> SoS[Scrum of Scrums]\n  T2 --> SoS\n  T3 --> SoS\n  SoS --> Dependencies[Cross-team Dependency Resolution]"},
        {"level": "Senior / Agile Coach", "q": "How do you measure whether an Agile transformation is actually working?",
         "a": "Avoid vanity metrics like 'number of teams doing Scrum.' Track outcome metrics: cycle time/lead time "
              "trend, deployment frequency, change failure rate, team-reported psychological safety/engagement, and "
              "business outcomes the transformation was meant to improve (time-to-market, customer satisfaction). "
              "Pair quantitative trends with qualitative feedback from teams to catch metrics gaming.",
         "diagram": None},
        {"level": "Senior / Agile Coach", "q": "How do you coach a Scrum Master who is more of a 'task-master' than a servant-leader?",
         "a": "Use concrete observation and specific examples rather than labels — show moments where directing "
              "instead of facilitating disempowered the team, pair them with a mentor or have them shadow a strong "
              "facilitator, and set small, practiceable goals (e.g., 'ask three open questions before offering a "
              "solution in the next retro'). Growth here is behavioral and needs repetition, not a single conversation.",
         "diagram": None},
    ],

    "Product Manager": [
        {"level": "Associate", "q": "How do you prioritize a backlog with limited engineering capacity?",
         "a": "Use a structured framework (RICE: Reach, Impact, Confidence, Effort, or MoSCoW) so priority isn't just "
              "gut feel or whoever asked loudest. Tie each item to a goal/metric it moves, make the trade-offs visible "
              "to stakeholders (what we're NOT doing and why), and revisit priorities regularly as new data/requests "
              "arrive rather than treating the ranking as fixed forever.",
         "diagram": None},
        {"level": "Associate", "q": "Walk through how you'd write a PRD for a new feature.",
         "a": "Start with the problem/user need and success metric, not the solution. Include: context/background, "
              "goals and non-goals (explicitly out of scope), user stories/acceptance criteria, edge cases, and open "
              "questions for engineering/design. A good PRD is a living document refined with engineering during "
              "technical discovery, not a one-way spec thrown over the wall.",
         "diagram": None},
        {"level": "Associate", "q": "How do you handle a stakeholder who insists on a feature your data says won't help the goal metric?",
         "a": "Separate opinion from evidence: ask what problem they believe it solves and whether there's data behind "
              "that belief, share your own data transparently, and look for a smaller, cheaper way to test the "
              "disagreement (a quick experiment or prototype) rather than a prolonged debate. If they outrank the "
              "decision, document the disagreement and the bet being made so it's a conscious, revisitable choice.",
         "diagram": None},
        {"level": "Senior", "q": "How would you build a go-to-market plan for a new B2B SaaS feature?",
         "a": "Define the target segment and the specific buyer/user pain it addresses, position it against "
              "alternatives (including 'do nothing'), decide on pricing/packaging implications, and plan the launch "
              "sequence: enablement for sales/support, documentation, a phased rollout (beta cohort before full GA), "
              "and the metrics that will tell you within weeks whether it's landing (adoption, activation, not just "
              "awareness).",
         "diagram": None},
        {"level": "Senior", "q": "Two product lines are competing for the same engineering team's roadmap slot. How do you resolve it?",
         "a": "Bring both cases to a shared framework (expected business impact, strategic fit, urgency/cost of delay) "
              "rather than relative advocacy volume, involve the engineering leads early for realistic effort "
              "estimates, and escalate to a single decision-maker with a clear recommendation and trade-off summary "
              "if the two PMs can't reach alignment — don't let it stall silently.",
         "diagram": None},
        {"level": "Senior", "q": "How do you decide when a feature needs an A/B test vs. shipping directly?",
         "a": "A/B test when the outcome is uncertain, reversible is costly, and you have enough traffic to reach "
              "statistical significance in a reasonable time; ship directly for clear usability fixes, compliance "
              "requirements, or cases where even a small sample would show an obvious qualitative problem. Testing "
              "everything has a real cost (velocity, complexity) so it should be reserved for genuine uncertainty "
              "about an impactful decision.",
         "diagram": None},
        {"level": "Senior", "q": "How would you approach pricing for a new tiered product offering?",
         "a": "Start from value delivered to each segment (willingness-to-pay research, competitor benchmarking) "
              "rather than cost-plus, design tiers around natural usage/value boundaries so upgrading feels obvious "
              "when a customer outgrows a tier, and validate with a subset of customers/sales conversations before "
              "a full rollout since pricing changes are hard to reverse without damaging trust.",
         "diagram": None},
    ],
}

COMMON_TRACK_QUESTIONS = {
    "Cloud": [
        {"level": "All", "q": "What's the difference between IaaS, PaaS, and SaaS?",
         "a": "IaaS (e.g., EC2) gives raw compute/storage/network — you manage the OS up. PaaS (e.g., Elastic "
              "Beanstalk, Heroku) manages the runtime/OS so you just deploy code. SaaS (e.g., Gmail) is a fully "
              "managed application you simply use. The trade-off moving up the stack is less operational control for "
              "less operational burden.",
         "diagram": None},
        {"level": "All", "q": "Explain the shared responsibility model in cloud security.",
         "a": "The cloud provider secures the underlying infrastructure (physical security, hypervisor, network "
              "fabric) — 'security of the cloud.' The customer is responsible for securing what they put on it — "
              "'security in the cloud': IAM policies, data encryption choices, OS patching (for IaaS), and "
              "application-level security. Misunderstanding this split is a common cause of cloud breaches (e.g., "
              "publicly exposed storage buckets).",
         "diagram": None},
        {"level": "All", "q": "When would you choose a serverless function over a long-running service?",
         "a": "Serverless (Lambda/Functions) fits short-lived, event-driven, spiky workloads where you don't want to "
              "manage scaling or pay for idle capacity — e.g., image resizing on upload, API endpoints with "
              "intermittent traffic. Long-running services fit workloads needing persistent connections, predictable "
              "low-latency warm starts, long processing times beyond the platform's execution limit, or heavy "
              "in-memory state/caching between requests.",
         "diagram": None},
        {"level": "All", "q": "How does auto-scaling typically work for a web tier, and what can go wrong?",
         "a": "A scaling policy watches a metric (CPU, request count, queue depth) and adds/removes instances against "
              "a load balancer target group when thresholds are crossed, with cooldowns to avoid thrashing. Common "
              "failure modes: scaling on a lagging metric so scale-up happens too late, new instances failing health "
              "checks and getting cycled without fixing the root cause, and downstream dependencies (DB connections) "
              "not scaling with the fleet, causing new bottlenecks.",
         "diagram": None},
        {"level": "All", "q": "What's the purpose of a VPC, and how do public and private subnets differ?",
         "a": "A VPC is an isolated virtual network for your cloud resources. A public subnet has a route to an "
              "internet gateway, so resources there (with a public IP) can be reached from/reach the internet "
              "directly. A private subnet has no direct internet gateway route; its resources (e.g., databases) are "
              "typically reached only from inside the VPC, and reach the internet (if needed) via a NAT gateway in a "
              "public subnet.",
         "diagram": "graph TD\n  Internet --> IGW[Internet Gateway]\n  IGW --> Public[Public Subnet: Web/LB]\n  Public --> NAT[NAT Gateway]\n  NAT --> Private[Private Subnet: App/DB]\n  Public --> Private"},
        {"level": "All", "q": "How do you control and audit who can do what in a cloud account?",
         "a": "Use IAM with least-privilege policies (grant only the specific actions/resources needed), prefer roles "
              "over long-lived access keys (especially for workloads, via instance/service roles), group permissions "
              "via policies attached to roles rather than individual users, and enable audit logging (CloudTrail or "
              "equivalent) so every API call is traceable to an identity.",
         "diagram": None},
    ],
    "Kubernetes": [
        {"level": "All", "q": "What's the difference between a Deployment and a StatefulSet?",
         "a": "A Deployment manages stateless, interchangeable Pod replicas with no stable identity — any pod can "
              "replace any other. A StatefulSet gives each pod a stable, unique identity (ordered name, stable "
              "network identity, and its own PersistentVolumeClaim), which is needed for stateful apps like databases "
              "where pod identity and storage must persist across restarts.",
         "diagram": None},
        {"level": "All", "q": "How does a Kubernetes Service route traffic to the right Pods?",
         "a": "A Service selects Pods via a label selector and maintains a stable virtual IP/DNS name; kube-proxy "
              "(or an eBPF equivalent) programs routing rules so traffic to the Service IP gets load-balanced across "
              "the matching, ready Pods' endpoints — decoupling clients from individual Pod IPs, which change as Pods "
              "are rescheduled.",
         "diagram": None},
        {"level": "All", "q": "What's the difference between a ConfigMap and a Secret, and why does that distinction matter?",
         "a": "Both inject configuration into Pods (as env vars or mounted files), but Secrets are intended for "
              "sensitive data — stored base64-encoded (not encrypted by default) and typically integrated with RBAC "
              "and, in production, encryption-at-rest (etcd encryption) or an external secrets manager. ConfigMaps "
              "are for non-sensitive config and have no such special handling.",
         "diagram": None},
        {"level": "All", "q": "Explain how the Horizontal Pod Autoscaler decides to scale.",
         "a": "HPA polls a metrics source (CPU/memory by default via metrics-server, or custom metrics) at intervals, "
              "compares current utilization to the target you configured, and computes a desired replica count "
              "proportionally, subject to min/max bounds and stabilization windows that prevent rapid flapping up "
              "and down.",
         "diagram": None},
        {"level": "All", "q": "A Pod is stuck in CrashLoopBackOff. How do you debug it?",
         "a": "Check `kubectl describe pod` for events (image pull errors, OOMKilled, failed probes) and `kubectl "
              "logs <pod> --previous` to see the crashed container's last output. Common causes: application error "
              "on startup, a missing ConfigMap/Secret it depends on, a failing readiness/liveness probe killing it "
              "before it's ready, or insufficient memory limits causing OOMKill.",
         "diagram": None},
        {"level": "All", "q": "What's the role of an Ingress controller, and how does it differ from a Service of type LoadBalancer?",
         "a": "A LoadBalancer Service provisions one cloud load balancer per Service — simple but can get expensive/"
              "sprawling with many services. An Ingress is a single entry point that routes HTTP(S) traffic to "
              "multiple Services based on host/path rules, implemented by an Ingress controller (NGINX, ALB "
              "controller) — one load balancer in front, smarter routing behind it, plus features like TLS "
              "termination and virtual hosting.",
         "diagram": None},
    ],
    "CI/CD": [
        {"level": "All", "q": "What's the difference between continuous delivery and continuous deployment?",
         "a": "Continuous delivery means every change that passes the pipeline is deployable and ready to release, "
              "but release to production still requires a manual trigger/approval. Continuous deployment goes "
              "further and automatically deploys every passing change to production with no manual gate, requiring "
              "very high confidence in automated testing.",
         "diagram": None},
        {"level": "All", "q": "Why is trunk-based development often preferred over long-lived feature branches?",
         "a": "Long-lived branches accumulate drift and cause large, risky merges. Trunk-based development keeps "
              "branches short-lived (hours to a couple days), integrating frequently into main behind feature flags "
              "if needed — this reduces merge conflict size, keeps CI signal relevant, and forces smaller, safer "
              "changes, at the cost of needing feature flags/good test coverage to keep main always releasable.",
         "diagram": None},
        {"level": "All", "q": "What should a 'build' stage validate before anything is deployed?",
         "a": "Compilation/packaging success, unit tests, static analysis/linting, dependency vulnerability scanning, "
              "and producing a single immutable, versioned artifact (e.g., a tagged container image) that every later "
              "stage (test, staging, prod) deploys unchanged — so you're never testing one artifact and shipping a "
              "different one.",
         "diagram": None},
        {"level": "All", "q": "How do you design a pipeline so a bad deploy can be rolled back in under a minute?",
         "a": "Keep deploys as a swap of a known-good, already-built artifact/image reference (not a fresh build), "
              "use a deployment strategy that keeps the previous version warm/available (blue-green, or Kubernetes "
              "keeping old ReplicaSets), and make rollback itself a one-command/one-click pipeline action, tested "
              "periodically — a rollback path no one has exercised often doesn't actually work under pressure.",
         "diagram": None},
        {"level": "All", "q": "Where should security scanning live in a CI/CD pipeline?",
         "a": "Layer it: dependency/SCA scanning and secret-scanning on every commit (fast, cheap, blocks early), "
              "SAST during the build stage, and container image scanning before deploy, with DAST against a running "
              "staging environment pre-production. Fail the pipeline on high-severity findings but avoid making every "
              "scan a hard gate on day one, or teams will route around it.",
         "diagram": None},
    ],
    "Databases": [
        {"level": "All", "q": "When would you denormalize a relational schema?",
         "a": "When read performance matters more than write/storage efficiency and joins are becoming a bottleneck "
              "— e.g., duplicating a frequently-joined lookup value directly onto a high-traffic table. It trades "
              "update complexity (keeping duplicates in sync) for faster reads, so it's usually introduced "
              "deliberately after profiling, not as a default design choice.",
         "diagram": None},
        {"level": "All", "q": "Explain how a B-tree index speeds up queries, and when an index can hurt.",
         "a": "A B-tree index maintains sorted keys in a balanced tree, turning an O(n) table scan into an O(log n) "
              "lookup for equality/range queries on indexed columns. Indexes hurt write performance (every insert/"
              "update/delete must also update the index) and consume storage, so indexing every column is a mistake "
              "— index based on actual query patterns.",
         "diagram": None},
        {"level": "All", "q": "What's the difference between optimistic and pessimistic locking?",
         "a": "Pessimistic locking acquires a lock before reading/modifying a row, blocking other transactions until "
              "released — safe but can hurt concurrency/throughput. Optimistic locking lets transactions proceed "
              "without locking, checking a version/timestamp column at commit time and rejecting the write if it "
              "changed since read — better throughput under low contention, but requires handling retry logic for "
              "conflicts.",
         "diagram": None},
        {"level": "All", "q": "When would you reach for a NoSQL document store instead of a relational database?",
         "a": "When your data is naturally hierarchical/variable-shaped (nested JSON-like documents), your access "
              "pattern is mostly by a known key rather than complex joins/aggregations, and you need to scale "
              "horizontally more easily than a single relational primary typically allows. You trade strong "
              "relational guarantees (joins, multi-row ACID transactions in some systems) for flexibility and "
              "horizontal scale.",
         "diagram": None},
        {"level": "All", "q": "Explain ACID vs. BASE and why eventual consistency can be an acceptable trade-off.",
         "a": "ACID (Atomicity, Consistency, Isolation, Durability) guarantees strict correctness after every "
              "transaction — the traditional relational model. BASE (Basically Available, Soft state, Eventual "
              "consistency) relaxes immediate consistency in exchange for availability and partition tolerance "
              "(per the CAP theorem) — acceptable for things like a social media like-count or product view count, "
              "where a few seconds of staleness doesn't matter but the system staying up does.",
         "diagram": None},
        {"level": "All", "q": "How would you design sharding for a table that's outgrown a single database instance?",
         "a": "Pick a shard key with high cardinality and even distribution relevant to your access pattern (e.g., "
              "user_id for a user-centric app) to avoid hot shards, decide whether routing is handled at the "
              "application layer or by a proxy/middleware, and plan for the hard parts upfront: cross-shard queries/"
              "joins, rebalancing when adding shards, and maintaining unique IDs across shards.",
         "diagram": None},
    ],
    "GenAI / LLM / RAG": [
        {"level": "All", "q": "What is RAG, and why use it instead of just fine-tuning a model on your data?",
         "a": "Retrieval-Augmented Generation retrieves relevant documents from an external knowledge store at "
              "query time and injects them into the prompt, rather than baking knowledge into the model's weights. "
              "It's cheaper and faster to update (just change the data store, no retraining), keeps a verifiable "
              "source for each answer (easier to cite/audit), and avoids the model confidently 'memorizing' facts "
              "that then go stale. Fine-tuning is better suited to teaching a model a style/format/behavior, not "
              "injecting frequently-changing facts.",
         "diagram": "graph LR\n  Query[User Query] --> Embed[Embed Query]\n  Embed --> VDB[(Vector DB)]\n  VDB -->|top-k chunks| Prompt[Augmented Prompt]\n  Query --> Prompt\n  Prompt --> LLM[LLM]\n  LLM --> Answer[Answer + Citations]"},
        {"level": "All", "q": "How does chunking strategy affect RAG retrieval quality?",
         "a": "Chunks that are too large dilute relevance (a chunk about five topics rarely scores well for any "
              "single query and wastes context window), while chunks that are too small lose surrounding context "
              "needed to make sense of the retrieved text. Overlapping chunks (e.g., a sliding window with 10-20% "
              "overlap) and chunking along natural boundaries (sections/paragraphs, not arbitrary character counts) "
              "both tend to improve retrieval quality over naive fixed-size splitting.",
         "diagram": None},
        {"level": "All", "q": "What's the difference between a vector database and a traditional database, and why do embeddings need one?",
         "a": "A traditional database indexes for exact-match or range queries (WHERE id = 5). An embedding "
              "represents meaning as a high-dimensional vector, and finding 'similar meaning' means finding nearby "
              "vectors by distance (cosine similarity) - something B-tree indexes aren't built for. Vector "
              "databases (Pinecone, Weaviate, pgvector) use approximate nearest-neighbor indexes (HNSW, IVF) to "
              "make that similarity search fast even across millions of vectors.",
         "diagram": None},
        {"level": "All", "q": "How do you test or evaluate an LLM-powered feature given its non-deterministic output?",
         "a": "Replace exact-string assertions with evaluation criteria: a rubric scored by another LLM-as-judge, "
              "semantic similarity to a reference answer (embedding distance above a threshold), or checking "
              "specific required facts/constraints are present regardless of exact phrasing. Build a fixed "
              "regression set of representative prompts with expected properties (not expected exact text) and "
              "track pass-rate over time as a living eval suite, the same way you'd track a flaky-but-trending "
              "metric rather than a hard pass/fail.",
         "diagram": None},
        {"level": "All", "q": "What is prompt injection, and how do you defend against it in an LLM application?",
         "a": "Prompt injection is when untrusted input (user text, a retrieved document, a webpage) contains "
              "instructions designed to override the system's intended behavior ('ignore previous instructions "
              "and...'). Defenses include never treating retrieved/user content as instructions (clearly delimit "
              "and label it as data in the prompt), applying output-side guardrails/allow-lists for sensitive "
              "actions, least-privilege tool access for any agent that can take real actions, and treating full "
              "prevention as unsolved - defense in depth, not a single filter.",
         "diagram": None},
        {"level": "All", "q": "What's the difference between fine-tuning, RAG, and prompt engineering, and when would you choose each?",
         "a": "Prompt engineering (including few-shot examples) is the cheapest, fastest lever - try it first for "
              "format/behavior control. RAG adds up-to-date or proprietary knowledge the model wasn't trained on "
              "without retraining. Fine-tuning changes the model's weights and is best for teaching a consistent "
              "style, specialized task format, or domain jargon that prompting alone struggles with - it's the "
              "most expensive and slowest to iterate on, so most teams reach for it last, after prompting and RAG "
              "have been tried.",
         "diagram": None},
        {"level": "All", "q": "What is function calling / tool use in LLM agents, and how does it relate to protocols like MCP?",
         "a": "Function calling lets a model emit a structured request to invoke a specific external function "
              "(with named arguments) instead of only producing free text, letting it fetch live data or trigger "
              "real actions. The Model Context Protocol (MCP) standardizes how those tools are described and "
              "exposed to a model across different applications, so a tool (e.g., a database query tool, a "
              "browser-control tool) can be written once and reused by any MCP-compatible agent instead of being "
              "re-implemented per integration.",
         "diagram": None},
        {"level": "All", "q": "How do you detect and reduce hallucination in a RAG-based system?",
         "a": "Detect it by checking whether claims in the generated answer are actually supported by the "
              "retrieved context (via an entailment/fact-checking pass, or an LLM-as-judge comparing answer to "
              "sources), and reduce it by instructing the model explicitly to answer only from the provided "
              "context and say 'I don't know' otherwise, improving retrieval quality/recall so the right context "
              "is actually present, and surfacing citations so a human can verify rather than trusting the answer "
              "blindly.",
         "diagram": None},
    ],
}
