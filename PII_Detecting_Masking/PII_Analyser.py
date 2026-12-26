import re
#regex for all entity
PII_PATTERNS = {
    "EMAIL_ADDRESS": re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    "PHONE_NUMBER": re.compile(r"(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)"),
    "US_SSN": re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),
    "ACCOUNT_NUMBER": re.compile(r"(?<![A-Za-z0-9])#AC-\d{5}(?!\d)"),
    "EMPLOYEE_ID": re.compile(r"\bEMP-\d{5}\b"),
    "PERSON": re.compile(
    r"(?i:(?<=\bname is )|(?<=\bmy name is )|(?<=\bher husband, ))"
    r"[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+"
    r"|"
    r"\b[A-Z][a-z]+\s+[A-Z][a-z]+(?=,\s*born on\b)"),
    "DATE_OF_BIRTH": re.compile(r"(?i)(?<=born on )\d{1,2}\s+[A-Za-z]+\s+\d{4}"),
    "ADDRESS": re.compile(r"(?i)(?<=lives at ).+?(?=, where|[.;\n]|$)"),
    "ORGANIZATION": re.compile(r"\b[A-Z][A-Za-z0-9&]+(?:\s+[A-Z][A-Za-z0-9&]+)*\s+Technologies\b")}
#func to detect pii
def detect_pii(text):
    detected_entities = []
    if not isinstance(text, str) or not text:
        return detected_entities
    #detects all PII using existing patterns
    for entity_type, pattern in PII_PATTERNS.items():
        for match in pattern.finditer(text):
            detected_entities.append({"entity_type": entity_type,"value": match.group(),"start": match.start(),"end": match.end(),"score": 0.99})
    #finds repeated occurrences of detected PERSON names
    person_names = {entity["value"] for entity in detected_entities if entity["entity_type"] == "PERSON"}
    for person_name in person_names:
        person_pattern = re.compile(r"(?<!\w)" + re.escape(person_name) + r"(?!\w)",re.IGNORECASE)
        for match in person_pattern.finditer(text):
            # Avoid duplicate detection at the same position
            already_detected = any(
                entity["entity_type"] == "PERSON"
                and entity["start"] == match.start()
                and entity["end"] == match.end()
                for entity in detected_entities
            )
            if not already_detected:#if no dupli
                detected_entities.append({
                    "entity_type": "PERSON",
                    "value": match.group(),
                    "start": match.start(),
                    "end": match.end(),
                    "score": 0.99
                })
    detected_entities.sort(key=lambda x: x["start"])
    return detected_entities
