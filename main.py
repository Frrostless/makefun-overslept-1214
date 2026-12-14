import os

# Oversleeping excuse entry, version 3: one line, 120 characters or fewer.
ENTRY = "My coworker texted \"Don't rush\" at 6:22, and I have waited three years for someone to say it like they meant it."

assert 1 <= len(ENTRY) <= 120, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
print(ENTRY)
