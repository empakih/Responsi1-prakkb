import tkinter as tk
from tkinter import ttk

class FuzzyTeksturNasgor:
    def __init__(self):
        pass

    def trimf(self, x, a, b, c):
        if x < a or x > c: 
            return 0.0
        elif a <= x <= b: 
            return 1.0 if b == a else (x - a) / (b - a)
        elif b < x <= c: 
            return 1.0 if c == b else (c - x) / (c - b)
        return 0.0

    def hitung(self, usia, minyak, porsi):
        # 1. FUZZIFIKASI
        # Input 1: Usia Nasi (0 - 24 Jam)
        usia_baru = self.trimf(usia, 0, 0, 5)
        usia_dingin = self.trimf(usia, 3, 8, 14)
        usia_sisa = self.trimf(usia, 10, 24, 24)

        # Input 2: Takaran Minyak (0 - 5 Sendok Makan)
        minyak_sedikit = self.trimf(minyak, 0, 0, 2)
        minyak_sedang = self.trimf(minyak, 1.5, 2.5, 3.5)
        minyak_banyak = self.trimf(minyak, 3, 5, 5)

        # Input 3: Jumlah Porsi (1 - 5 Porsi)
        porsi_sedikit = self.trimf(porsi, 1, 1, 2.5)
        porsi_sedang = self.trimf(porsi, 1.5, 3, 4.5)
        porsi_banyak = self.trimf(porsi, 3.5, 5, 5)

        # 2. INFERENSI ATURAN MAMDANI (MIN) - 27 Kombinasi Rules
        # Output 1: Skor Tekstur (0-100) -> Lembek, Pera, Berminyak
        # Output 2: Risiko Lengket di Wajan (0-100) -> Rendah, Sedang, Tinggi
        
        # --- KELOMPOK NASI BARU (BASAH) ---
        r1 = min(usia_baru, minyak_sedikit, porsi_sedikit)
        r2 = min(usia_baru, minyak_sedikit, porsi_sedang)  
        r3 = min(usia_baru, minyak_sedikit, porsi_banyak)  
        r4 = min(usia_baru, minyak_sedang, porsi_sedikit)  
        r5 = min(usia_baru, minyak_sedang, porsi_sedang)   
        r6 = min(usia_baru, minyak_sedang, porsi_banyak)   
        r7 = min(usia_baru, minyak_banyak, porsi_sedikit)  
        r8 = min(usia_baru, minyak_banyak, porsi_sedang)   
        r9 = min(usia_baru, minyak_banyak, porsi_banyak)   

        # --- KELOMPOK NASI DINGIN (SEDANG) ---
        r10 = min(usia_dingin, minyak_sedikit, porsi_sedikit) 
        r11 = min(usia_dingin, minyak_sedikit, porsi_sedang)  
        r12 = min(usia_dingin, minyak_sedikit, porsi_banyak)  
        r13 = min(usia_dingin, minyak_sedang, porsi_sedikit)  
        r14 = min(usia_dingin, minyak_sedang, porsi_sedang)   
        r15 = min(usia_dingin, minyak_sedang, porsi_banyak)   
        r16 = min(usia_dingin, minyak_banyak, porsi_sedikit)  
        r17 = min(usia_dingin, minyak_banyak, porsi_sedang)   
        r18 = min(usia_dingin, minyak_banyak, porsi_banyak)   

        # --- KELOMPOK NASI SISA KEMARIN (KERING) ---
        r19 = min(usia_sisa, minyak_sedikit, porsi_sedikit) 
        r20 = min(usia_sisa, minyak_sedikit, porsi_sedang)  
        r21 = min(usia_sisa, minyak_sedikit, porsi_banyak)  
        r22 = min(usia_sisa, minyak_sedang, porsi_sedikit)  
        r23 = min(usia_sisa, minyak_sedang, porsi_sedang)   
        r24 = min(usia_sisa, minyak_sedang, porsi_banyak)   
        r25 = min(usia_sisa, minyak_banyak, porsi_sedikit)  
        r26 = min(usia_sisa, minyak_banyak, porsi_sedang)   
        r27 = min(usia_sisa, minyak_banyak, porsi_banyak)   

        # 3. AGREGASI OUTPUT (MAX)
        # Himpunan Skor Tekstur (0 - 100)
        tekstur_lembek = max(r1, r2, r3, r5, r6, r9)
        tekstur_pera = max(r10, r11, r12, r14, r15, r18, r19, r20, r21, r23, r24, r27)
        tekstur_berminyak = max(r4, r7, r8, r13, r16, r17, r22, r25, r26)

        # Himpunan Risiko Lengket (0 - 100)
        lengket_rendah = max(r4, r7, r8, r13, r14, r16, r17, r18, r22, r23, r25, r26, r27)
        lengket_sedang = max(r5, r9, r10, r15, r19, r24)
        lengket_tinggi = max(r1, r2, r3, r6, r11, r12, r20, r21)

        # 4. DEFUZZIFIKASI (Metode Centroid)
        # Defuzzifikasi Skor Tekstur [0-100]
        num_t, den_t = 0, 0
        for x in range(0, 101, 2): 
            m_lem = min(tekstur_lembek, self.trimf(x, 0, 20, 45))
            m_per = min(tekstur_pera, self.trimf(x, 35, 55, 75))
            m_ber = min(tekstur_berminyak, self.trimf(x, 65, 85, 100))
            
            m_gab = max(m_lem, m_per, m_ber)
            num_t += x * m_gab
            den_t += m_gab
        skor_tekstur = num_t / den_t if den_t != 0 else 0

        # Defuzzifikasi Risiko Lengket [0-100]
        num_l, den_l = 0, 0
        for x in range(0, 101, 2):
            m_ren = min(lengket_rendah, self.trimf(x, 0, 20, 45))
            m_sed = min(lengket_sedang, self.trimf(x, 35, 50, 65))
            m_tin = min(lengket_tinggi, self.trimf(x, 55, 85, 100))
            
            m_gab = max(m_ren, m_sed, m_tin)
            num_l += x * m_gab
            den_l += m_gab
        skor_lengket = num_l / den_l if den_l != 0 else 0

        return skor_tekstur, skor_lengket

