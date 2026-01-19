from infrastructure.persistence.mysql_cart_repository import MySQLCartRepository
from usecases.add_to_cart import AddToCartUseCase
from usecases.view_cart import ViewCartUseCase


class CartController:

    def add(self, customer_id, book_id, quantity):
        AddToCartUseCase(
            MySQLCartRepository()
        ).execute(customer_id, book_id, quantity)

    def view(self, customer_id):
        return ViewCartUseCase(
            MySQLCartRepository()
        ).execute(customer_id)
