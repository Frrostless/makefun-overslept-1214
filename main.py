import os

# Oversleeping excuse entry, version 2: one line, 120 characters or fewer.
ENTRY = "My brother called at 6:40 to say he was outside; he was outside his own house, in Ohio, and needed directions home."

assert 1 <= len(ENTRY) <= 120, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
print(ENTRY)
