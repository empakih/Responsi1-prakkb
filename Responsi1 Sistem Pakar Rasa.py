import tkinter as tk
from tkinter import ttk

class SistemPakarRasa:
    def __init__(self):
        # Basis Pengetahuan
        self.rules = {
            "Terlalu Asin": {
                "Berkuah": "Solusi: Tambahkan potongan kentang mentah, wortel, atau apel dan rebus selama 10-15 menit untuk menyerap kelebihan garam. Anda juga bisa menambahkan sedikit air atau kaldu tawar.",
                "Kering/Tumis": "Solusi: Tambahkan sedikit gula pasir, madu, atau perasan jeruk nipis/lemon untuk menyeimbangkan dan menyamarkan rasa asin."
            },
            "Terlalu Manis": {
                "Berkuah": "Solusi: Tambahkan sedikit garam, perasan jeruk nipis, atau cuka apel. Rasa asam sangat efektif menetralkan rasa manis yang berlebihan.",
                "Kering/Tumis": "Solusi: Tambahkan sedikit bubuk cabai, lada hitam, atau rempah-rempah gurih untuk memecah dominasi rasa manis."
            },
            "Terlalu Pedas": {
                "Berkuah": "Solusi: Tambahkan produk susu seperti santan, susu cair, atau yogurt tanpa rasa. Lemak susu sangat efektif melarutkan dan menetralkan capsaicin (zat pedas).",
                "Kering/Tumis": "Solusi: Tambahkan sedikit rasa manis (seperti gula atau kecap manis), atau sajikan bersama bahan pelengkap yang menetralisir pedas seperti acar atau mentimun."
            },
            "Terlalu Asam": {
                "Berkuah": "Solusi: Tambahkan sejumput baking soda (akan sedikit berbusa) karena baking soda bersifat basa dan akan menetralkan asam. Alternatif lain, tambahkan sedikit gula.",
                "Kering/Tumis": "Solusi: Tambahkan sedikit gula pasir, madu, atau kecap manis untuk menyeimbangkan tingkat keasaman."
            },
            "Pahit / Gosong": {
                "Berkuah": "Solusi: JANGAN mengerok bagian bawah panci! Segera pindahkan bagian yang belum gosong ke panci baru. Tambahkan sedikit gula atau madu untuk menutupi sisa rasa pahit.",
                "Kering/Tumis": "Solusi: Pisahkan bagian yang gosong. Jika ada rasa pahit tersisa, tambahkan sedikit perasan jeruk nipis atau kaldu jamur untuk memanipulasi profil rasa."
            }
        }

    def diagnosa(self, masalah, jenis_masakan):
        try:
            return self.rules[masalah][jenis_masakan]
        except KeyError:
            return "Maaf, sistem tidak dapat menemukan solusi untuk kombinasi masalah tersebut."

class AppSistemPakar(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistem Pakar: Penyelamatan Rasa Masakan")
        self.geometry("550x400")
        self.resizable(False, False)
        
        self.sistem_pakar = SistemPakarRasa()
        self.setup_ui()

    def setup_ui(self):
        ttk.Label(self, text="Diagnosis Kegagalan Rasa & Solusi", font=("Arial", 14, "bold")).pack(pady=15)

        form_frame = ttk.Frame(self)
        form_frame.pack(pady=10, padx=20, fill='x')

        ttk.Label(form_frame, text="Pilih Masalah Rasa:", font=("Arial", 11)).grid(row=0, column=0, sticky='w', pady=5)
        self.var_masalah = tk.StringVar()
        combo_masalah = ttk.Combobox(form_frame, textvariable=self.var_masalah, state="readonly", width=30)
        combo_masalah['values'] = ("Terlalu Asin", "Terlalu Manis", "Terlalu Pedas", "Terlalu Asam", "Pahit / Gosong")
        combo_masalah.grid(row=0, column=1, padx=10, pady=5)
        combo_masalah.current(0)

        ttk.Label(form_frame, text="Pilih Jenis Masakan:", font=("Arial", 11)).grid(row=1, column=0, sticky='w', pady=5)
        self.var_jenis = tk.StringVar()
        combo_jenis = ttk.Combobox(form_frame, textvariable=self.var_jenis, state="readonly", width=30)
        combo_jenis['values'] = ("Berkuah", "Kering/Tumis")
        combo_jenis.grid(row=1, column=1, padx=10, pady=5)
        combo_jenis.current(0)

        btn_diagnosa = ttk.Button(self, text="Diagnosa & Temukan Solusi", command=self.proses_diagnosa)
        btn_diagnosa.pack(pady=15)

        ttk.Label(self, text="Rekomendasi Solusi:", font=("Arial", 11, "bold")).pack(anchor='w', padx=20)
        self.text_solusi = tk.Text(self, height=8, width=60, wrap="word", font=("Arial", 10))
        self.text_solusi.pack(padx=20, pady=5)
        self.text_solusi.insert(tk.END, "Silakan pilih masalah dan klik tombol diagnosa...")
        self.text_solusi.config(state=tk.DISABLED)

    def proses_diagnosa(self):
        masalah = self.var_masalah.get()
        jenis = self.var_jenis.get()
        solusi = self.sistem_pakar.diagnosa(masalah, jenis)
        
        self.text_solusi.config(state=tk.NORMAL)
        self.text_solusi.delete(1.0, tk.END)
        self.text_solusi.insert(tk.END, f"Analisis: Hidangan {jenis} yang {masalah}\n\n{solusi}")
        self.text_solusi.config(state=tk.DISABLED)

if __name__ == "__main__":
    app = AppSistemPakar()
    app.mainloop()