from logic import *



def main():
    # Create the QApplication.
    app = QApplication([])

    # Instantiate the controller (which creates and owns the GUI).
    window = Logic()
    window.show()

    # This call blocks until the application is closed by the user.
    app.exec()


if __name__ == '__main__':
    main()