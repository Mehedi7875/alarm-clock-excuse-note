"""Alarm Clock Excuse Note: prints one funny line in the clock's voice. Stdlib only."""
import os

LINE = (
    "Please excuse my owner: I rang at 7:00, he hit snooze nine times "
    "and promoted that button to manager, so I now take my orders from it."
)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "text.txt"), "w") as f:
    f.write(LINE + "\n")
print(LINE)
