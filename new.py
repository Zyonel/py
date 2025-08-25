import tkinter as m
from tkinter import messagebox
import datetime
import webbrowser
import os

def go_to_payment():
    """Opens the local payment HTML page."""
    file_path = os.path.abspath("orderor1.html")  # local HTML file
    webbrowser.open(f"file:///{file_path}")

 
     
#"ABIA", "ADAMAWA", "AKWA IBOM","ANAMBRA","BAUCHI","BAYELSA","BENUE","BORNO","CROSS RIVER",
                           #"DELTA","EBONYI","EDO","EKITI","ENUGU","GOMBE","IMO","JIGAWA","KADUNA","KANO","KATSINA","KEBBI","KOGI","KWARA","LAGOS",
                            #"NASARAWA","NIGER","OGUN","ONDO","OSUN","OYO","PLATEAU","RIVERS","SOKOTO","TARABA","YOBE","ZAMFARA","ABUJA (FCT)"
def book_flight():
    name = name_entry.get()
    origin = origin_var.get()
    destination = destination_var.get()
    date = date_entry.get()
    

    if not name or not date or origin == "Select" or destination == "Select":
        messagebox.showerror("Input Error", "You skipped an information.")
        return

    if origin == destination:
        messagebox.showerror("Input Error", "Origin and Destination cannot be the same.")
        return

    # Just trying
    if origin ==  nasarawa:
        messagebox.showerror("Input Error", "No airport at Nasarawa, kindly change your origin")
        return


    if destination == nasarawa:
        messagebox.showerror('Error', 'Would you like to stop at the nearest state where an airport is located and then book a ride to Nasarawa?')
        return

    if origin == borno:
        messagebox.showerror("Input Error", "No airport at Borno, kindly change your origin")
        return

    if destination == borno:
        messagebox.showerror("Input Error", "Would you like to stop at the nearest state where an airport is located and then book a ride to Nasarawa?")
        return

    if origin ==  crossRiver:
        messagebox.showerror("Input Error", "No airport at Cross River, kindly change your origin")
        return

    if destination == crossRiver:
        messagebox.showerror("Input Error", "Would you like to stop at the nearest state where an airport is located and then book a ride to Cross River?")
        return

    if origin ==  delta:
        messagebox.showerror("Input Error", "No airport at Delta, kindly change your origin")
        return

    if destination == delta:
        messagebox.showerror("Input Error", "Would you like to stop at the nearest state where an airport is located and then book a ride to Delta?")
        return

    if origin ==  ebonyi:
        messagebox.showerror("Input Error", "No airport at Ebonyi, kindly change your origin")
        return

    if destination == ebonyi:
        messagebox.showerror("Input Error", "Would you like to stop at the nearest state where an airport is located and then book a ride to Ebonyi?")
        return

    if origin ==  ekiti:
        messagebox.showerror("Input Error", "No airport at Ekiti, kindly change your origin")
        return

    if destination == ekiti:
        messagebox.showerror("Input Error", "Would you like to stop at the nearest state where an airport is located and then book a ride to Ekiti?")
        return

    if origin ==  enugu:
        messagebox.showerror("Input Error", "No airport at Enugu, kindly change your origin")
        return

    if destination == enugu:
        messagebox.showerror("Input Error", "Would you like to stop at the nearest state where an airport is located and then book a ride to Enugu?")
        return

    if origin ==  gombe:
        messagebox.showerror("Input Error", "No airport at Gombe, kindly change your origin")
        return

    if destination == gombe:
        messagebox.showerror("Input Error", "Would you like to stop at the nearest state where an airport is located and then book a ride to Gombe?")
        return

    if origin ==  imo:
        messagebox.showerror("Input Error", "No airport at Imo, kindly change your origin")
        return

    if destination == imo:
        messagebox.showerror("Input Error", "Would you like to stop at the nearest state where an airport is located and then book a ride to Imo?")
        return

    if origin ==  jigawa:
        messagebox.showerror("Input Error", "No airport at Jigawa, kindly change your origin")
        return

    if destination == jigawa:
        messagebox.showerror("Input Error", "Would you like to stop at the nearest state where an airport is located and then book a ride to Jigawa?")
        return

    if origin == kaduna:
        messagebox.showerror("Input Error", "No airport at Kaduna, kindly change your origin")
        return

    if destination == kaduna:
        messagebox.showerror("Input Error", "Would you like to stop at the nearest state where an airport is located and then book a ride to Kaduna?")
        return

    if origin == katsina:
        messagebox.showerror("Input Error", "No airport at Katsina, kindly change your origin")
        return

    if destination == katsina:
        messagebox.showerror("Input Error", "Would you like to stop at the nearest state where an airport is located and then book a ride to Katsina?")
        return

    if origin == kebbi:
        messagebox.showerror("Input Error", "No airport at Kebbi, kindly change your origin")
        return

    if destination == kebbi:
        messagebox.showerror("Input Error", "Would you like to stop at the nearest state where an airport is located and then book a ride to Kebbi?")
        return

    if origin == kogi:
        messagebox.showerror("Input Error", "No airport at Kogi, kindly change your origin")
        return

    if destination == kogi:
        messagebox.showerror("Input Error", "Would you like to stop at the nearest state where an airport is located and then book a ride to Kogi?")
        return

    if origin == kwara:
        messagebox.showerror("Input Error", "No airport at Kwara, kindly change your origin")
        return

    if destination == kwara:
        messagebox.showerror("Input Error", "Would you like to stop at the nearest state where an airport is located and then book a ride to Kwara?")
        return

    if origin == niger:
        messagebox.showerror("Input Error", "No airport at Niger, kindly change your origin")
        return

    if destination == niger:
        messagebox.showerror("Input Error", "Would you like to stop at the nearest state where an airport is located and then book a ride to Niger?")
        return

    if origin == ogun:
        messagebox.showerror("Input Error", "No airport at Ogun, kindly change your origin")
        return

    if destination == ogun:
        messagebox.showerror("Input Error", "Would you like to stop at the nearest state where an airport is located and then book a ride to Ogun?")
        return

    if origin == ondo:
        messagebox.showerror("Input Error", "No airport at Ondo, kindly change your origin")
        return

    if destination == ondo:
        messagebox.showerror("Input Error", "Would you like to stop at the nearest state where an airport is located and then book a ride to Ondo?")
        return

    if origin == osun:
        messagebox.showerror("Input Error", "No airport at Osun, kindly change your origin")
        return

    if destination == osun:
        messagebox.showerror("Input Error", "Would you like to stop at the nearest state where an airport is located and then book a ride to Osun?")
        return

    if origin == plateau:
        messagebox.showerror("Input Error", "No airport at Plateau, kindly change your origin")
        return

    if destination == plateau:
        messagebox.showerror("Input Error", "Would you like to stop at the nearest state where an airport is located and then book a ride to Plateau?")
        return

    if origin == taraba:
        messagebox.showerror("Input Error", "No airport at Taraba, kindly change your origin")
        return

    if destination == taraba:
        messagebox.showerror("Input Error", "Would you like to stop at the nearest state where an airport is located and then book a ride to Taraba?")
        return

    if origin == yobe:
        messagebox.showerror("Input Error", "No airport at Yobe, kindly change your origin")
        return


    if destination == yobe:
        messagebox.showerror("Input Error", "Would you like to stop at the nearest state where an airport is located and then book a ride to Yobe?")
        return

    if origin == zamfara:
        messagebox.showerror("Input Error", "No airport at Zamfara, kindly change your origin")
        return

    if destination == zamfara:
        messagebox.showerror("Input Error", "Would you like to stop at the nearest state where an airport is located and then book a ride to Zamfara?")
        return


    # Validate date format and range
    try:
        booking_date = datetime.datetime.strptime(date, "%Y-%m-%d").date()
    except ValueError:
        messagebox.showerror("Date Error", "Date must be in YYYY-MM-DD format.")
        return

    today = datetime.date.today()
    max_date = today + datetime.timedelta(days=180)

    if not (today <= booking_date <= max_date):
        messagebox.showerror("Date Error", f"Booking date must be between {today} and {max_date}.")
        return

    # Success message
    confirmation_label.config(
        text=f"You have successfully booked a flight for {name} from {origin} to {destination} on {date}. THANKS FOR CHOOSING SSL FLIGHTS!",
        fg="green", bg="yellow"
    )

    # Show the payment button after booking is successful
    payment_button.grid(row=7, column=0, columnspan=2, pady=10)


