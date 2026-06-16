from functions.get_file_content import get_file_content

result = get_file_content("calculator", "lorem.txt")
print(f"lorem.txt length: {len(result)}")
print(f"lorem.txt truncated: {'truncated' in result}")

test_one = get_file_content("calculator", "main.py")
test_two = get_file_content("calculator", "pkg/calculator.py")
test_three = get_file_content("calculator", "/bin/cat")
test_four = get_file_content("calculator", "pkg/does_not_exist.py")

print(test_one)
print(test_two) 
print(test_three) 
print(test_four)