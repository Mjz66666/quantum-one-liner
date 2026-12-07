import os


def main():
    line = "I'm not indecisive — I'm quantum. I hold every opinion at once until someone asks me, and then I collapse into the wrong one."
    output_dir = os.path.abspath(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    os.makedirs(output_dir, exist_ok=True)
    output_file = os.path.join(output_dir, "entry.txt")
    with open(output_file, "w", encoding="utf-8", newline="\n") as entry:
        entry.write(line + "\n")
    os.chmod(output_file, 0o644)


if __name__ == "__main__":
    main()
