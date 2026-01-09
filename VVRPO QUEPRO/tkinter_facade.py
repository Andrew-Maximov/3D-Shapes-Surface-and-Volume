from tkinter import Tk, Frame, Label, Entry, Radiobutton, IntVar, Button, Checkbutton, BooleanVar, Toplevel, filedialog, messagebox

class TkinterFacade:
    @staticmethod
    def create_window(title, geometry):
        window = Tk()
        window.title(title)
        window.geometry(geometry)
        return window

    @staticmethod
    def create_frame(master):
        return Frame(master)

    @staticmethod
    def create_label(master, text):
        return Label(master, text=text)

    @staticmethod
    def create_entry(master, width):
        return Entry(master, width=width)

    @staticmethod
    def create_radiobutton(master, text, variable, value):
        return Radiobutton(master, text=text, variable=variable, value=value)

    @staticmethod
    def create_checkbutton(master, text, variable):
        return Checkbutton(master, text=text, variable=variable)

    @staticmethod
    def create_button(master, text, command):
        return Button(master, text=text, command=command)

    @staticmethod
    def create_toplevel():
        return Toplevel()

    @staticmethod
    def create_int_var(value):
        return IntVar(value=value)

    @staticmethod
    def create_boolean_var(value):
        return BooleanVar(value=value)

    @staticmethod
    def grid(widget, column, row, padx=0, pady=0, columnspan=1):
        widget.grid(column=column, row=row, padx=padx, pady=pady, columnspan=columnspan)

    @staticmethod
    def pack(widget, side='top', pady=0, fill=None, expand=False):
        widget.pack(side=side, pady=pady, fill=fill, expand=expand)

    @staticmethod
    def set_window_protocol(window, protocol, handler):
        window.protocol(protocol, handler)

    @staticmethod
    def ask_open_filename():
        return filedialog.askopenfilename()

    @staticmethod
    def ask_ok_cancel(title, message):
        return messagebox.askokcancel(title, message)