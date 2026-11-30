"""
Generates a day-by-day study plan given a role, level, employment status, start date and plan length.

Employment status drives which hours are available each day:
  - "working": weekdays only 06:00-10:00 and 19:00-22:00 (10:00-19:00 is blocked by the job);
               weekends are fully free 06:00-22:00 (lighter load than a laid-off profile).
  - "free":    every day 06:00-22:00 (laid-off / between jobs / full-time prep).

Each day is built from a session template (time block -> session kind). Content is then filled in
sequentially and statefully across the whole plan so that:
  - Core role topics progress in order (looping into deeper review once exhausted).
  - The four common tracks (Cloud, Kubernetes, CI/CD, Databases) rotate in round-robin.
  - Mock-interview slots pull sequentially from the role's question bank (occasionally a common-track question).
  - One Case Study slot per week cycles through the role's case studies.
  - Revision slots implement simple spaced repetition: a topic covered on day D is resurfaced on
    D+3, D+7 and D+14 (if those fall inside the plan).
"""

from dataclasses import dataclass, field
from datetime import date, timedelta
from typing import Optional

from data.roles import ROLES
from data.common_topics import COMMON_TRACKS, COMMON_TRACK_NAMES
from data.questions import INTERVIEW_QUESTIONS, COMMON_TRACK_QUESTIONS
from data.topic_content import TOPIC_CONTENT
from data.case_studies import CASE_STUDIES

SESSION_KINDS = {
    "CORE": "Core Topic",
    "PRACTICE": "Hands-on Practice",
    "COMMON": "Cloud / K8s / CI-CD / DB",
    "MOCK": "Mock Interview Q&A",
    "CASE_STUDY": "Case Study Deep-Dive",
    "REVISION": "Spaced Revision",
    "READING": "Reading / Documentation",
}

WORKING_WEEKDAY_TEMPLATE = [
    ("06:00-07:15", "CORE"),
    ("07:15-08:00", "REVISION"),
    ("19:00-20:15", "PRACTICE"),
    ("20:15-21:00", "COMMON"),
    ("21:00-22:00", "MOCK"),
]

WORKING_WEEKEND_TEMPLATE = [
    ("06:00-07:30", "CORE"),
    ("07:45-09:00", "PRACTICE"),
    ("09:15-10:15", "COMMON"),
    ("15:00-16:30", "PRACTICE"),
    ("16:45-18:00", "MOCK"),
    ("18:15-19:00", "REVISION"),
]

FREE_WEEKDAY_TEMPLATE = [
    ("06:00-07:30", "CORE"),
    ("07:45-09:00", "PRACTICE"),
    ("09:15-10:30", "COMMON"),
    ("11:00-12:00", "READING"),
    ("14:00-15:30", "MOCK"),
    ("15:45-17:00", "PRACTICE"),
    ("19:00-20:00", "REVISION"),
]

FREE_WEEKEND_TEMPLATE = [
    ("06:00-07:30", "CORE"),
    ("07:45-09:00", "PRACTICE"),
    ("09:15-10:30", "COMMON"),
    ("11:00-12:00", "READING"),
    ("14:00-15:30", "PRACTICE"),
    ("15:45-17:00", "MOCK"),
    ("19:00-20:00", "REVISION"),
]

REVISION_INTERVALS = (3, 7, 14)


def get_day_template(employment_status: str, weekday_index: int):
    """weekday_index: 0=Monday ... 6=Sunday"""
    is_weekend = weekday_index >= 5
    if employment_status == "working":
        return WORKING_WEEKEND_TEMPLATE if is_weekend else WORKING_WEEKDAY_TEMPLATE
    return FREE_WEEKEND_TEMPLATE if is_weekend else FREE_WEEKDAY_TEMPLATE


def gather_role_topics(role: str, level: str) -> list:
    """Flatten topics from every level up to and including the chosen level (cumulative prep)."""
    levels = list(ROLES[role]["levels"].keys())
    cutoff = levels.index(level)
    topics = []
    for lvl in levels[: cutoff + 1]:
        for t in ROLES[role]["levels"][lvl]["topics"]:
            topics.append((lvl, t))
    return topics


