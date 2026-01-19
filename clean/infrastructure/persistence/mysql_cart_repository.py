from domain.entities.cart_item import CartItem
from domain.repositories.cart_repository import CartRepository
from store.models import Cart as CartModel
from store.models import CartItem as CartItemModel
from store.models import Book as BookModel


class MySQLCartRepository(CartRepository):

    def _get_or_create_cart(self, customer_id):
        cart, _ = CartModel.objects.get_or_create(
            customer_id=customer_id
        )
        return cart

    def add_book(self, customer_id, book_id, quantity):
        cart = self._get_or_create_cart(customer_id)

        item, created = CartItemModel.objects.get_or_create(
            cart=cart,
            book_id=book_id,
            defaults={'quantity': quantity}
        )

        if not created:
            item.quantity += quantity
            item.save()

    def get_cart(self, customer_id):
        cart = self._get_or_create_cart(customer_id)

        items = CartItemModel.objects.filter(cart=cart).select_related('book')

        return [
            CartItem(
                i.id,
                i.book,
                i.quantity
            )
            for i in items
        ]