# Main window
ssl = m.Tk()
ssl.title("Flight Booking System")
ssl.geometry("800x450")
ssl.configure(bg="lightblue")

# Center frame
main_frame = m.Frame(ssl, bg="lightblue")
main_frame.place(relx=0.5, rely=0.5, anchor="center")

label_style = {"bg": "lightblue", "font": ("Arial", 12)}

# Title
m.Label(main_frame, text="✈ SSL Flight Booking System ✈", font=("Arial", 16, "bold"), bg="lightblue", fg="darkblue").grid(row=0, column=0, columnspan=2, pady=(0, 20))

# Passenger Name
m.Label(main_frame, text="Passenger Name:", **label_style).grid(row=1, column=0, padx=10, pady=8, sticky="e")
name_entry = m.Entry(main_frame, font=("Arial", 12), width=25)
name_entry.grid(row=1, column=1, padx=10, pady=8)

# Origin
m.Label(main_frame, text="Origin:", **label_style).grid(row=2, column=0, padx=10, pady=8, sticky="e")
origin_var = m.StringVar(value="Select")
abia = "ABIA"
adamawa = "ADAMAWA"
akwaIbom = "AKWA IBOM"
anambra = "ANAMBRA"
bauchi = "BAUCHI"
bayelsa = "BAYELSA"
benue = "BENUE"
borno = "BORNO"
crossRiver = "CROSS RIVER"
delta = "DELTA"
ebonyi = "EBONYI"
edo = "EDO"
ekiti = "EKITI"
enugu = "ENUGU"
gombe = "GOMBE"
imo = "IMO"
jigawa = "JIGAWA"
kaduna = "KADUNA"
kano = "KANO"
katsina = "KATSINA"
kebbi = "KEBBI"
kogi = "KOGI"
kwara = "KWARA"
lagos = "LAGOS"
nasarawa = "NASARAWA"
niger = "NIGER"
ogun = "OGUN"
ondo = "ONDO"
osun = "OSUN"
oyo = "OYO"
plateau = "PLATEAU"
rivers = "RIVERS"
sokoto = "SOKOTO"
taraba = "TARABA"
yobe = "YOBE"
zamfara = "ZAMFARA"
abuja = "ABUJA (FCT)"
origin_menu = m.OptionMenu(main_frame, origin_var, abia,adamawa,akwaIbom,anambra,bauchi,bayelsa,benue,borno,crossRiver,delta,ebonyi,edo,ekiti,enugu,gombe,imo,jigawa,kaduna,kano,katsina,kebbi,
                           kogi,kwara,lagos,nasarawa,niger,ogun,ondo,osun,oyo,plateau,rivers,sokoto,taraba,yobe,zamfara,abuja)
