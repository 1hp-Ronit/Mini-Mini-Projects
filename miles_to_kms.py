from tkinter import *
screen = Tk()
screen.title("Miles to Kms Converter")
screen.config(background="#0e1116", padx=20, pady=20)
screen.minsize(width=300, height=100)

# input field for miles
input_field = Entry(width=10, font=("Arial", 14), background = "#ee8277", foreground= "black", justify="center")
input_field.grid(column=2, row = 1)

# result label
result_label = Label(text = "0", font=("Arial", 14), background= "#0e1116",foreground= "white")
result_label.grid(column=2, row = 2)

# texts
miles_label = Label(text = "Miles", font=("Arial", 14), background= "#0e1116",foreground= "white")
miles_label.grid(column=3, row = 1)

kms_label = Label(text="kms", font= ("Arial", 14), background= "#0e1116",foreground= "white")
kms_label.grid(row=2, column=3)

is_equal_label = Label(text="is equal to", font=("Arial", 14), background= "#0e1116",foreground= "white")
is_equal_label.grid(row=2, column=1)

# Calculate Button
def miles_to_kms():
    try:
        miles = float(input_field.get())
        kms = miles * 1.60934
        result_label.config(text = f"{kms:.2f}")
    except ValueError:
        result_label.config(text="Invalid Input")


calc_button = Button(text = "Calculate",  font = ("Arial" , 14), background = "#ee8277", foreground="black", height=1, width=10, command=miles_to_kms)
calc_button.grid(column=2, row=3)


screen.mainloop()