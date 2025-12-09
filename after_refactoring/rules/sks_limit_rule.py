from .i_validation_rule import IValidationRule

class SksLimitRule(IValidationRule):
    def validate(self, m):
        if m.sks > 24:
            return "SKS melebihi batas"
        return None
