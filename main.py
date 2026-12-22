"""Rating: 3/5: one-line entry for make.fun.

The program writes exactly one line - your houseplant's one-line performance review of you - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 124 UTF-8 characters, inside the 1-200 gate.
"""
import os

LINE = 'Rating: 3/5. Arrives late with water, early with apologies; I have survived this manager through sheer photosynthesis alone.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
