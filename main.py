import tkinter as tk
from tkinter import messagebox

def calculate():
    try:
        length = float(entry_length.get())
        width = float(entry_width.get())
        height = float(entry_height.get())
         
        price_text = entry_price.get()
        if price_text == "":
            price = 0
            
        else:
            price = float(price_text)


    
       
        floor_area = length * width
        wall_area = (length + width) * 2 * height
        total_cost = floor_area * price

        result_text = (f"Floor Area: {round(floor_area, 2)} m²\n"
                       f"Wall Area: {round(wall_area, 2)} m²\n\n"
                       f"--- FLOOR COST ESTIMATE ---\n"
                       f"Material Cost: {round(total_cost, 2)} €")
        
        messagebox.showinfo ("Calculation Result", result_text)

    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers (use dot '.' for decimals)!")

root = tk.Tk()
root.title("Construction Calculator Pro")
root.geometry("300x350")


tk.Label(root,text = "Room Length (m):").pack(pady=5)
entry_length = tk.Entry(root)
entry_length.pack()

tk.Label(root,text = "Room Width (m):").pack(pady=5)
entry_width = tk.Entry(root)
entry_width.pack()

tk.Label(root,text = "Ceiling Height (m):").pack(pady=5)
entry_height = tk.Entry(root)
entry_height.pack()

tk.Label(root, text="Material Price per m² (€):", fg="blue").pack(pady=10)
entry_price = tk.Entry(root)
entry_price.pack()

# Calculate Button
tk.Button(root, text="Calculate Cost", command=calculate, bg="orange", fg="white", font=("Arial", 10, "bold")).pack(pady=20)

root.mainloop()






