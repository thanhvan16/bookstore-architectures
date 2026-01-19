class AddToCartUseCase:
    def __init__(self, repo):
        self.repo = repo

    def execute(self, customer_id, book_id, quantity):
        self.repo.add_book(customer_id, book_id, quantity)
