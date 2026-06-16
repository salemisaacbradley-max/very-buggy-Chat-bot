from functions.run_python_file import run_python_file

test_one = run_python_file("calculator", "main.py")
test_two = run_python_file("calculator", "main.py", ["3 + 5"])
test_three = run_python_file("calculator", "tests.py")
test_four = run_python_file("calculator", "../main.py")
test_five = run_python_file("calculator", "nonexistent.py")
test_six = run_python_file("calculator", "lorem.txt")

print(test_one)
print(test_two)
print(test_three)
print(test_four)
print(test_five)
print(test_six)