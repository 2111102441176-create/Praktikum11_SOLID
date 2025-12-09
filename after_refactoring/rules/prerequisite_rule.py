from .i_validation_rule import IValidationRule

class PrerequisiteRule(IValidationRule):
    def validate(self, m):
        if "PBO" in m.matkul_diambil and "Algoritma" not in m.matkul_lulus:
            return "Belum lulus prasyarat Algoritma"
        return None
