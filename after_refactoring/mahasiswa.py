class Mahasiswa:
    def __init__(self, sks, matkul_diambil, matkul_lulus, jadwal=None, jadwal_bentrok=None):
        self.sks = sks
        self.matkul_diambil = matkul_diambil
        self.matkul_lulus = matkul_lulus
        self.jadwal = jadwal or []
        self.jadwal_bentrok = jadwal_bentrok or []
