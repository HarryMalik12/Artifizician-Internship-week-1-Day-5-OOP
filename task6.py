def safe_divide(a, b):
    try:
        num1 = int(a)
        num2 = int(b)
        result = num1 / num2
        with open("nonexistent_file.txt", "r") as f:
            f.read()
    except ValueError:
        print("Error: please enter valid integers")
    except ZeroDivisionError:
        print("Error: cannot divide by zero")
    except FileNotFoundError:
        print("Error: the file you're trying to open does not exist")
    else:
        print(f"Result: {result}")
    finally:
        print("Execution finished (this always runs)")
if __name__ == "__main__":
    safe_divide("10", "2") # triggers FileNotFoundError (file missing)
    print("---")
    safe_divide("10", "0") # triggers ZeroDivisionError
    print("---")
    safe_divide("abc", "2") # triggers ValueError