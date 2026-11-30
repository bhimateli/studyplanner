"""
Cross-role tracks required for every designation: Cloud, Kubernetes, CI/CD, Databases.
These rotate into every weekly schedule regardless of role.
"""

COMMON_TRACKS = {
    "Cloud": {
        "icon": "☁️",
        "topics": [
            "Core cloud concepts (regions/AZs, IAM, shared responsibility model)",
            "Compute services (EC2/VMs, autoscaling groups)",
            "Storage & databases overview (S3/Blob, managed DB services)",
            "Networking basics (VPC, subnets, security groups, load balancers)",
            "Serverless (Lambda/Functions, API Gateway)",
            "Cost management & tagging strategy",
            "Cloud security basics (KMS, encryption, least privilege)",
        ],
    },
    "Kubernetes": {
        "icon": "☸️",
        "topics": [
            "Core objects: Pods, Deployments, ReplicaSets, Services",
            "ConfigMaps & Secrets",
            "Helm charts & templating",
            "Scaling & autoscaling (HPA/VPA, cluster autoscaler)",
            "Networking & Ingress controllers",
            "Storage (PV/PVC, StorageClasses)",
            "Troubleshooting (describe/logs/events, readiness vs liveness probes)",
        ],
    },
    "CI/CD": {
        "icon": "🔁",
        "topics": [
            "Pipeline concepts: build, test, package, deploy",
            "Git branching strategies (trunk-based, GitFlow)",
            "Pipeline tools (Jenkins, GitHub Actions, GitLab CI)",
            "Deployment strategies (blue-green, canary, rolling)",
            "Artifact management (Docker registries, package repos)",
            "Pipeline security (secrets handling, SAST/dependency scanning)",
        ],
    },
    "Databases": {
        "icon": "🗄️",
        "topics": [
            "SQL fundamentals & query optimization",
            "Schema design & normalization",
            "Indexing & query performance",
            "Transactions & ACID vs. BASE",
            "NoSQL concepts (document, key-value, column-family)",
            "Replication, sharding & basic DB administration",
        ],
    },
    "GenAI / LLM / RAG": {
        "icon": "🤖",
        "topics": [
            "LLM fundamentals (tokens, context window, prompting basics)",
            "Embeddings & vector databases",
            "RAG architecture (chunking, retrieval, re-ranking)",
            "Prompt engineering & evaluation",
            "Fine-tuning vs. RAG vs. prompting trade-offs",
            "Testing & evaluating LLM applications (hallucination, guardrails)",
            "AI agents & tool use (function calling, MCP)",
            "Responsible AI basics for LLM apps (bias, safety, prompt injection)",
        ],
    },
}

COMMON_TRACK_NAMES = list(COMMON_TRACKS.keys())
