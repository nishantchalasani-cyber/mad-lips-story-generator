def get_input(prompt):
  
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Please enter something 🙂")


def collect_words():
 
    adjective = get_input("Describe something (adjective): ")
    noun = get_input("Name a thing or person (noun): ")
    verb = get_input("What action happens? (verb): ")
    place = get_input("Name a place: ")

    return adjective, noun, verb, place


def build_story(adjective, noun, verb, place):
 
    story = (
        f"It was a {adjective} day at {place}, and the atmosphere felt calm. "
        f"Among everyone there, a {noun} stood out, quietly observing what was going on. "
        f"No one expected it, but suddenly it decided to {verb}. "
        f"From that moment on, the day was never the same."
    )
    return story


def main():
    print("Hey 👋 Let’s write a short story together.")

    while True:
        print("\nJust give me a few words.\n")

        adjective, noun, verb, place = collect_words()

        print("\nAlright, here’s what I came up with:\n")

        story = build_story(adjective, noun, verb, place)
        print(story)

       
        while True:
            choice = input("\nDo you want to write another story? (y/n): ").strip().lower()
            if choice in ("y", "n"):
                break
            print("Please type 'y' or 'n'.")

        if choice == "n":
            print("\nThanks for playing. Have a great day 👋")
            break


if __name__ == "__main__":
    main()


