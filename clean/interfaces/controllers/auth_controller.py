from infrastructure.persistence.mysql_customer_repository import MySQLCustomerRepository
from usecases.register import RegisterCustomerUseCase
from usecases.login import LoginCustomerUseCase

class AuthController:

    def register(self, name, email, password):
        repo = MySQLCustomerRepository()
        return RegisterCustomerUseCase(repo).execute(name, email, password)

    def login(self, email, password):
        repo = MySQLCustomerRepository()
        return LoginCustomerUseCase(repo).execute(email, password)
