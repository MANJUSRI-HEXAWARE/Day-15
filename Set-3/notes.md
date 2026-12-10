# Invoice Due-Date and Time-Zone Calculator

## Task 1: Due dates
`timedelta(days=30)` adds 30 calendar days to the invoice date. Overdue days are the difference between the reference date and due date, with a minimum of zero.

## Task 2: Time zones
A naive datetime has no usable UTC offset. An aware datetime has time-zone information and a usable offset. `ZoneInfo` and `astimezone()` convert the same instant between UTC, Asia/Kolkata and America/New_York. New York observes daylight saving time; Kolkata does not. The program rejects naive timestamps rather than guessing their source zone.

## Task 3: Working days
Start on the day after the supplied date and skip Saturday, Sunday and all dates in the supplied holiday set. The due date itself remains 30 calendar days after invoice creation.

## Task 4: Optional and guard clauses
`Optional[Invoice]` means an Invoice or None. The lookup explicitly returns None when there is no match. A guard clause handles the missing invoice and exits early, avoiding nested if statements.

## Task 5: Sorting
Filter out invoices that are not overdue. The lambda tuple key uses negative overdue days and negative amount to sort both in descending order.

## Assumptions and execution
The reference date is fixed at 2026-12-10 for reproducible output. Invoice dates and the reference date are customer-local calendar dates. Sample invoices are unpaid and amounts use a common currency. The holiday list is illustrative. Python 3.9+ is required. On Windows, if IANA time-zone data is missing, install it with `python -m pip install tzdata`. Run `python invoice_calculator.py`.

## Boundary cases
The source includes assertions for time-zone date rollovers, winter/summer offsets, round-trip conversion, leap year, due today, future due date, one day overdue, weekends and holidays, missing invoice, sorting and naive timestamp rejection. See output.txt for actual results.
