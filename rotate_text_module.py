# rotate_text_module.py

from time import sleep

def rotate_text(text, delay=0.25, ltr=False, add_spaces=True, run_time=5):
    """
    Rotate the supplied text
    
    :param text: The text to rotate
    :param delay: how fast or slow
    :param ltr: Left to Right or Right to Left
    :param add_spaces: True to add some padding
    :param run_time: How long to run the rotatation
    """
    if add_spaces:
        text += " " * len(text)

    number_of_loops = int(run_time / delay)
    for i in range(number_of_loops):
        if ltr:
            text = text[-1] + text[:-1]
        else:
            text = text[1:] + text[0]
        print (text, end="\r")
        sleep(delay)


if __name__ == "__main__":

    print (f"__name__ = {__name__}")

    message = "This is the test message"
    #rotate_text(message, 0.25, False, True)
    # rotate_text(message)
    # rotate_text(message, 0.5)
    # rotate_text(message, 0.5, True)
    # rotate_text(message, 0.5, True, False)

    # rotate_text(message,,, False)
    rotate_text(message, delay=0.05, add_spaces=False)

    # rotate_text()