def gather_common_topics() -> list:
    """Round-robin across the four common tracks, longest-track-first exhaustion-safe."""
    per_track = {name: list(COMMON_TRACKS[name]["topics"]) for name in COMMON_TRACK_NAMES}
    max_len = max(len(v) for v in per_track.values())
    rotation = []
    for i in range(max_len):
        for name in COMMON_TRACK_NAMES:
            topics = per_track[name]
            if i < len(topics):
                rotation.append((name, topics[i]))
    return rotation


@dataclass
class PlanState:
    core_topics: list
    common_topics: list
    questions: list
    case_studies: list
    core_idx: int = 0
    common_idx: int = 0
    question_idx: int = 0
    case_idx: int = 0
    last_core_topic: Optional[str] = None
    covered_log: list = field(default_factory=list)  # (day_abs, label)

    def next_core(self, day_abs: int):
        if not self.core_topics:
            return ("Review", "All core topics covered - deepen practice on a prior topic of your choice.", None)
        if self.core_idx < len(self.core_topics):
            lvl, topic = self.core_topics[self.core_idx]
            self.core_idx += 1
            self.last_core_topic = topic
            self.covered_log.append((day_abs, f"[Core] {topic}"))
            return (lvl, topic, topic)
        # exhausted: cycle back for deeper review
        lvl, topic = self.core_topics[self.core_idx % len(self.core_topics)]
        self.core_idx += 1
        return (lvl, f"Deep-dive review: {topic}", topic)

    def next_common(self, day_abs: int):
        if not self.common_topics:
            return ("Common", "No common topics configured.")
        track, topic = self.common_topics[self.common_idx % len(self.common_topics)]
        self.common_idx += 1
        self.covered_log.append((day_abs, f"[{track}] {topic}"))
        return (track, topic)

    def next_question(self, role: str):
        bank = INTERVIEW_QUESTIONS.get(role, [])
        if not bank:
            return None
        # every 4th mock slot, pull a common-track question instead for variety
        if self.question_idx > 0 and self.question_idx % 4 == 3:
            track = COMMON_TRACK_NAMES[self.question_idx % len(COMMON_TRACK_NAMES)]
            common_bank = COMMON_TRACK_QUESTIONS.get(track, [])
            if common_bank:
                item = common_bank[self.question_idx % len(common_bank)]
                self.question_idx += 1
                return {"track": track, **item}
        item = bank[self.question_idx % len(bank)]
        self.question_idx += 1
        return {"track": role, **item}

    def next_case_study(self, role: str):
        bank = CASE_STUDIES.get(role, [])
        if not bank:
            return None
        item = bank[self.case_idx % len(bank)]
        self.case_idx += 1
        return item

    def due_revisions(self, day_abs: int, limit: int = 3):
        due = [label for (d, label) in self.covered_log if (day_abs - d) in REVISION_INTERVALS]
        if due:
            return due[:limit]
        # fallback: quick recap of the most recently covered items
        recent = [label for (_, label) in self.covered_log[-limit:]]
        return list(reversed(recent))


