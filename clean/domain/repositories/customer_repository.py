from abc import ABC, abstractmethod

class CustomerRepository(ABC):

    @abstractmethod
    def create(self, name, email, password):
        pass

    @abstractmethod
    def get_by_email(self, email):
        pass
