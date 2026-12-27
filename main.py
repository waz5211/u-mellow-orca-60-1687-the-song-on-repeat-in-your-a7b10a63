from pathlib import Path

ENTRY = (
    "'Running Up That Hill' by Kate Bush — three years of night buses, "
    "and I still rewind to 'let me steal this moment from you now,' "
    "the drum machine thudding like a deal I'm dumb enough to believe."
)


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