def generate_plan(role: str, level: str, employment_status: str, start_date: date, plan_weeks: int):
    state = PlanState(
        core_topics=gather_role_topics(role, level),
        common_topics=gather_common_topics(),
        questions=[],
        case_studies=[],
    )

    weeks = []
    day_abs = 0
    current_date = start_date

    for week_num in range(1, plan_weeks + 1):
        week_days = []
        for _ in range(7):
            weekday_index = current_date.weekday()  # Monday=0 .. Sunday=6, from the real calendar date
            template = get_day_template(employment_status, weekday_index)
            is_case_study_day = weekday_index == 5   # Saturday
            is_full_revision_day = weekday_index == 6  # Sunday

            sessions = []
            case_study_inserted = False
            for session_num, (time_range, kind) in enumerate(template):
                effective_kind = kind

                if is_full_revision_day and kind in ("CORE", "COMMON"):
                    effective_kind = "REVISION"
                elif is_case_study_day and kind == "MOCK" and not case_study_inserted:
                    effective_kind = "CASE_STUDY"
                    case_study_inserted = True

                session = {
                    "id": f"w{week_num}-d{weekday_index}-s{session_num}",
                    "time": time_range,
                    "kind": effective_kind,
                    "kind_label": SESSION_KINDS[effective_kind],
                }

                if effective_kind == "CORE":
                    lvl, topic, raw_topic = state.next_core(day_abs)
                    session["title"] = topic
                    session["subtitle"] = f"Level: {lvl}"
                    session["content"] = TOPIC_CONTENT.get(raw_topic)
                elif effective_kind == "COMMON":
                    track, topic = state.next_common(day_abs)
                    session["title"] = topic
                    session["subtitle"] = f"Track: {track}"
                    session["content"] = TOPIC_CONTENT.get(topic)
                elif effective_kind == "PRACTICE":
                    base = state.last_core_topic or "recent core topic"
                    session["title"] = f"Hands-on practice: {base}"
                    session["subtitle"] = "Build/code/run something small, don't just read."
                elif effective_kind == "READING":
                    session["title"] = "Documentation & deep reading"
                    session["subtitle"] = "Official docs / design docs related to this week's topics."
                elif effective_kind == "MOCK":
                    q = state.next_question(role)
                    if q:
                        session["title"] = q["q"]
                        session["subtitle"] = f"Source: {q['track']} ({q.get('level', 'All')})"
                        session["answer"] = q["a"]
                        session["diagram"] = q.get("diagram")
                    else:
                        session["title"] = "Mock interview practice"
                        session["subtitle"] = ""
                elif effective_kind == "CASE_STUDY":
                    cs = state.next_case_study(role)
                    if cs:
                        session["title"] = cs["title"]
                        session["subtitle"] = f"Level: {cs['level']}"
                        session["scenario"] = cs["scenario"]
                        session["tasks"] = cs["tasks"]
                        session["case_discussion"] = cs["discussion"]
                    else:
                        session["title"] = "Case study review"
                        session["subtitle"] = ""
                elif effective_kind == "REVISION":
                    due = state.due_revisions(day_abs)
                    session["title"] = "Revisit: " + "; ".join(due) if due else "Light recap"
                    session["subtitle"] = "Spaced repetition - explain each from memory before re-reading."
                    session["revision_items"] = due

                sessions.append(session)

            week_days.append({
                "date": current_date,
                "weekday_name": current_date.strftime("%A"),
                "weekday_index": weekday_index,
                "sessions": sessions,
            })
            current_date += timedelta(days=1)
            day_abs += 1

        weeks.append({"week_num": week_num, "days": week_days})

    return weeks


def flatten_sessions(plan):
    """Utility: flat list of every session across the whole plan, with week/day context attached."""
    flat = []
    for week in plan:
        for day in week["days"]:
            for session in day["sessions"]:
                flat.append({**session, "week_num": week["week_num"], "date": day["date"],
                             "weekday_name": day["weekday_name"]})
    return flat


def compute_alerts(flat_sessions: list, completed_ids: set, today: date) -> dict:
    """Overdue sessions, today's revision/mock focus, and a simple day-streak, for a banner/alert."""
    overdue = [s for s in flat_sessions if s["date"] < today and s["id"] not in completed_ids]
    today_sessions = [s for s in flat_sessions if s["date"] == today]
    today_due_revisions = [
        item
        for s in today_sessions if s["kind"] == "REVISION"
        for item in s.get("revision_items", [])
    ]

    dates_with_progress = sorted({s["date"] for s in flat_sessions if s["id"] in completed_ids}, reverse=True)
    streak = 0
    cursor = today
    date_set = set(dates_with_progress)
    while cursor in date_set:
        streak += 1
        cursor -= timedelta(days=1)

    return {
        "overdue_count": len(overdue),
        "overdue_sample": overdue[:5],
        "today_due_revisions": today_due_revisions,
        "today_total": len(today_sessions),
        "today_done": sum(1 for s in today_sessions if s["id"] in completed_ids),
        "streak_days": streak,
    }
