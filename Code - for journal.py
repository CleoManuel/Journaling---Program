# =========================================
# PERSONAL DIGITAL JOURNAL SYSTEM
# Created using Python
# =========================================

# Function to write a new journal entry
def write_entry():

    # Open journal file in append mode
    file = open("journal_entries.txt", "a")

    print("\n========== NEW JOURNAL ENTRY ==========")

    # Ask user information
    date = input("Enter today's date: ")
    title = input("Enter journal title: ")
    mood = input("How are you feeling today?: ")
    entry = input("Write your journal entry: ")

    # Save information into the file
    file.write("\n=====================================\n")
    file.write("Date: " + date + "\n")
    file.write("Title: " + title + "\n")
    file.write("Mood: " + mood + "\n")
    file.write("Journal Entry:\n")
    file.write(entry + "\n")

    # Close the file
    file.close()

    print("\n✅ Journal entry saved successfully!")


# Function to read journal entries
def view_entries():

    print("\n========== SAVED JOURNAL ENTRIES ==========")

    try:
        # Open file in read mode
        file = open("journal_entries.txt", "r")

        # Read and display file content
        content = file.read()

        # Check if file is empty
        if content == "":
            print("No journal entries found.")

        else:
            print(content)

        file.close()

    # If file does not exist
    except:
        print("No journal file found yet.")


# Main program loop
choice = ""

print("========================================")
print("     PERSONAL DIGITAL JOURNAL SYSTEM")
print("========================================")

# Continue program until user chooses Exit
while choice != "3":

    # Display menu
    print("\nMAIN MENU")
    print("1. Write New Journal Entry")
    print("2. View Saved Journal Entries")
    print("3. Exit Program")

    # Ask user choice
    choice = input("Enter your choice (1-3): ")

    # Choice 1
    if choice == "1":
        write_entry()

    # Choice 2
    elif choice == "2":
        view_entries()

    # Choice 3
    elif choice == "3":
        print("\n📚 Thank you for using the Journal System!")
        print("Program closed successfully.")

    # Invalid input
    else:
        print("\n❌ Invalid choice. Please try again.")