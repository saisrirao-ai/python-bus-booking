import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime

# tickets
tickets = []

FARE_PER_SEAT = 1000
DISCOUNT_PERCENT = 30  

# Booking Function 
def book_ticket():
    def confirm_booking():
        name = name_entry.get()
        age = age_entry.get()
        from_city = from_entry.get()
        to_city = to_entry.get()
        date = date_entry.get()
        bus_choice = bus_combo.get()
        seats = seats_entry.get()

     
        if not (name and age and from_city and to_city and date and seats and bus_choice):
            messagebox.showerror("Error", "Please fill all details.")
            return
        
        try:
            age = int(age)
            seats = int(seats)
        except ValueError:
            messagebox.showerror("Error", "Age and Seats must be numbers.")
            return

        # Calculate fare
        base_fare = seats * FARE_PER_SEAT
        discount = 0
        if age >= 60:
            discount = base_fare * DISCOUNT_PERCENT / 100
        total_fare = base_fare - discount

        ticket = {
            "Name": name,
            "Age": age,
            "From": from_city,
            "To": to_city,
            "Date": date,
            "Bus": bus_choice,
            "Seats": seats,
            "Base Fare": base_fare,
            "Discount": discount,
            "Total Fare": total_fare
        }
        tickets.append(ticket)

        messagebox.showinfo("Success", "Booking Successful!")
        booking_window.destroy()

    booking_window = tk.Toplevel(root)
    booking_window.title("Book Ticket")
    booking_window.geometry("400x450")
    

    tk.Label(booking_window, text="Ticket Booking",font=("Arial",15,"bold")).pack(pady=10)

    tk.Label(booking_window, text="Enter Your Name:").pack(pady=5)
    name_entry = tk.Entry(booking_window)
    name_entry.pack()

    tk.Label(booking_window, text="Enter Your Age:").pack(pady=5)
    age_entry = tk.Entry(booking_window)
    age_entry.pack()

    tk.Label(booking_window, text="From City:").pack(pady=5)
    from_entry = tk.Entry(booking_window)
    from_entry.pack()

    tk.Label(booking_window, text="To City:").pack(pady=5)
    to_entry = tk.Entry(booking_window)
    to_entry.pack()

    tk.Label(booking_window, text="Travel Date (YYYY-MM-DD):").pack(pady=5)
    date_entry = tk.Entry(booking_window)
    date_entry.pack()

    tk.Label(booking_window, text="Select Bus:").pack(pady=5,padx=5)
    bus_combo = ttk.Combobox(booking_window, values=["Zing Bus  Time : 10.00am ", "IRA Travels  Time : 5.00pm ","SVKDT Travels  Time : 9.00pm "])
    bus_combo.pack()

    tk.Label(booking_window, text="Number of Seats:").pack(pady=5)
    seats_entry = tk.Entry(booking_window)
    seats_entry.pack()

    tk.Button(booking_window, text="Confirm Booking", command=confirm_booking).pack(pady=10)


# View Tickets 

def view_tickets():
    if not tickets:
        messagebox.showinfo("No Tickets", "No tickets booked yet!")
        return
    
    view_window = tk.Toplevel(root)
    view_window.title("View Tickets")
    view_window.geometry("500x400")

    tk.Label(view_window, text="Tickets List",font=("Arial",15,"bold")).pack(pady=10)
    
    for i, ticket in enumerate(tickets, 1):
        tk.Label(view_window, text=f"Ticket {i}", font=("Arial", 10, "bold")).pack()
        for key, value in ticket.items():
            tk.Label(view_window, text=f"{key}: {value}").pack()
        tk.Label(view_window, text="-"*50).pack()


# Cancel Ticket 
def cancel_ticket():
    if not tickets:
        messagebox.showinfo("No Tickets", "No tickets to cancel!")
        return
    
    def confirm_cancel():
        index = ticket_num.get()
        try:
            index = int(index)
            if 1 <= index <= len(tickets):
                del tickets[index - 1]
                messagebox.showinfo("Cancelled", "Ticket cancelled successfully!")
                cancel_window.destroy()
            else:
                messagebox.showerror("Error", "Invalid ticket number!")
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number!")

    cancel_window = tk.Toplevel(root)
    cancel_window.title("Cancel Ticket")
    cancel_window.geometry("300x200")

    tk.Label(cancel_window, text=f"Total Tickets: {len(tickets)}").pack()
    tk.Label(cancel_window, text="Enter Ticket Number to Cancel:").pack()
    ticket_num = tk.Entry(cancel_window)
    ticket_num.pack()
    tk.Button(cancel_window, text="Cancel Ticket", command=confirm_cancel).pack(pady=10)


# Exit 
def exit_app():
    root.destroy()


root = tk.Tk()
root.title("Bus Booking App")
root.geometry("450x400")


tk.Label(root, text="WELCOME TO BUS BOOKING APP", font=("Arial", 15, "bold")).pack(pady=10)
tk.Label(root, text="Book your seat, enjoy the ride!\nWhere every seat leads to a story!", font=("Arial", 12)).pack()

tk.Label(root, text="\nFixed Price: ₹1000 per seat!\nSenior Citizens (60+) get 30% discount", font=("Arial", 12)).pack(pady=10)

tk.Label(root, text="MAIN MENU", font=("Arial", 14, "bold")).pack(pady=10)

tk.Button(root, text="1. Book Ticket", command=book_ticket).pack(pady=5)
tk.Button(root, text="2. Cancel Ticket", command=cancel_ticket).pack(pady=5)
tk.Button(root, text="3. View Tickets", command=view_tickets).pack(pady=5)
tk.Button(root, text="4. Exit", command=exit_app).pack(pady=5)

root.mainloop()