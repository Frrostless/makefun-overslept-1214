import os

# Oversleeping excuse entry, version 4 (champion): one line, 120 characters or fewer.
ENTRY = "My dentist texted \"See you at nine\" at 6:15, so I spent two hours rehearsing excuses and fell asleep mid-rehearsal."

assert 1 <= len(ENTRY) <= 120, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
print(ENTRY)
