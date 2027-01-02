# Golden Case Labelling Rules

Use these rules when adding or reviewing golden evaluation cases.

1. **Broad domain:** expected topics should span the domain, with a clear foundational-to-advanced sequence.
2. **Narrow tool:** keep stages and topics specific to the named tool; do not turn it into a generic computer science curriculum.
3. **Advanced topic:** include only prerequisite concepts directly needed to understand the advanced topic, then progress to implementation and evaluation.
4. **Relevance:** every topic should have a clear relationship to the requested skill.
5. **No invented context:** do not assume the learner's age, background, location, schedule, career goal or preferred resources.
6. **Output structure:** require `learning_stages` (list of strings), `key_topics` (list of strings), and `learning_goal_summary` (string).
7. **Human review:** label a response as acceptable only when the progression is logical and the content is relevant, not merely because JSON parsing succeeds.

Each golden case stores a skill, category and short expected-guidance note. Expected guidance is an evaluation reference, not a rigid exact-answer string.
