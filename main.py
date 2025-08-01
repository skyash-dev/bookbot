from stats import get_book_text, get_num_words, get_num_char, get_sorted_list
import sys

def main():
    if(not(len(sys.argv)==2)):
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}...")
    contents = get_book_text(f"{sys.argv[1]}")
    print("----------- Word Count ----------")
    num_words = get_num_words(contents=contents)
    print(f"Found {num_words} total words")
    num_char = get_num_char(contents=contents)
    sorted_list = get_sorted_list(num_char)
    print("--------- Character Count -------")
    for item in sorted_list:
        print(f"{item["char"]}: {item["num"]}")
    print("============= END ===============")

main()