import os

ENTRY = (
    "Give every badge a public streak card that updates at check-in and grants "
    "the referrer one bonus day only when a friend mints and checks in, turning "
    "each profile into a daily reminder for both to return."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
