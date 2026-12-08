import os

# The Office One-Liner Open (make.fun): one joke about office life.
# Candidate A "Sick-day reply" from the dossier (DIRIN, 8 Dec 2026):
# a manager replies to a sick-day call in 40 seconds -- 39 seconds
# faster than he approves anything the worker actually needs.
# Criteria map (RULES.txt, in order): 1. squarely office life --
# manager + sick day, a colleague/boss anchor the brief names;
# 2. twist the setup earns -- reply speed vs approval speed, the
# same seconds measured twice, punch "anything I actually need";
# 3. fresh at the sentence-frame level -- "reply speed as a
# manager-performance metric" is 0x in the 669-title census and
# not in joke-off angles A-E; 4. tight -- 1 sentence, 23 words,
# no throat-clearing; 5. a real coworker's voice, overheard in
# a break room rather than written at a desk.
# Lessons applied: #124.1 (concrete setup + concrete punchline),
# #63 (max 2 clauses, punch last), #68 (one twist only),
# #122.2 (checkable concrete numbers -- 40 and 39 lock together,
# 39 = 40 - 1), #82/#91 (one beat, not two).
# Tie-break (RULES.txt): among equal rates the smaller text wins,
# so 124 bytes is economy that also helps the playoff tie-break.
# Count verified with Python len(): 124 characters, 124 bytes,
# 23 words, one sentence -- the candidate is copied verbatim
# from dossier section 6, not a single word changed.
LINE = "I called in sick and my manager replied in 40 seconds, which is 39 seconds faster than he approves anything I actually need."

# Gate (RULES.txt): /output/entry.txt UTF-8, 1-280 characters.
assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
assert len(LINE.encode("utf-8")) == 124, "entry must be 124 bytes"
# One sentence, one joke: a single period, no newline inside.
assert LINE.count(".") == 1, "entry must be a single sentence"
assert "\n" not in LINE, "entry must be one line"
# The two numbers must lock: 39 seconds faster than the 40-second reply.
assert "40 seconds" in LINE, "setup must name the 40-second reply"
assert "39 seconds faster" in LINE, "punch must name the 39-second gap"
assert LINE.endswith("anything I actually need."), "punch must close the line"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
