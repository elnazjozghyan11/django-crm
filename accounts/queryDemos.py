
"""
Django QuerySet Demos
A reference for working with database records.
"""

from accounts.models import Customer


# 1. Get all customers
all_customers = Customer.objects.all()


# 2. Filter customers
active_customers = Customer.objects.filter(is_active=True)


# 3. Exclude customers
inactive_customers = Customer.objects.exclude(is_active=True)


# 4. Get one customer by ID
customer = Customer.objects.get(id=1)


# 5. Order customers
customers_by_name = Customer.objects.order_by('name')
customers_by_date = Customer.objects.order_by('-date_created')


# 6. Count customers
total_customers = Customer.objects.count()


# 7. First and last customer
first_customer = Customer.objects.first()
last_customer = Customer.objects.last()


# 8. Search by name
search_results = Customer.objects.filter(name__icontains='ali')


# 9. Search by email
email_results = Customer.objects.filter(email__icontains='gmail')


# 10. Limit results
recent_customers = Customer.objects.all()[:5]


# 11. Check if customers exist
has_customers = Customer.objects.exists()


# 12. Get or create a customer
customer, created = Customer.objects.get_or_create(
    email='ali@example.com',
    defaults={'name': 'Ali'}
)
