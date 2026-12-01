# Review ingestion audit

- Input: user-supplied Google Play text, 474 dated entries.
- 18 outside trailing 12-week window (2026-09-08 through 2026-12-01).
- 1 standalone image-generation instruction excluded (not feedback; ID C101).
- 0 exact normalized duplicate review texts.
- 455 retained records, actual dates 2026-09-18 to 2026-11-30.
- Date concentration: September 4, October 3, November 448.
- No star ratings supplied in a separate field; kept blank. Names omitted; helpful counts optional.
- Text retained as supplied, including potential truncation. No country inferred. Listing URL, not unique review permalink.
- Source-line column points to first review-text line in original pasted file.
- Fee evidence C086 and C142: two different reviews about prompts to purchase additional Work credits despite paying. No actual additional charge proven.
- Theme labels are exclusive, rule-based, and not a ground-truth human annotation or statistically representative sample. Live LLM may assign different labels.
