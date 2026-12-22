# Forgot to reply, one line.
import os

# Revised: shower detail added; it is where replies go to die.
LINE = ("I answered you perfectly in the shower, with gestures, and my "
        "brain filed it under 'sent' — the phone, tragically, was not "
        "invited to that meeting.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
