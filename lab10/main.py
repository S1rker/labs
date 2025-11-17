import tkinter
from gui import *
def main():
    #creates the intsances of the gui and sets the title, size, and stop it from making resizable
    window = tkinter.Tk()
    window.title("Lab 10")
    window.geometry("240x220")
    window.resizable(False, False)



if __name__ == '__main__':
    main()