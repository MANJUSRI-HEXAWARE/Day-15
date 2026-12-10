import unittest
from order_validation import *

class TestOrders(unittest.TestCase):
    def setUp(self):
        self.orders = sample_orders()

    def test_rules(self):
        for rule, index in [(valid_amount, 1), (valid_pincode, 2), (available_stock, 3), (valid_coupon, 4), (allowed_payment, 5)]:
            self.assertTrue(rule(self.orders[0]))
            self.assertFalse(rule(self.orders[index]))
        self.assertTrue(valid_coupon(self.orders[7]))

    def test_filter(self):
        self.assertEqual(len(self.orders), 10)
        self.assertEqual([o.order_id for o in filter(validate, self.orders)], [1, 7, 8, 9])
        self.assertEqual(len(list(filter(negate(validate), self.orders))), 6)
        self.assertEqual([o.order_id for o in filter(or_(negate(valid_amount), negate(available_stock)), self.orders)], [2, 4, 10])

    def test_totals(self):
        self.assertEqual(order_totals(list(filter(validate, self.orders))), (4000, 1500))
        self.assertEqual(order_totals([]), (0, 0))

    def test_tax(self):
        self.assertEqual([f(1000) for f in (tamil_nadu_tax, kerala_tax, karnataka_tax)], [50, 80, 100])
        with self.assertRaises(ValueError):
            tamil_nadu_tax(-1)

    def test_lookup(self):
        self.assertEqual(find_order_by_id(self.orders, 7).amount, 1200)
        self.assertIsNone(find_order_by_id(self.orders, 99))
        self.assertEqual(describe_order(self.orders, 99), 'Order 99 not found')
        self.assertEqual(describe_order(self.orders, 7), 'Order 7: amount = 1200')

if __name__ == '__main__':
    unittest.main(verbosity=2)