origin_menu.config(bg="white", font=("Arial", 12))
origin_menu.grid(row=2, column=1, padx=10, pady=8)

# Destination
m.Label(main_frame, text="Destination:", **label_style).grid(row=3, column=0, padx=10, pady=8, sticky="e")
destination_var = m.StringVar(value="Select")
abia = "ABIA"
adamawa = "ADAMAWA"
akwaIbom = "AKWA IBOM"
anambra = "ANAMBRA"
bauchi = "BAUCHI"
bayelsa = "BAYELSA"
benue = "BENUE"
borno = "BORNO"
crossRiver = "CROSS RIVER"
delta = "DELTA"
ebonyi = "EBONYI"
edo = "EDO"
ekiti = "EKITI"
enugu = "ENUGU"
gombe = "GOMBE"
imo = "IMO"
jigawa = "JIGAWA"
kaduna = "KADUNA"
kano = "KANO"
katsina = "KATSINA"
kebbi = "KEBBI"
kogi = "KOGI"
kwara = "KWARA"
lagos = "LAGOS"
nasarawa = "NASARAWA"
niger = "NIGER"
ogun = "OGUN"
ondo = "ONDO"
osun = "OSUN"
oyo = "OYO"
plateau = "PLATEAU"
rivers = "RIVERS"
sokoto = "SOKOTO"
taraba = "TARABA"
yobe = "YOBE"
zamfara = "ZAMFARA"
abuja = "ABUJA (FCT)"
destination_menu = m.OptionMenu(main_frame, destination_var, abia,adamawa,akwaIbom,anambra,bauchi,bayelsa,benue,borno,crossRiver,delta,ebonyi,edo,ekiti,enugu,gombe,imo,jigawa,kaduna,kano,katsina,kebbi,
                           kogi,kwara,lagos,nasarawa,niger,ogun,ondo,osun,oyo,plateau,rivers,sokoto,taraba,yobe,zamfara,abuja)
destination_menu.config(bg="white", font=("Arial", 12))
destination_menu.grid(row=3, column=1, padx=10, pady=8)

# Bolt



# Date
m.Label(main_frame, text="Date (YYYY-MM-DD):", **label_style).grid(row=4, column=0, padx=10, pady=8, sticky="e")
date_entry = m.Entry(main_frame, font=("Arial", 12), width=25)
date_entry.grid(row=4, column=1, padx=10, pady=8)

# Book Button
book_button = m.Button(main_frame, text="Book Flight", bg="yellow", font=("Arial", 12, "bold"), command=book_flight)
book_button.grid(row=5, column=0, columnspan=2, pady=15)

# Confirmation Label
confirmation_label = m.Label(main_frame, text="", font=("Arial", 11), wraplength=500, bg="lightblue")
confirmation_label.grid(row=6, column=0, columnspan=2, pady=(10, 0))

# Payment Button (hidden at start)
payment_button = m.Button(main_frame, text="Proceed to Payment", bg="orange", font=("Arial", 12, "bold"), command=go_to_payment)
payment_button.grid(row=7, column=0, columnspan=2, pady=10)
payment_button.grid_remove()  # Hide until booking is done

ssl.mainloop()
