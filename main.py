import os

# The excuse turns a reminder into the reason for silence: a self-imposed
# rule about the gift makes the narrator obediently ignore the birthday.
# That small, recognisable failure is funnier than blaming the calendar.
TEXT = "I set a reminder for your birthday but labeled it 'do not open until you have a gift,' so, still giftless, I have been obediently ignoring you all week."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
