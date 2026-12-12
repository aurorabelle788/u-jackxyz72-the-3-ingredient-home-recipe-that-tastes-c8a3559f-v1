import os

LINE = (
    "Sear 4 thick potato coins in 50g foaming butter till deep gold, "
    "braise 25 min in 200ml chicken stock till melting, glaze: "
    "crisp, silky fondant potatoes."
)


def main():
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
