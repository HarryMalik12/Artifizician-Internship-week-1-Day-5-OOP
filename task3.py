def analyze_file(filepath):
    with open(filepath, "r") as f:
        lines = f.readlines()
        line_count = len(lines)
        word_count = sum(len(line.split()) for line in lines)
        char_count = sum(len(line) for line in lines)
    return line_count, word_count, char_count
if __name__ == "__main__":
    # create a sample file first so the script is self-contained
    sample_text = "Hello world\nThis is Day 5 of Python\nLearning file handling\n"
    with open("sample.txt", "w") as f:
        f.write(sample_text)
        
    lines, words, chars = analyze_file("sample.txt")
    print(f"Lines: {lines}")
    print(f"Words: {words}")
    print(f"Characters: {chars}")