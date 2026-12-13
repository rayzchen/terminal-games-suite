import time

def write(text):
    for char in text:
        if char == "\n":
            time.sleep(1)
        print(char, end="", flush=True)
        time.sleep(0.05)

def write_print(*args):
    text = " ".join(map(str, args)) + "\n"
    write(text)

def write_input(prompt):
    write(prompt)
    return input()
