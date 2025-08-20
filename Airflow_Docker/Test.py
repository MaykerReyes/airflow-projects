from pynput.keyboard import Controller
import time

keyboard = Controller()

def type_paragraph(paragraph):
    """This function types the given paragraph character by character."""
    for char in paragraph:
        keyboard.type(char)
        time.sleep(0.05)  # Adding a small delay to simulate realistic typing

def paragraph1():
    """First paragraph with 10 words."""
    paragraph = "This is the first paragraph with exactly ten words."
    type_paragraph(paragraph)

def paragraph2():
    """Second paragraph with 10 words."""
    paragraph = "Here is the second paragraph for this typing example."
    type_paragraph(paragraph)

def paragraph3():
    """Third paragraph with 10 words."""
    paragraph = "Finally, this third paragraph completes our typing task."
    type_paragraph(paragraph)

def main():
    print("Typing paragraphs...")

    # Call each function to type the paragraphs
    paragraph1()
    time.sleep(1)  # Adding a delay between paragraphs
    paragraph2()
    time.sleep(1)  # Adding a delay between paragraphs
    paragraph3()

    print("Done typing paragraphs.")

if __name__ == "__main__":
    main()
