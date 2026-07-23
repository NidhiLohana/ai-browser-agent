def get_details(questions):
    form_schema = {}
    for q in questions:
        heading = q.find(attrs={"role": "heading"})
        if not heading:
            continue
        title = heading.get_text(" ", strip=True)
        required = "*" in title
        title = title.replace("*", "").strip()

        question = {"type": "unknown", "required": required, "options": []}

        if q.find("textarea"):
            question["type"] = "paragraph"
        elif q.find("input", {"type": "text"}):
            question["type"] = "short_answer"
        elif q.find("input", {"type": "email"}):
            question["type"] = "email"
        elif q.find("input", {"type": "number"}):
            question["type"] = "number"
        elif q.find(attrs={"role": "radio"}):
            question["type"] = "multiple_choice"
            question["options"] = [o.get("aria-label") for o in q.find_all(attrs={"role": "radio"}) if o.get("aria-label")]
        elif q.find(attrs={"role": "checkbox"}):
            question["type"] = "checkbox"
            question["options"] = [o.get("aria-label") for o in q.find_all(attrs={"role": "checkbox"}) if o.get("aria-label")]
        elif q.find(attrs={"role": "combobox"}):
            question["type"] = "dropdown"

        form_schema[title] = question
    return form_schema  