import os

# Oversleeping excuse entry, version 1: one line, 120 characters or fewer.
ENTRY = "I got up at 6:00 to water Mrs. Chen's plants, and she repaid me with tea, toast, and forty minutes of gossip."

assert 1 <= len(ENTRY) <= 120, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
print(ENTRY)
