def get_book_text(filepath):
    with open(filepath, encoding="utf-8") as f:
        file_contents = f.read()
        return file_contents

def count_words(file_contents):
    count = len(file_contents.split())
    return f"\nFound {count} total words"

if __name__ == '__main__':
    print(get_book_text("books/frankenstein.txt"))
    print(count_words(get_book_text("books/frankenstein.txt")))
