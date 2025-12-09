from abc import ABC, abstractmethod

class IValidationRule(ABC):
    @abstractmethod
    def validate(self, m):
        pass
