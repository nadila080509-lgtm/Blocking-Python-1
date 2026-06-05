import tkinter as tk
from tkinter import ttk, messagebox

data_parkir = [] # buat nyimpen data semua mobil
BIAYA_PER_JAM = 2000

def hitung_biaya():
    try:
        nopol = entry_nopol.get()
        masuk = int(entry_masuk.get())
        keluar = int(entry_keluar.get())

        if keluar < masuk:
            messagebox.showerror("Error", "Waktu keluar gak boleh lebih kecil dari masuk!")
            return

        durasi = keluar - masuk
        biaya = durasi * BIAYA_PER_JAM

        label_biaya.config(text=f"Biaya: {biaya}")

        # Simpan ke list
        data_parkir.append([nopol, masuk, keluar, biaya])
        update_listbox()

    except ValueError:
        messagebox.showerror("Error", "Waktu harus angka!")

def update_listbox():
    # Kosongin dulu
    for i in listbox_terakhir.get(0, tk.END):
        listbox_terakhir.delete(0)
    for i in listbox_banyak.get(0, tk.END):
        listbox_banyak.delete(0)

    # Urut terakhir keluar
    data_sort_keluar = sorted(data_parkir, key=lambda x: x[2], reverse=True)
    for d in data_sort_keluar:
        listbox_terakhir.insert(tk.END, f"{d[0]} | {d[1]} | {d[2]} | Rp{d[3]}")

    # Urut banyak bayar
    data_sort_biaya = sorted(data_parkir, key=lambda x: x[3], reverse=True)
    for d in data_sort_biaya:
        listbox_banyak.insert(tk.END, f"{d[0]} | {d[1]} | {d[2]} | Rp{d[3]}")

# Bikin jendela
root = tk.Tk()
root.title("Aplikasi Parkir Kelompok 6")
root.geometry("650x400")

# Frame input
frame_input = tk.Frame(root)
frame_input.pack(pady=10)

tk.Label(frame_input, text="No Plat Polisi").grid(row=0, column=0, padx=5, pady=2)
entry_nopol = tk.Entry(frame_input, width=15)
entry_nopol.grid(row=0, column=1, padx=5, pady=2)

tk.Label(frame_input, text="Waktu Masuk").grid(row=1, column=0, padx=5, pady=2)
entry_masuk = tk.Entry(frame_input, width=15)
entry_masuk.grid(row=1, column=1, padx=5, pady=2)

tk.Label(frame_input, text="Waktu Keluar").grid(row=2, column=0, padx=5, pady=2)
entry_keluar = tk.Entry(frame_input, width=15)
entry_keluar.grid(row=2, column=1, padx=5, pady=2)

tk.Label(frame_input, text="Biaya").grid(row=3, column=0, padx=5, pady=2)
label_biaya = tk.Label(frame_input, text="Biaya: 0", font=("Arial", 12, "bold"))
label_biaya.grid(row=3, column=1, padx=5, pady=2)

btn_hitung = ttk.Button(frame_input, text="Hitung", command=hitung_biaya)
btn_hitung.grid(row=3, column=2, padx=10)

# Tulisan merah Biaya Per Jam
tk.Label(root, text="Biaya Per Jam", fg="red", font=("Arial", 16, "bold")).pack()
tk.Label(root, text=f"Rp. {BIAYA_PER_JAM:,}", fg="red", font=("Arial", 24, "bold")).pack(pady=5)

# Frame listbox
frame_list = tk.Frame(root)
frame_list.pack(pady=10, fill="both", expand=True)

frame_kiri = tk.Frame(frame_list)
frame_kiri.pack(side="left", padx=10, fill="both", expand=True)
tk.Label(frame_kiri, text="List Pelanggan Urut Terakhir Keluar", fg="blue").pack()
listbox_terakhir = tk.Listbox(frame_kiri, width=35, height=8)
listbox_terakhir.pack(fill="both", expand=True)

frame_kanan = tk.Frame(frame_list)
frame_kanan.pack(side="right", padx=10, fill="both", expand=True)
tk.Label(frame_kanan, text="List Pelanggan Banyak Bayar", fg="blue").pack()
listbox_banyak = tk.Listbox(frame_kanan, width=35, height=8)
listbox_banyak.pack(fill="both", expand=True)

root.mainloop()