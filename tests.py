from functions.get_files_info  import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file       import write_file
from functions.run_python_file  import run_python_file

def test_get_files_info():
    print("Testing functions.get_files_info()")
    print("==========================")

    print("Results for current directory:")
    print(get_files_info("calculator", "."))

    print("\nResults for 'pkg' directory:")
    print(get_files_info("calculator", "pkg"))

    print("\nResults for '/bin' directory:")
    print(get_files_info("calculator", "/bin"))

    print("\nResults for '../' directory:")
    print(get_files_info("calculator", "../"))

    print("\nResults for 'abc' directory:")
    print(get_files_info("calculator", "abc"))

    print("==========================")

def test_get_file_content():
    print('Testing functions.get_file_content("calculator", "main.py")')
    print("==========================")
    print(get_file_content("calculator", "main.py"))
    print("==========================")

    print('Testing functions.get_file_content("calculator", "pkg/calculator.py")')
    print("==========================")
    print(get_file_content("calculator", "pkg/calculator.py"))
    print("==========================")

    print('Testing functions.get_file_content("calculator", "/bin/cat")')
    print("==========================")
    print(get_file_content("calculator", "/bin/cat"))
    print("==========================")

    print('Testing functions.get_file_content("calculator", "pkg/does_not_exist.py")')
    print("==========================")
    print(get_file_content("calculator", "pkg/does_not_exist.py"))
    print("==========================")

def test_write_file():
    print('Testing functions.write_file("calculator", "lorem.txt", "wait, this isn''t lorem ipsum")')
    print("==========================")
    print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
    print("==========================")
    
    print('Testing functions.write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")')
    print("==========================")
    print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    print("==========================")
    
    print('Testing functions.write_file("calculator", "/tmp/temp.txt", "this should not be allowed")')
    print("==========================")
    print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
    print("==========================")

def test_run_python_file():
    print('Testing functions.run_python_file("calculator", "main.py")')
    print("==========================")
    print(run_python_file("calculator", "main.py"))
    print("==========================")
    
    print('Testing functions.run_python_file("calculator", "main.py", ["3 + 5"])')
    print("==========================")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    print("==========================")
    
    print('Testing functions.run_python_file("calculator", "tests.py")')
    print("==========================")
    print(run_python_file("calculator", "tests.py"))
    print("==========================")
    
    print('Testing functions.run_python_file("calculator", "../main.py")')
    print("==========================")
    print(run_python_file("calculator", "../main.py"))
    print("==========================")
    
    print('Testing functions.run_python_file("calculator", "nonexistent.py")')
    print("==========================")
    print(run_python_file("calculator", "nonexistent.py"))
    print("==========================")
    
    print('Testing functions.run_python_file("calculator", "lorem.txt")')
    print("==========================")
    print(run_python_file("calculator", "lorem.txt"))
    print("==========================")
    
def main():
#    test_get_files_info()
#    test_get_file_content()
    test_write_file()
#    test_run_python_file()

if __name__ == "__main__":
    main()