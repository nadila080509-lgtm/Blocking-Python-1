import tkinter as tk
from tkinter import ttk, messagebox

def simpan_data():
    data = f"""
    Nama Lengkap: {entry_nama.get()}
    Tanggal Lahir: {entry_tgl.get()}
    Asal Sekolah: {entry_sekolah.get()}
    NISN: {entry_nisn.get()}
    Nama Ayah: {entry_ayah.get()}
    Nama Ibu: {entry_ibu.get()}
    No HP: {entry_hp.get()}
    Alamat: {text_alamat.get("1.0", tk.END).strip()}
    """
    messagebox.showinfo("Data Tersimpan", "Data berhasil disimpan!" + data)

def hapus_data():
    entry_nama.delete(0, tk.END)
    entry_tgl.delete(0, tk.END)
    entry_sekolah.delete(0, tk.END)
    entry_nisn.delete(0, tk.END)
    entry_ayah.delete(0, tk.END)
    entry_ibu.delete(0, tk.END)
    entry_hp.delete(0, tk.END)
    text_alamat.delete("1.0", tk.END)

# Bikin jendela
root = tk.Tk()
root.title("MainWindow")
root.geometry("500x450")
root.configure(bg="#d0f0f0") # background biru muda

# Judul
label_judul = tk.Label(root, text="DATA SISWA BARU", font=("Arial", 18, "bold"), bg="#a0e0e0", pady=10)
label_judul.pack(fill="x")

# Frame form
frame_form = tk.Frame(root, bg="#d0f0f0", padx=20, pady=20)
frame_form.pack(fill="both", expand=True)

# Baris 1: Nama Lengkap
tk.Label(frame_form, text="Nama Lengkap", bg="#d0f0f0").grid(row=0, column=0, sticky="w", pady=2)
entry_nama = tk.Entry(frame_form, width=40)
entry_nama.grid(row=1, column=0, pady=2)

# Baris 2: Tanggal Lahir
tk.Label(frame_form, text="Tanggal Lahir", bg="#d0f0f0").grid(row=2, column=0, sticky="w", pady=2)
entry_tgl = tk.Entry(frame_form, width=40)
entry_tgl.grid(row=3, column=0, pady=2)

# Baris 3: Asal Sekolah
tk.Label(frame_form, text="Asal Sekolah", bg="#d0f0f0").grid(row=4, column=0, sticky="w", pady=2)
entry_sekolah = tk.Entry(frame_form, width=40)
entry_sekolah.grid(row=5, column=0, pady=2)

# Baris 4: NISN
tk.Label(frame_form, text="NISN", bg="#d0f0f0").grid(row=6, column=0, sticky="w", pady=2)
entry_nisn = tk.Entry(frame_form, width=40)
entry_nisn.grid(row=7, column=0, pady=2)

# Baris 5: Nama Ayah
tk.Label(frame_form, text="Nama Ayah", bg="#d0f0f0").grid(row=8, column=0, sticky="w", pady=2)
entry_ayah = tk.Entry(frame_form, width=40)
entry_ayah.grid(row=9, column=0, pady=2)

# Baris 6: Nama Ibu
tk.Label(frame_form, text="Nama Ibu", bg="#d0f0f0").grid(row=10, column=0, sticky="w", pady=2)
entry_ibu = tk.Entry(frame_form, width=40)
entry_ibu.grid(row=11, column=0, pady=2)

# Baris 7: No HP
tk.Label(frame_form, text="Nomor Telepon / HP", bg="#d0f0f0").grid(row=12, column=0, sticky="w", pady=2)
entry_hp = tk.Entry(frame_form, width=40)
entry_hp.grid(row=13, column=0, pady=2)

# Baris 8: Alamat pakai Textbox
tk.Label(frame_form, text="Alamat", bg="#d0f0f0").grid(row=14, column=0, sticky="w", pady=2)
text_alamat = tk.Text(frame_form, width=40, height=4)
text_alamat.grid(row=15, column=0, pady=2)

# Frame tombol bawah
frame_tombol = tk.Frame(root, bg="#a0e0e0", pady=10)
frame_tombol.pack(fill="x", side="bottom")

btn_hapus = tk.Button(frame_tombol, text="Hapus", bg="tomato", fg="white", width=10, command=hapus_data)
btn_hapus.pack(side="right", padx=10)

btn_simpan = tk.Button(frame_tombol, text="Simpan", bg="tomato", fg="white", width=10, command=simpan_data)
btn_simpan.pack(side="right", padx=10)

root.mainloop()