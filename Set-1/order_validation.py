from dataclasses import dataclass, replace
from datetime import date
from functools import reduce, partial
from decimal import Decimal
import re

TODAY = date(2026, 12, 10)  # Fixed date for reproducible sample tests

@dataclass
class Order:
    order_id: int
    amount: int
    pincode: str
    stock_available: bool
    coupon_expiry: date | None
    payment_mode: str

# Task 1: Individual reusable rules

def valid_amount(order):
    return order.amount > 0

def valid_pincode(order):
    return re.fullmatch(r'[1-9][0-9]{5}', order.pincode) is not None

def available_stock(order):
    return order.stock_available

def valid_coupon(order):
    return order.coupon_expiry is None or order.coupon_expiry >= TODAY

def allowed_payment(order):
    return order.payment_mode in {'UPI', 'CARD', 'COD'}

# Task 2: Rule combinators

def and_(*rules):
    return lambda order: all(rule(order) for rule in rules)

def or_(*rules):
    return lambda order: any(rule(order) for rule in rules)

def negate(rule):
    return lambda order: not rule(order)

validate = and_(valid_amount, valid_pincode, available_stock,
                valid_coupon, allowed_payment)

# Task 3: Aggregate accepted order amounts

def order_totals(orders):
    amounts = list(map(lambda order: order.amount, orders))
    return reduce(lambda a, b: a + b, amounts, 0), reduce(max, amounts, 0)

# Task 4: Illustrative tax calculators (not actual statutory rates)

def calculate_tax(amount, rate):
    if amount < 0:
        raise ValueError('Amount cannot be negative')
    return (Decimal(str(amount)) * Decimal(str(rate)) / 100).quantize(Decimal('0.01'))

tamil_nadu_tax = partial(calculate_tax, rate=5)
kerala_tax = partial(calculate_tax, rate=8)
karnataka_tax = partial(calculate_tax, rate=10)

# Task 5: Explicit optional return and safe consumption

def find_order_by_id(orders, order_id) -> Order | None:
    for order in orders:
        if order.order_id == order_id:
            return order
    return None  # Explicit, documented not-found result

def describe_order(orders, order_id):
    if (order := find_order_by_id(orders, order_id)) is None:
        return f'Order {order_id} not found'
    return f'Order {order_id}: amount = {order.amount}'


def sample_orders():
    base = Order(1, 500, '600001', True, None, 'UPI')
    return [base, replace(base, order_id=2, amount=0),
            replace(base, order_id=3, pincode='123'),
            replace(base, order_id=4, stock_available=False),
            replace(base, order_id=5, coupon_expiry=date(2026, 12, 9)),
            replace(base, order_id=6, payment_mode='CHEQUE'),
            replace(base, order_id=7, amount=1200, payment_mode='CARD'),
            replace(base, order_id=8, amount=800, coupon_expiry=TODAY),
            replace(base, order_id=9, amount=1500, payment_mode='COD'),
            replace(base, order_id=10, amount=300, stock_available=False)]


def main():
    orders = sample_orders()
    print('TASK 1: Individual validation rules')
    print('ID | Amount | Pincode | Stock | Coupon | Payment')
    for order in orders:
        print(order.order_id, *[rule(order) for rule in (valid_amount, valid_pincode, available_stock, valid_coupon, allowed_payment)], sep=' | ')
    print('\nTASK 2: Combined rules')
    accepted = list(filter(validate, orders))
    print('Accepted:', [o.order_id for o in accepted])
    print('Rejected:', [o.order_id for o in filter(negate(validate), orders)])
    print('Invalid amount OR unavailable stock:', [o.order_id for o in filter(or_(negate(valid_amount), negate(available_stock)), orders)])
    print('\nTASK 3: Accepted order totals')
    total, highest = order_totals(accepted)
    print('Total payable:', total, '| Highest:', highest)
    print('\nTASK 4: Sample tax on 1000')
    for name, calculator in [('Tamil Nadu', tamil_nadu_tax), ('Kerala', kerala_tax), ('Karnataka', karnataka_tax)]:
        print(name, calculator(1000))
    print('\nTASK 5: Safe lookup')
    print(describe_order(orders, 7))
    print(describe_order(orders, 99))

if __name__ == '__main__':
    main()
