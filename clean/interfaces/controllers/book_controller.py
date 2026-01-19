from infrastructure.persistence.mysql_book_repository import MySQLBookRepository
from usecases.list_book import ListBooksUseCase


class BookController:
    def list(self):
        return ListBooksUseCase(
            MySQLBookRepository()
        ).execute()
