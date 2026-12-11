import os
import queue

def file_reader(file_path):
    with open(os.path.join(os.path.dirname(__file__), file_path), 'r') as f:
        return f.read()
        

def press_button(display, button):
    match button:
        case "oct":
            return int(oct(display)[2:])
        case "bksp":
            return display//10

    match button[0]:
        case "*":
            return display * int(button[1:])
        case "/":
            return display // int(button[1:])

    parts = button.split("->")
    if len(parts) == 2:
        return int(str(display).replace(parts[0], parts[1]) )

    return display*10 +  int(button)

def solver1(input_text):
    buttons = input_text.replace("[","").replace("]","").split(" ")

    possible_buttons = set()

    amount_buttons = len(buttons)
    for a in range(amount_buttons):
        for b in range(amount_buttons):
            for c in range(amount_buttons):
                possible_buttons.add(press_button(press_button(press_button(0,buttons[a]),buttons[b]),buttons[c]))
    return sum(possible_buttons)

def limited_press_button(display, button):
    old_display = display
    new_display = press_button(display, button)
    return new_display if new_display <= 9999 else old_display

def solver2(input_text):
    stack = queue.SimpleQueue()
    buttons = input_text.replace("[","").replace("]","").split(" ")
    possible_buttons = set()

    for button in buttons:
        stack.put((0,button))

    while not stack.empty():
        display, button = stack.get()
        new_display = limited_press_button(display, button)
        if new_display not in possible_buttons:
            possible_buttons.add(new_display)

            for button in buttons:
                stack.put((new_display, button))

    return sum(possible_buttons)


if __name__ == "__main__":
    FILE = "input.txt"
    #FILE = "test.txt"

    INPUT = file_reader(FILE)
    print("Advent of Code: Day 5")

    print("Solution for Part 1:", solver1(INPUT))
    print("Solution for Part 2:", solver2(INPUT))
