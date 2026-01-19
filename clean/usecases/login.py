class LoginCustomerUseCase:
    def __init__(self, repo):
        self.repo = repo

    def execute(self, email, password):
        customer = self.repo.get_by_email(email)
        if not customer or customer.password != password:
            raise Exception("Invalid email or password")
        return customer
