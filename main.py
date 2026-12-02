import os

LINE = "Leo: this week the deploy will go perfectly, which is exactly how you will know you deployed to the wrong environment."

def resolve_output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


out = resolve_output_dir()
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
