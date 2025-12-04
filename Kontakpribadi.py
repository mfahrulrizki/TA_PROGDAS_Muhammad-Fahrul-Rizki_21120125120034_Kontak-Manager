import tkinter as tk
from tkinter import ttk, messagebox
import json
from datetime import datetime

DATA_FILE = "kontak.json"
kontak_data = []
reminder_data = []

def load_data():
    global kontak_data, reminder_data
    try:
        with open(DATA_FILE, 'r') as f:
            data = json.load(f)
            kontak_data = data.get('kontak', [])
            reminder_data = data.get('reminder', [])
    except:
        kontak_data = []
        reminder_data = []

def save_data():
    with open(DATA_FILE, 'w') as f:
        json.dump({'kontak': kontak_data, 'reminder': reminder_data}, f, indent=2)

class AplikasiKontak:
    def __init__(self, root):
        self.root = root
        self.root.title("Kontak Manager")
        self.root.geometry("700x500")
        load_data()
        
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True)
        
        self.tab1 = ttk.Frame(self.notebook)
        self.notebook.add(self.tab1, text='📞 Kontak')
        self.buat_tab1()
        
        self.tab2 = ttk.Frame(self.notebook)
        self.notebook.add(self.tab2, text='📊 Dashboard')
        self.buat_tab2()
        
        self.tab3 = ttk.Frame(self.notebook)
        self.notebook.add(self.tab3, text='⏰ Reminder')
        self.buat_tab3()
        
        self.refresh_semua()
    
    def buat_tab1(self):
        frame_input = ttk.LabelFrame(self.tab1, text="Tambah Kontak", padding=10)
        frame_input.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(frame_input, text="Nama:").grid(row=0, column=0)
        self.entry_nama = ttk.Entry(frame_input, width=20)
        self.entry_nama.grid(row=0, column=1, padx=5)
        
        ttk.Label(frame_input, text="Nomor:").grid(row=0, column=2)
        self.entry_nomor = ttk.Entry(frame_input, width=15)
        self.entry_nomor.grid(row=0, column=3, padx=5)
        
        ttk.Button(frame_input, text="Tambah", command=self.tambah_kontak).grid(row=0, column=4, padx=5)
        
        frame_list = ttk.LabelFrame(self.tab1, text="Daftar Kontak", padding=10)
        frame_list.pack(fill='both', expand=True, padx=10, pady=5)
        
        self.listbox = tk.Listbox(frame_list, height=15)
        self.listbox.pack(side='left', fill='both', expand=True)
        
        scrollbar = ttk.Scrollbar(frame_list, orient='vertical', command=self.listbox.yview)
        self.listbox.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side='right', fill='y')
        
        frame_btn = ttk.Frame(self.tab1)
        frame_btn.pack(fill='x', padx=10, pady=5)
        ttk.Button(frame_btn, text="Hapus", command=self.hapus_kontak).pack(side='left', padx=5)
        ttk.Button(frame_btn, text="Refresh", command=self.refresh_semua).pack(side='left', padx=5)
    
    def tambah_kontak(self):
        nama = self.entry_nama.get()
        nomor = self.entry_nomor.get()
        
        if nama and nomor:
            kontak_data.append({'nama': nama, 'nomor': nomor})
            save_data()
            self.entry_nama.delete(0, 'end')
            self.entry_nomor.delete(0, 'end')
            self.refresh_semua()
            messagebox.showinfo("Sukses", f"Kontak {nama} ditambahkan!")
        else:
            messagebox.showwarning("Peringatan", "Isi nama dan nomor!")
    
    def hapus_kontak(self):
        try:
            index = self.listbox.curselection()[0]
            nama = kontak_data[index]['nama']
            kontak_data.pop(index)
            save_data()
            self.refresh_semua()
            messagebox.showinfo("Sukses", f"Kontak {nama} dihapus!")
        except:
            messagebox.showwarning("Peringatan", "Pilih kontak dulu!")
    
    def buat_tab2(self):
        frame_stats = ttk.LabelFrame(self.tab2, text="Statistik", padding=10)
        frame_stats.pack(fill='x', padx=10, pady=5)
        
        self.label_total = ttk.Label(frame_stats, text="Total Kontak: 0", font=('Arial', 12))
        self.label_total.pack()
        
        frame_bday = ttk.LabelFrame(self.tab2, text="Ulang Tahun", padding=10)
        frame_bday.pack(fill='both', expand=True, padx=10, pady=5)
        
        self.list_bday = tk.Listbox(frame_bday, height=8)
        self.list_bday.pack(fill='both', expand=True)
        
        frame_input = ttk.Frame(frame_bday)
        frame_input.pack(fill='x', pady=5)
        
        ttk.Label(frame_input, text="Tanggal (DD-MM):").pack(side='left')
        self.entry_tanggal = ttk.Entry(frame_input, width=10)
        self.entry_tanggal.pack(side='left', padx=5)
        
        ttk.Button(frame_input, text="Set", command=self.tambah_ultah).pack(side='left')
    
    def tambah_ultah(self):
        try:
            index = self.listbox.curselection()[0]
            tanggal = self.entry_tanggal.get()
            if tanggal:
                kontak_data[index]['ultah'] = tanggal
                save_data()
                self.refresh_semua()
                self.entry_tanggal.delete(0, 'end')
        except:
            messagebox.showwarning("Peringatan", "Pilih kontak di Tab 1 dulu!")
    
    def buat_tab3(self):

        frame_input = ttk.LabelFrame(self.tab3, text="Tambah Reminder", padding=10)
        frame_input.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(frame_input, text="Keterangan:").grid(row=0, column=0)
        self.entry_reminder = ttk.Entry(frame_input, width=30)
        self.entry_reminder.grid(row=0, column=1, padx=5)
        
        ttk.Label(frame_input, text="Tanggal (DD-MM):").grid(row=0, column=2)
        self.entry_tgl_reminder = ttk.Entry(frame_input, width=10)
        self.entry_tgl_reminder.grid(row=0, column=3, padx=5)
        ttk.Button(frame_input, text="Tambah", command=self.tambah_reminder).grid(row=0, column=4, padx=5)
        
        frame_list = ttk.LabelFrame(self.tab3, text="Daftar Reminder", padding=10)
        frame_list.pack(fill='both', expand=True, padx=10, pady=5)
        
        self.list_reminder = tk.Listbox(frame_list, height=12)
        self.list_reminder.pack(fill='both', expand=True)
        
        ttk.Button(frame_list, text="Hapus", command=self.hapus_reminder).pack(pady=5)
    
    def tambah_reminder(self):
        desc = self.entry_reminder.get()
        tgl = self.entry_tgl_reminder.get()
        
        if desc and tgl:
            reminder_data.append({'desc': desc, 'tanggal': tgl})
            save_data()
            self.entry_reminder.delete(0, 'end')
            self.entry_tgl_reminder.delete(0, 'end')
            self.refresh_semua()
        else:
            messagebox.showwarning("Peringatan", "Isi keterangan dan tanggal!")
    
    def hapus_reminder(self):
        try:
            index = self.list_reminder.curselection()[0]
            reminder_data.pop(index)
            save_data()
            self.refresh_semua()
        except:
            messagebox.showwarning("Peringatan", "Pilih reminder dulu!")
    
    def refresh_semua(self):
        self.listbox.delete(0, 'end')
        for kontak in kontak_data:
            self.listbox.insert('end', f"{kontak['nama']} - {kontak['nomor']}")
        
        self.label_total.config(text=f"Total Kontak: {len(kontak_data)}")
        
        self.list_bday.delete(0, 'end')
        for kontak in kontak_data:
            if 'ultah' in kontak:
                self.list_bday.insert('end', f"🎂 {kontak['nama']}: {kontak['ultah']}")
        
        self.list_reminder.delete(0, 'end')
        for rem in reminder_data:
            self.list_reminder.insert('end', f"📅 {rem['tanggal']}: {rem['desc']}")

if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiKontak(root)
    root.mainloop()