class AppFuzzyTekstur(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistem Fuzzy: Prediksi Tekstur Nasi Goreng")
        self.geometry("620x550")
        self.resizable(False, False)
        
        self.sistem_fuzzy = FuzzyTeksturNasgor()
        self.setup_ui()

    def setup_ui(self):
        ttk.Label(self, text="Prediksi Tekstur Nasi Goreng & Kelengketan", font=("Arial", 14, "bold")).pack(pady=10)
        ttk.Label(self, text="Atur kondisi nasi, porsi, dan minyak untuk melihat hasilnya.", font=("Arial", 10, "italic")).pack(pady=0)

        form_frame = ttk.Frame(self)
        form_frame.pack(pady=15, padx=20, fill='x')

        ttk.Label(form_frame, text="Usia Nasi (Jam sejak matang):", font=("Arial", 10)).grid(row=0, column=0, sticky='w', pady=15)
        self.var_usia = tk.DoubleVar(value=12.0)
        scale_usia = tk.Scale(form_frame, from_=0.0, to=24.0, resolution=1.0, orient=tk.HORIZONTAL, variable=self.var_usia, length=250)
        scale_usia.grid(row=0, column=1, padx=10)

        ttk.Label(form_frame, text="Takaran Minyak (Sendok Makan):", font=("Arial", 10)).grid(row=1, column=0, sticky='w', pady=15)
        self.var_minyak = tk.DoubleVar(value=2.5)
        scale_minyak = tk.Scale(form_frame, from_=0.0, to=5.0, resolution=0.5, orient=tk.HORIZONTAL, variable=self.var_minyak, length=250)
        scale_minyak.grid(row=1, column=1, padx=10)

        ttk.Label(form_frame, text="Jumlah Porsi (1 - 5 Porsi):", font=("Arial", 10)).grid(row=2, column=0, sticky='w', pady=15)
        self.var_porsi = tk.DoubleVar(value=2.0)
        scale_porsi = tk.Scale(form_frame, from_=1.0, to=5.0, resolution=0.5, orient=tk.HORIZONTAL, variable=self.var_porsi, length=250)
        scale_porsi.grid(row=2, column=1, padx=10)

        btn_fuzzy = ttk.Button(self, text="Prediksi Hasil Masakan", command=self.proses_fuzzy)
        btn_fuzzy.pack(pady=10)

        hasil_frame = ttk.LabelFrame(self, text="Hasil Analisis Sistem Fuzzy", padding=10)
        hasil_frame.pack(fill='x', padx=20, pady=5)

        self.lbl_tekstur = ttk.Label(hasil_frame, text="Tekstur Akhir : -", font=("Arial", 12, "bold"), foreground="blue")
        self.lbl_tekstur.pack(pady=5)

        self.lbl_lengket = ttk.Label(hasil_frame, text="Risiko Lengket : -", font=("Arial", 12, "bold"), foreground="red")
        self.lbl_lengket.pack(pady=5)

    def proses_fuzzy(self):
        usia = self.var_usia.get()
        minyak = self.var_minyak.get()
        porsi = self.var_porsi.get()

        tekstur, lengket = self.sistem_fuzzy.hitung(usia, minyak, porsi)

        # Interpretasi Skor Tekstur
        if tekstur < 40:
            kat_tekstur = "Lembek / Berair (Kurang Enak)"
            warna_t = "gray"
        elif tekstur <= 65:
            kat_tekstur = "Pera Sempurna (Tekstur Ideal!)"
            warna_t = "green"
        else:
            kat_tekstur = "Terlalu Berminyak / Greasy"
            warna_t = "orange"

        # Interpretasi Risiko Lengket
        if lengket < 40:
            kat_lengket = "Aman (Wajan Licin)"
            warna_l = "green"
        elif lengket <= 65:
            kat_lengket = "Agak Lengket (Perlu Sering Diaduk)"
            warna_l = "orange"
        else:
            kat_lengket = "Sangat Lengket (Rawan Berkerak)"
            warna_l = "red"

        self.lbl_tekstur.config(text=f"Tekstur Nasi : {tekstur:.1f}/100 -> {kat_tekstur}", foreground=warna_t)
        self.lbl_lengket.config(text=f"Risiko Lengket : {lengket:.1f}% -> {kat_lengket}", foreground=warna_l)

if __name__ == "__main__":
    app = AppFuzzyTekstur()
    app.mainloop()