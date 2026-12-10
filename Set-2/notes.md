# Set 2 – Fee and Discount Engine

## Task 1 – Callable class
`DiscountRule.__call__` allows an instance to be invoked like a function. The three configured rules are early-bird (10%), sibling (5%) and scholarship (fixed 1000).

## Task 2 – Discount chaining
`reduce` passes the remaining fee to each rule in order. For 10000, the sequence is 10000 → 9000 → 8550 → 7550. Reversing the rules gives 7695, showing that order matters.

## Task 3 – Original and refactored functions
The question refers to a supplied procedural function, but none is visible in the image. The following sample is used instead.

### Original
```python
def original_fees(records):
    result = []
    for name, fee, active, eligible in records:
        if active:
            if eligible:
                fee = fee * 90 // 100
            result.append((name, fee))
    return result
```

### Refactored
```python
def refactored_fees(records):
    calculate = lambda fee, eligible: fee * 90 // 100 if eligible else fee
    return [(name, calculate(fee, eligible))
            for name, fee, active, eligible in records if active]
```

Both exclude inactive students, apply a 10% discount to eligible students (rounded down to integer fee units), preserve input order and return an empty list for empty input. The comprehension replaces the loop and the lambda replaces the discount conditional. Sample result: `[('Asha', 9000), ('Ravi', 8000)]`.

## Task 4 – Callable references
`sorted(students, key=service.sort_key)` uses a bound method. `map(Student, names, fees)` uses the constructor reference, and `map(service.payable, students)` uses a bound method. The dispatch dictionary stores bound methods and a constructor for selection by key.

## Task 5 – Closure late binding
```python
wrong = [lambda fee: fee * rate / 100 for rate in (5, 10, 15)]
fixed = [lambda fee, rate=rate: fee * rate / 100 for rate in (5, 10, 15)]
```
The first version reads the shared loop variable when called, so all three use the final rate (15). The second captures each rate as a default argument at creation. For a fee of 1000, results are `[150.0, 150.0, 150.0]` and `[50.0, 100.0, 150.0]` respectively.

## Unit-test-style assertions
Five unittest methods are included in the same source file, covering callable rules, discount order, refactoring equivalence, callable references and closures. Run normally (without Python's `-O` option) to execute assertions.

## Assumptions and execution
Discount rates are illustrative. All three discounts apply to the demonstration student, sequentially, with a zero minimum fee. The callable rules round to two decimal places. Run `python fee_discount_engine.py` to execute all tasks and tests. No external packages are needed.
