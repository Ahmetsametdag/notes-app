notes = []

while True:
    print("\n=== NOTES APP ===")
    print("1. Add Note")
    print("2. Show Notes")
    print("3. Delete Note")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "4":
        print("Goodbye!")
        break
    if choice == "1":
        note = input("Enter your note: ")
        notes.append(note)
        print("Note added!")
    if choice == "2":
        print("\n=== YOUR NOTES ===")
        for note in notes:
            print(note)
    if choice == "3":
        print("\n=== YOUR NOTES ===")

        for i, note in enumerate(notes, start=1):
            print(f"{i}. {note}")

        delete_index = int(input("Which note do you want to delete? "))

        notes.pop(delete_index - 1)

        print("Note deleted!")
