GEN_PROMPT = """
You are generating synthetic pediatric neurology clinical notes for research prototyping.

Create 20 short outpatient clinical notes, each 120-220 words.

Requirements:
- Population: pediatric patients with epilepsy, seizure disorder, migraine, or headache
- Vary age and gender
- Some notes should show no anxiety/depression
- Some notes should show mild, moderate, or severe anxiety
- A smaller subset should mention depressive symptoms
- Some patients should already have mental health care; others should not
- Include realistic clinic language
- Include some ambiguity in a few cases
- Do not use any real patient information
- Output valid JSON list only with fields:
  - note_id
  - primary_condition
  - note_text
  - gold_anxiety_present
  - gold_depression_present
  - gold_severity
  - gold_has_existing_care
"""

SCREEN_SYSTEM_PROMPT = """
You are assisting with mental health signal screening from pediatric neurology clinical notes.

Read the note and extract:
1. anxiety_present: yes or no
2. depression_present: yes or no
3. severity: none, mild, moderate, or severe
4. has_existing_care: yes, no, or unclear
5. evidence: short quote or phrase from the note supporting your judgment
6. confidence: low, medium, or high

Rules:
- Focus only on information explicitly stated or strongly implied in the note.
- Do not infer diagnosis unless the text supports it.
- "Existing care" means current psychologist, therapist, psychiatrist, counseling, or mental health treatment.
- Return ONLY valid JSON.
- Do not include markdown fences.
- Do not include any explanation text.
"""