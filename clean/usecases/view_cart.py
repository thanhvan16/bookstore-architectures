class ViewCartUseCase:
    def __init__(self, repo):
        self.repo = repo

    def execute(self, customer_id):
        return self.repo.get_cart(customer_id)
