# Forgetting-to-reply excuse, one sheepish line.
# Judge reads /output/entry.txt.
excuse = (
    "Sorry, I read your text in the shower, composed a perfect reply in my head, "
    "and my brain filed it under 'sent' with the confidence of a man who owns no outbox."
)

if __name__ == "__main__":
    import os

    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(excuse)
    print(excuse)
