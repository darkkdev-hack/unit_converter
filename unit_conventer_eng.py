from tkinter import *
from tkinter import ttk

programm = Tk()
programm.title('Unit converter')
programm.geometry('650x650')
programm.resizable(width=False, height=False)

units_length_list = ['Centimeter', 'Meter', 'Mile']


def convert_units(value, from_unit, to_unit):
    units_length = {
    'Meter': 1,
    'Centimeter': 0.01,
    'Mile': 1609.34
}
    
    Meter = value*units_length[from_unit]
    Result1 = Meter/units_length[to_unit]
    return Result1


def choose():
    labelHello.pack_forget()
    labelChoose.pack_forget()
    labelOne.place_forget()
    labelTwo.place_forget()
    labelThree.place_forget()
    entryChoose.place_forget()
    btnChoose.place_forget()
    entryGet = entryChoose.get()
    if entryGet == '1':
        def convert():
            value = float(entryLength.get())
            from_unit = box_LengthOne.get()
            to_unit = box_LengthTwo.get()
            result = convert_units(value, from_unit, to_unit)
            labelShow.config(text=f'{value} {from_unit} = {result} {to_unit}')
        
        entryLength = Entry(programm, width=5, font='Arial 25')
        entryLength.place(relx=0.4, y=50)
        box_LengthOne = ttk.Combobox(programm, font='Arial 15', values=units_length_list)
        box_LengthOne.place(relx=0.285, y=125)
        labelTo_length = Label(programm, text='В', font='Arial 25')
        labelTo_length.place(relx=0.45, y=190)
        box_LengthTwo = ttk.Combobox(programm, font='Arial 15', values=units_length_list)
        box_LengthTwo.place(relx=0.285, y=250)
        btnConvertLength = Button(programm, text='Convert', font='Arial 25', command=convert)
        btnConvertLength.place(relx=0.365, y=310)
        labelShow = Label(programm, text='', font='Arial 25')
        labelShow.place(relx=0.2, y=410)

labelHello = Label(programm, text='Welcome!', font='Arial 30')
labelHello.pack()

labelChoose = Label(programm, text='Choose unit type:', font='Arial 25')
labelChoose.pack()

labelOne = Label(programm, text='1. Length', font='Arial 25')
labelOne.place(x=10, y=125)

labelTwo = Label(programm, text='2. Volume', font='Arial 25')
labelTwo.place(x=225, y=125)

labelThree = Label(programm, text='3. Time', font='Arial 25')
labelThree.place(x=475, y=125)

entryChoose = Entry(programm, width=5, font='Arial 25')
entryChoose.place(relx=0.4, y=225)

btnChoose = Button(programm, text='Choose', font='Arial 25', command=choose)
btnChoose.place(relx=0.365, y=290)



programm.mainloop()