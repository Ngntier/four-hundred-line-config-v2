import os

EXCUSE = (
    "It is not bloat: 212 lines convince the office toaster it is not a "
    "printer and must stop browning the error logs, 187 lines bribe the "
    "firewall with compliments about its posture, and the last line "
    "whispers Hello World before anyone notices."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
