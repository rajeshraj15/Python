

# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/

from contextlib import contextmanager


@contextmanager
def fileopen(filename, mode):
    f = open(filename, mode)
    try:
        yield f
    finally:
        f.close()


with fileopen("m.txt", "r") as e:
    print(e.read())


from concurrent.futures import ThreadPoolExecutor, as_completed

def square(n):
    return n * n

numbers = [1, 2, 3, 4, 5]

with ThreadPoolExecutor(max_workers=3) as executor:

    futures = [executor.submit(square, num) for num in numbers]

    for future in as_completed(futures):
        print("Result:", future.result())
