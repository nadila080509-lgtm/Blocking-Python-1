import tkinter as tk
from tkinter import ttk

def hitung_total():
    try:
        harga = float(entry_harga.get())
        jumlah = float(entry_jumlah.get())
        total = harga * jumlah
        label_total.config(text=f"Total: Rp.{total:,.2f}")
    except:
        label_total.config(text="Total: Masukkan angka!")

# Bikin jendela
root = tk.Tk()
root.title("Program Kasir")
root.geometry("250x180")

# Label + Entry Harga
label_harga = tk.Label(root, text="Harga:")
label_harga.pack(pady=5)
entry_harga = tk.Entry(root)
entry_harga.pack()

# Label + Entry Kuantitas  
label_jumlah = tk.Label(root, text="Kuantitas:")
label_jumlah.pack(pady=5)
entry_jumlah = tk.Entry(root)
entry_jumlah.pack()

# Tombol Hitung Total
btn_hitung = ttk.Button(root, text="Hitung Total", command=hitung_total)
btn_hitung.pack(pady=10)

# Label Total
label_total = tk.Label(root, text="Total: Rp.0.00", font=("Arial", 12, "bold"))
label_total.pack()

root.mainloop()