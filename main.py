from stats import chars_dict_to_sorted_list, dic_books, get_num_words
import sys

def print_report(
    book_path: str, num_words: int, chars_sorted_list: list[tuple[str, int]]
) -> None:
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for char, count in chars_sorted_list:
        if not char.isalpha():
            continue
        print(f"{char}: {count}")

    print("============= END ===============")

def get_book_text(book_path: str):
    with open(book_path) as f:
        content = f.read()
        num_words = get_num_words(content)
        chars_sorted_list = chars_dict_to_sorted_list(dic_books(content))
        print_report(book_path, num_words, chars_sorted_list)


def main():
   if len(sys.argv) > 1:
       get_book_text(sys.argv[1])
   else:
       print("Usage: python3 main.py <path_to_book>")
       sys.exit(1)

main()
