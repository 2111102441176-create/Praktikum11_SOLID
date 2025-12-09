class RegistrationService:
    def __init__(self, rules):
        self.rules = rules

    def validate(self, m):
        for rule in self.rules:
            result = rule.validate(m)
            if result:
                return result
        return "Registrasi valid"
