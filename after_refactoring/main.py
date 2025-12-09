from mahasiswa import Mahasiswa
from registration_service import RegistrationService
from rules.sks_limit_rule import SksLimitRule
from rules.prerequisite_rule import PrerequisiteRule
from rules.jadwal_bentrok_rule import JadwalBentrokRule

if __name__ == "__main__":
    m = Mahasiswa(
        sks=26,
        matkul_diambil=["PBO"],
        matkul_lulus=["Basis Data"],
        jadwal=["Senin 08.00"],
        jadwal_bentrok=["Senin 08.00"]
    )

    rules = [
        SksLimitRule(),
        PrerequisiteRule(),
        JadwalBentrokRule()
    ]

    service = RegistrationService(rules)
    print(service.validate(m))
