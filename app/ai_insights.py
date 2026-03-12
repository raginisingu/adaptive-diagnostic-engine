def generate_study_plan(performance):

    weak_topics = performance.get("weak_topics", [])

    if not weak_topics:
        weak_topics = ["general problem solving"]

    plan = f"""
1. Review the core concepts related to {', '.join(weak_topics)}.
2. Practice at least 10 problems daily from these topics.
3. Retake the adaptive diagnostic test after 3 days to measure improvement.
"""

    return plan