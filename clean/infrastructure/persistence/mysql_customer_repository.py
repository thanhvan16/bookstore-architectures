from domain.entities.customer import Customer
from domain.repositories.customer_repository import CustomerRepository
from store.models import Customer as CustomerModel


class MySQLCustomerRepository(CustomerRepository):

    def create(self, name, email, password):
        obj = CustomerModel.objects.create(
            name=name,
            email=email,
            password=password
        )
        return Customer(obj.id, obj.name, obj.email, obj.password)

    def get_by_email(self, email):
        try:
            c = CustomerModel.objects.get(email=email)
            return Customer(c.id, c.name, c.email, c.password)
        except CustomerModel.DoesNotExist:
            return None
