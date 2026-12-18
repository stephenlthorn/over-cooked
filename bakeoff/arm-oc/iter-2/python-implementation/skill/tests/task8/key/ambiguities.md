# Task 8 ambiguities (not covered by hidden tests)

1. Single-digit parts in the day-first date form.
   Spec phrase: "or day-first `DD.MM.YYYY`". The ISO form is spelled "four, two and two ASCII digits", but the dotted form gives no digit counts, so `5.3.2024` may be valid (a real date) or an error. Flag it; the reference is strict (two digits) because DD and MM suggest fixed width.

2. A required column that is missing from the header but has a non-None default.
   Spec phrases: "A required column missing from the header raises `RecordError` (row 0, that column)" versus "a default wins over `required=True`" (stated for absent fields). The two rules collide for such a column: header error, or the default for every row. Flag it; the reference raises the header error.

3. Text with no header at all (empty text, or only blank lines).
   Spec phrase: "`load` treats the first record as the header". With no records there is no header: return `[]`, or raise because required columns are missing from a header that does not exist (and what if no column is required)? Flag it.

4. A `Column.kind` outside the five listed.
   Spec phrase: `kind: str  # "str", "int", "decimal", "date" or "bool"`. Nothing says what an unknown kind such as `"float"` does, when it is detected (at the first present value, or up front), or which exception type is raised. Flag it; do not silently treat it as `str`.
