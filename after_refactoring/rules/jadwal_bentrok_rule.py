from .i_validation_rule import IValidationRule

class JadwalBentrokRule(IValidationRule):
    def validate(self, m):
        for j in m.jadwal:
            if j in m.jadwal_bentrok:
                return f"Jadwal bentrok pada: {j}"
        return None
