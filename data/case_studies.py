"""
Case studies per role: realistic scenarios used for weekly deep-dive practice.
Each entry: {"level": str, "title": str, "scenario": str, "tasks": [str,...], "discussion": [str,...]}
"""

CASE_STUDIES = {
    "QA Automation Engineer": [
        {"level": "Junior", "title": "Flaky Login Test",
         "scenario": "Your automated login test passes locally but fails intermittently (~1 in 5 runs) in CI with "
                      "'element not found' errors, even though the login page works fine manually.",
         "tasks": [
             "List at least 4 possible root causes for this flakiness.",
             "Propose the specific wait strategy you'd apply and why.",
             "Describe how you'd prove your fix actually worked rather than just 'seemed to help'.",
         ],
         "discussion": [
             "Is it an environment-speed difference (CI slower than local) vs. a genuine race condition in the app?",
             "How do you distinguish framework flakiness from a real, intermittent application bug?",
         ]},
        {"level": "Mid-level / SDET", "title": "API Automation for a Checkout Flow",
         "scenario": "You're asked to automate testing for a multi-step checkout API (cart -> apply discount -> "
                      "payment -> order confirmation) used by both a web and mobile client.",
         "tasks": [
             "Design the test data strategy (what needs to be seeded/cleaned up between runs).",
             "Identify which steps need negative-path coverage and give 2 examples each.",
             "Decide what belongs in a fast pre-merge suite vs. a nightly suite.",
         ],
         "discussion": [
             "How would contract testing reduce risk here if the mobile and web teams consume this API differently?",
             "What would you validate about idempotency if the payment step is retried after a timeout?",
         ]},
        {"level": "Senior", "title": "Framework Overhaul for a Legacy Test Suite",
         "scenario": "You inherit a 2-year-old Selenium suite with 1,200 tests, no clear architecture, heavy "
                      "duplication, hard-coded waits, and a 40% flake rate. Leadership wants it reliable within one "
                      "quarter without halting feature delivery.",
         "tasks": [
             "Outline a phased plan (don't propose a full rewrite from scratch).",
             "Define the metrics you'd track weekly to show progress to leadership.",
             "Decide which tests to delete vs. refactor vs. rewrite, and your criteria for each bucket.",
         ],
         "discussion": [
             "How do you keep the team shipping features while also fixing the suite?",
             "What governance would you add so the suite doesn't decay again in a year?",
         ]},
        {"level": "Lead", "title": "Release Readiness Under Pressure",
         "scenario": "Two days before a major release, your regression suite shows 6 failing tests in a "
                      "non-critical reporting module. The business wants to ship on schedule.",
         "tasks": [
             "Describe the risk assessment you'd walk through before recommending go/no-go.",
             "Explain how you'd communicate the trade-off to business stakeholders.",
             "Describe your rollback/monitoring plan if you do recommend shipping.",
         ],
         "discussion": [
             "How do you avoid QA being seen as either 'the blocker' or 'the rubber stamp'?",
             "What would change your answer if the failing module were billing instead of reporting?",
         ]},
        {"level": "Architect", "title": "Unifying Test Platforms After a Merger",
         "scenario": "Your company acquired another and now has two incompatible test automation ecosystems "
                      "(different languages, frameworks, CI tools) across 15 teams that need to converge within a year.",
         "tasks": [
             "Propose a migration strategy (big-bang vs. incremental) and justify it.",
             "Define what a shared platform should standardize vs. leave team-specific.",
             "Describe how you'd get buy-in from teams attached to their existing tooling.",
         ],
         "discussion": [
             "How do you handle a team that argues their existing stack is objectively better and refuses to migrate?",
             "What's your fallback if the unified platform's adoption stalls after 6 months?",
         ]},
    ],
    "Java Developer": [
        {"level": "Mid-level", "title": "Designing an Order Service", "scenario":
            "Design a Spring Boot service that accepts orders, reserves inventory, and charges payment, where the "
            "inventory and payment systems are separate microservices.",
         "tasks": [
             "Decide how to handle partial failure (inventory reserved but payment fails).",
             "Choose between synchronous REST calls and an event-driven saga, and justify it.",
             "Define the API contract for the order creation endpoint.",
         ],
         "discussion": [
             "How would you guarantee the order isn't double-charged if the client retries the request?",
             "What would you monitor to catch a stuck saga in production?",
         ]},
        {"level": "Senior", "title": "Diagnosing a Slow Endpoint", "scenario":
            "A /search endpoint that used to respond in 100ms now takes 3-4 seconds under normal load, with no "
            "recent code deploys.",
         "tasks": [
             "List the first 5 things you'd check, in order.",
             "Explain how you'd confirm whether it's a DB, JVM/GC, or downstream dependency issue.",
             "Describe your mitigation vs. root-cause-fix plan.",
         ],
         "discussion": [
             "How would your approach differ if the slowdown correlated exactly with a traffic increase vs. not?",
         ]},
    ],
    "Python Developer": [
        {"level": "Mid-level", "title": "FastAPI Service Under Increasing Load", "scenario":
            "Your FastAPI service, backed by a Postgres database, starts timing out as traffic grows from 50 to "
            "500 requests/second.",
         "tasks": [
             "Identify likely bottlenecks (app, DB, or infra) and how you'd confirm each.",
             "Propose at least 2 concrete fixes with their trade-offs.",
             "Explain how connection pooling factors into your diagnosis.",
         ],
         "discussion": [
             "Would moving blocking DB calls to async change anything here, and why or why not?",
         ]},
        {"level": "Senior", "title": "Migrating a Monolith's Background Jobs", "scenario":
            "A Django monolith runs all background work (emails, reports, data syncs) as synchronous code inside "
            "web requests, causing timeouts during peak hours.",
         "tasks": [
             "Design the migration to an async task queue (Celery/RQ) with minimal risk.",
             "Decide how you'd prioritize which jobs to migrate first.",
             "Describe how you'd ensure no jobs are silently lost during the transition.",
         ],
         "discussion": [
             "How would you handle a task that must run exactly once (e.g., charging a customer)?",
         ]},
    ],
    "Data Scientist": [
        {"level": "Mid-level", "title": "Churn Model with Suspiciously High Accuracy", "scenario":
            "Your churn prediction model shows 98% accuracy on the test set, but the business reports it's not "
            "catching real churners in production.",
         "tasks": [
             "List what you'd check for data leakage or evaluation flaws.",
             "Explain why accuracy alone is misleading here and what metric you'd use instead.",
             "Describe how you'd validate the model against a true production holdout.",
         ],
         "discussion": [
             "What's a common source of label leakage in churn-style problems specifically?",
         ]},
        {"level": "Senior", "title": "Productionizing a Recommendation Model", "scenario":
            "A notebook-trained recommendation model performs well offline, but the team has no plan for serving "
            "it, monitoring it, or retraining it as user behavior shifts.",
         "tasks": [
             "Design the end-to-end serving architecture (online vs. offline components).",
             "Define the monitoring signals that would catch model degradation.",
             "Propose a retraining cadence and trigger strategy.",
         ],
         "discussion": [
             "How would you A/B test the new model against the current production recommender fairly?",
         ]},
    ],
    "DevOps Engineer": [
        {"level": "Mid-level", "title": "CI Pipeline Taking 45 Minutes", "scenario":
            "Your team's CI pipeline now takes 45 minutes per run, up from 8 minutes six months ago, slowing down "
            "every PR.",
         "tasks": [
             "Describe how you'd profile the pipeline to find the slowest stages.",
             "Propose at least 3 concrete optimizations (caching, parallelization, etc.).",
             "Explain how you'd prevent this regression from creeping back in.",
         ],
         "discussion": [
             "How would you balance pipeline speed against thoroughness of testing?",
         ]},
        {"level": "Senior", "title": "Designing Multi-Region Failover", "scenario":
            "Your product currently runs in a single AWS region and had a multi-hour outage during a regional "
            "disruption. Leadership wants multi-region resilience.",
         "tasks": [
             "Propose an active-passive vs. active-active strategy and justify your choice.",
             "Identify the hardest technical problem (likely data replication/consistency) and how you'd approach it.",
             "Describe your failover testing strategy (how do you know failover actually works before you need it?).",
         ],
         "discussion": [
             "What's the cost/complexity trade-off leadership needs to understand before committing to this?",
         ]},
    ],
    "Scrum Master": [
        {"level": "Associate", "title": "A Team Stuck in Constant Firefighting", "scenario":
            "Your team's sprints are repeatedly derailed by urgent production issues, leaving little room for "
            "planned backlog work.",
         "tasks": [
             "Propose a structural change (not just 'try harder') to protect planned work.",
             "Describe how you'd make the cost of interruptions visible to stakeholders.",
         ],
         "discussion": [
             "When does it make sense to formally split capacity (e.g., a rotating support role) vs. keep the team unified?",
         ]},
        {"level": "Senior / Agile Coach", "title": "Resistance to Agile Adoption", "scenario":
            "You're coaching a traditionally waterfall department into Scrum, but senior engineers see it as "
            "'just more meetings' and are quietly disengaging.",
         "tasks": [
             "Describe how you'd diagnose whether the resistance is about Scrum itself or how it was introduced.",
             "Propose a plan to rebuild buy-in without mandating compliance top-down.",
         ],
         "discussion": [
             "How do you tell the difference between healthy skepticism worth listening to and resistance to change itself?",
         ]},
    ],
    "Product Manager": [
        {"level": "Associate", "title": "A Feature Nobody Is Using", "scenario":
            "A feature your team shipped three months ago, expected to drive engagement, has near-zero adoption.",
         "tasks": [
             "Describe how you'd investigate why (discovery, not just intuition).",
             "Decide between iterating, repositioning, or sunsetting the feature, and how you'd justify that call.",
         ],
         "discussion": [
             "How would you communicate this outcome to the stakeholders who championed the original idea?",
         ]},
        {"level": "Senior", "title": "Entering a New Market Segment", "scenario":
            "Leadership wants your product to expand into a new customer segment (e.g., enterprise) that has "
            "different needs than your current core users.",
         "tasks": [
             "Describe your discovery approach for validating demand before committing roadmap.",
             "Identify the biggest likely tension between serving the new segment and your existing users.",
             "Propose how you'd sequence the roadmap to de-risk the bet.",
         ],
         "discussion": [
             "How would you decide if/when to say no to this expansion if early signals are weak?",
         ]},
    ],
}
