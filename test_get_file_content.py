from functions.get_file_content import get_file_content

def main():
    
    file_content = get_file_content("calculator", "lorem.txt")
    if len(file_content) > 10051:
        print("Oops too much")
    if not "[...File \"lorem.txt\" truncated at 10000 characters]" in file_content:
        print("Oops to no post-fix")

    print(get_file_content("calculator", "main.py"))
    print(get_file_content("calculator", "pkg/calculator.py"))
    print(get_file_content("calculator", "/bin/cat"))
    print(get_file_content("calculator", "pkg/does_not_exist.py"))

main()