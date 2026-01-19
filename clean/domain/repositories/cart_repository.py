from abc import ABC, abstractmethod

class CartRepository(ABC):

    @abstractmethod
    def add_book(self, customer_id, book_id, quantity):
        pass

    @abstractmethod
    def get_cart(self, customer_id):
        pass
