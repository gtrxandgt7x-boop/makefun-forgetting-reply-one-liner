# Excuse for forgetting to reply, one sheepish line.
# Judge reads /output/entry.txt.
line = (
    "Sorry, I read your text in the shower, composed a perfect reply in my head, "
    "and my brain filed it under 'sent' with the confidence of a man who owns no outbox."
)

if __name__ == "__main__":
    import os

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
