import sys
import time
import os
import subprocess

def clear_screen():
    subprocess.run(
        "cls" if os.name == "nt" else "clear",
        shell=True
    )

def sleep(delay=2):
    time.sleep(delay)

def exit(cause= "clean"):
    if cause != "clean":
        sys.exit("\n" + "Execution Interrupted!")
    sys.exit("Goodbye")