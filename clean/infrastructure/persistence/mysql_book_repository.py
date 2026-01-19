from domain.entities.book import Book
from domain.repositories.book_repository import BookRepository
from store.models import Book as BookModel


class MySQLBookRepository(BookRepository):

    def get_all(self):
        return [
            Book(b.id, b.title, b.author, b.price, b.stock)
            for b in BookModel.objects.all()
        ]
