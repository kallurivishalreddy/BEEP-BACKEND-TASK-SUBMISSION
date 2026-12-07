Alias lookup and duplicate keys used raw casing, splitting equivalent postings.
Experience parsing picked the last number, split decimals, and mistook words such as “international” for internships.
Deduplicating before eligibility let an ineligible row hide a later eligible posting.
Replaced those rules with normalized keys, numeric minima, whole-word labels, and eligibility-first selection.
Added stable newest-first search and a loopback JSON endpoint without runtime dependencies.
Made JSON loading explicitly UTF-8; left the original tests and fixture unchanged.
Discarded the old selection rules; no source files, records, or tests were removed.
The server is local-only and the experience parser targets year ranges and common fresher/intern labels, not free-form prose.
Independent review fixed missing/null experience, exact decimal eligibility, and malformed query escapes.