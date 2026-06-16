from functions.get_files_info import get_files_info

test_one = get_files_info("calculator", ".")
print(test_one)
test_two = get_files_info("calculator", "pkg")
print(test_two)
test_three = get_files_info("calculator", "/bin")
print(test_three)
test_four = get_files_info("calculator", "../")
print(test_four)