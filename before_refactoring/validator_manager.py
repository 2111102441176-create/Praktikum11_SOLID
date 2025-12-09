class ValidatorManager:
    def validate(self, m):
        if m.sks > 24:
            return "SKS melebihi batas"
        if "PBO" in m.matkul_diambil and "Algoritma" not in m.matkul_lulus:
            return "Belum lulus prasyarat"
        return "Registrasi valid"
