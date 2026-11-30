import re

# Function to search a word
def search_word(text):
    word = input("Enter word to search: ")

    if re.search(r'\b' + re.escape(word) + r'\b', text):
        print(f'"{word}" found in the text.')
    else:
        print(f'"{word}" not found in the text.')


# Function to extract numbers
def extract_numbers(text):
    numbers = re.findall(r'\b\d+\b', text)

    if numbers:
        print("Numbers Found:", numbers)
    else:
        print("No numbers found.")


# Function to extract email addresses
def extract_emails(text):
    emails = re.findall(
        r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
        text
    )

    if emails:
        print("Email Addresses:", emails)
    else:
        print("No email addresses found.")


# Function to extract phone numbers
def extract_phones(text):
    phones = re.findall(r'\b\d{10}\b', text)

    if phones:
        print("Phone Numbers:", phones)
    else:
        print("No phone numbers found.")


# Function to find capitalized words
def capitalized_words(text):
    words = re.findall(r'\b[A-Z][a-zA-Z]*\b', text)

    if words:
        print("Capitalized Words:", words)
    else:
        print("No capitalized words found.")


# Function to replace a word
def replace_word(text):
    old_word = input("Enter word to replace: ")
    new_word = input("Enter replacement word: ")

    updated_text = re.sub(
        r'\b' + re.escape(old_word) + r'\b',
        new_word,
        text
    )

    print("\nUpdated Text:")
    print(updated_text)

    return updated_text


# Function to remove extra spaces
def remove_spaces(text):
    cleaned_text = re.sub(r'\s+', ' ', text).strip()

    print("\nText after removing extra spaces:")
    print(cleaned_text)

    return cleaned_text


# Function to count words
def count_words(text):
    words = re.findall(r'\b\w+\b', text)

    print("Total Words:", len(words))


# Function to display summary
def show_summary(text):
    numbers = re.findall(r'\b\d+\b', text)
    emails = re.findall(
        r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
        text
    )
    phones = re.findall(r'\b\d{10}\b', text)
    capitals = re.findall(r'\b[A-Z][a-zA-Z]*\b', text)
    words = re.findall(r'\b\w+\b', text)

    print("\n========== SUMMARY ==========")
    print("Total Words       :", len(words))
    print("Numbers Found     :", len(numbers))
    print("Email Addresses   :", len(emails))
    print("Phone Numbers     :", len(phones))
    print("Capitalized Words :", len(capitals))
    print("=============================")


# Main Program
while True:

    text = input("\nEnter Text:\n").strip()

    if not text:
        print("Error: Text cannot be empty!")
        continue

    while True:

        print("\n=====================================")
        print("         TEXT PATTERN ANALYZER")
        print("=====================================")
        print("1. Search for a Word")
        print("2. Extract Numbers")
        print("3. Extract Email Addresses")
        print("4. Extract Phone Numbers")
        print("5. Find Capitalized Words")
        print("6. Replace a Word")
        print("7. Remove Extra Spaces")
        print("8. Count Words")
        print("9. Display Summary")
        print("10. Enter New Text")
        print("11. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            search_word(text)

        elif choice == "2":
            extract_numbers(text)

        elif choice == "3":
            extract_emails(text)

        elif choice == "4":
            extract_phones(text)

        elif choice == "5":
            capitalized_words(text)

        elif choice == "6":
            text = replace_word(text)

        elif choice == "7":
            text = remove_spaces(text)

        elif choice == "8":
            count_words(text)

        elif choice == "9":
            show_summary(text)

        elif choice == "10":
            break

        elif choice == "11":
            print("Thank you for using Text Pattern Analyzer!")
            exit()

        else:
            print("Invalid choice! Please try again.")