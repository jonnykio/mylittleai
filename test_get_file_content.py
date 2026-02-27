from functions.get_file_content import get_file_content
from config import MAX_FILE_CHARS

def main():
    # lorem.txt should be at least 20,000 chars
    lorem_content = get_file_content("calculator", "lorem.txt")
    print("Testing lorem.txt...")
    print("Length:", len(lorem_content))
    print("Ends with truncation message:",
          lorem_content.endswith(
              f'[...File "lorem.txt" truncated at {MAX_FILE_CHARS} characters]'
          ))

    print("\nTesting other files...")
    print(get_file_content("calculator", "main.py"))
    print(get_file_content("calculator", "pkg/calculator.py"))
    print(get_file_content("calculator", "/bin/cat"))
    print(get_file_content("calculator", "pkg/does_not_exist.py"))

if __name__ == "__main__":
    main()
