import unittest
from dataclasses import dataclass
from functools import reduce
from decimal import Decimal


# Task 1: Callable discount class
class DiscountRule:
    def __init__(self, name, value, fixed=False):
        self.name = name
        self.value = Decimal(str(value))
        self.fixed = fixed

    def __call__(self, fee):
        fee = Decimal(str(fee))
        discount = self.value if self.fixed else fee * self.value / 100
        return max(Decimal('0'), fee - discount).quantize(Decimal('0.01'))


early_bird = DiscountRule('Early-bird', 10)
sibling = DiscountRule('Sibling', 5)
scholarship = DiscountRule('Scholarship', 1000, fixed=True)


# Task 2: Apply discounts in the given order
def apply_discounts(fee, rules):
    return reduce(lambda amount, rule: rule(amount), rules, Decimal(str(fee)))


# Task 3: Original and refactored functions
# Only active students are charged; eligible students get 10% off.
def original_fees(records):
    result = []
    for name, fee, active, eligible in records:
        if active:
            if eligible:
                fee = fee * 90 // 100
            result.append((name, fee))
    return result


def refactored_fees(records):
    calculate = lambda fee, eligible: fee * 90 // 100 if eligible else fee
    return [(name, calculate(fee, eligible))
            for name, fee, active, eligible in records if active]


# Task 4: Bound methods and constructor references
@dataclass
class Student:
    name: str
    fee: int


class FeeService:
    def sort_key(self, student):
        return student.fee

    def payable(self, student):
        return early_bird(student.fee)

    def full_fee(self, student):
        return student.fee


# Task 5: Closure late binding and fix
def closure_examples():
    wrong = [lambda fee: fee * rate / 100 for rate in (5, 10, 15)]
    fixed = [lambda fee, rate=rate: fee * rate / 100
             for rate in (5, 10, 15)]
    return wrong, fixed


def main():
    fee = Decimal('10000')
    rules = [early_bird, sibling, scholarship]
    print('TASK 1 - Callable discounts (base fee: 10000)')
    for rule in rules:
        print(f'{rule.name}: {rule(fee)}')

    print('\nTASK 2 - Discount chain')
    amount = fee
    for rule in rules:
        new_amount = rule(amount)
        print(f'{rule.name}: {amount} -> {new_amount}')
        amount = new_amount
    print('Final payable:', apply_discounts(fee, rules))
    print('Reverse order payable:', apply_discounts(fee, rules[::-1]))

    print('\nTASK 3 - Refactoring')
    records = [('Asha', 10000, True, True), ('Ravi', 8000, True, False),
               ('Meena', 9000, False, True)]
    print('Original:', original_fees(records))
    print('Refactored:', refactored_fees(records))
    print('Same behaviour:', original_fees(records) == refactored_fees(records))

    print('\nTASK 4 - Callable references')
    service = FeeService()
    students = list(map(Student, ['Asha', 'Ravi'], [10000, 8000]))
    print('Constructor via map:', students)
    print('Sorted via bound method:', sorted(students, key=service.sort_key))
    print('Payable via bound method and map:', list(map(service.payable, students)))
    dispatch = {'full': service.full_fee, 'discounted': service.payable,
                'create': Student}
    print('Dispatch full:', dispatch['full'](students[0]))
    print('Dispatch discounted:', dispatch['discounted'](students[0]))
    print('Dispatch constructor:', dispatch['create']('Kiran', 7000))

    print('\nTASK 5 - Late binding')
    wrong, fixed = closure_examples()
    print('Before:', [fn(1000) for fn in wrong])
    print('After:', [fn(1000) for fn in fixed])
    print('Default arguments capture each rate when the lambda is created.')


# Unit-test-style assertions for all five tasks
class TestFeeEngine(unittest.TestCase):
    def test_callable_rules(self):
        assert early_bird(10000) == 9000
        assert sibling(10000) == 9500
        assert scholarship(10000) == 9000
        assert scholarship(500) == 0

    def test_discount_order(self):
        rules = [early_bird, sibling, scholarship]
        assert apply_discounts(10000, rules) == 7550
        assert apply_discounts(10000, rules[::-1]) == 7695
        assert apply_discounts(10000, []) == 10000

    def test_refactoring(self):
        data = [('A', 10000, True, True), ('B', 8000, True, False),
                ('C', 9000, False, True)]
        assert original_fees(data) == refactored_fees(data) == [('A', 9000), ('B', 8000)]
        assert original_fees([]) == refactored_fees([]) == []

    def test_callable_references(self):
        service = FeeService()
        students = list(map(Student, ['A', 'B'], [10000, 8000]))
        assert sorted(students, key=service.sort_key)[0].name == 'B'
        assert list(map(service.payable, students)) == [Decimal('9000'), Decimal('7200')]
        dispatch = {'full': service.full_fee, 'create': Student}
        assert dispatch['full'](students[0]) == 10000
        assert dispatch['create']('C', 7000) == Student('C', 7000)

    def test_closure(self):
        wrong, fixed = closure_examples()
        assert [fn(1000) for fn in wrong] == [150, 150, 150]
        assert [fn(1000) for fn in fixed] == [50, 100, 150]


if __name__ == '__main__':
    main()
    print('\nUNIT TESTS', flush=True)
    unittest.main(argv=['fee_discount_engine'], verbosity=2)
