"""make.fun bounty entry 'stopping-would-kill-the-applause': a one-sentence
excuse from the bus's point of view — the applause for Mrs. Patel's divorce
news could not be interrupted by stopping the bus."""

import os

ENTRY = "I saw you at 9:03, but Mrs. Patel had just told the whole bus her divorce was final, and stopping would have killed the applause."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
