class RegisterCustomerUseCase:
    def __init__(self, repo):
        self.repo = repo

    def execute(self, name, email, password):
        if self.repo.get_by_email(email):
            raise Exception("Email already exists")
        return self.repo.create(name, email, password)
