from datetime import datetime, date, timedelta
from zoneinfo import ZoneInfo
from dataclasses import dataclass
from typing import Optional


@dataclass
class Invoice:
    invoice_id: str
    invoice_date: date
    amount: float


# Task 1
def due_date(invoice):
    return invoice.invoice_date + timedelta(days=30)


def overdue_days(invoice, today):
    return max(0, (today - due_date(invoice)).days)


# Task 2
def convert_timestamp(timestamp, target_zone):
    if timestamp.tzinfo is None or timestamp.utcoffset() is None:
        raise ValueError('Timestamp must include a time zone')
    return timestamp.astimezone(ZoneInfo(target_zone))


# Task 3
def next_working_day(day, holidays):
    day += timedelta(days=1)
    while day.weekday() >= 5 or day in holidays:
        day += timedelta(days=1)
    return day


# Task 4
def find_invoice(invoices, invoice_id) -> Optional[Invoice]:
    return next((i for i in invoices if i.invoice_id == invoice_id), None)


def show_invoice(invoices, invoice_id):
    invoice = find_invoice(invoices, invoice_id)
    if invoice is None:
        print(f'{invoice_id}: Invoice not found')
        return
    print(f'{invoice_id}: Amount = {invoice.amount:.2f}')


# Task 5
def sorted_overdue(invoices, today):
    overdue = [i for i in invoices if overdue_days(i, today) > 0]
    return sorted(overdue, key=lambda i: (-overdue_days(i, today), -i.amount))


def main():
    today = date(2026, 12, 10)
    invoices = [Invoice('I101', date(2026, 10, 1), 5000),
                Invoice('I102', date(2026, 10, 1), 8000),
                Invoice('I103', date(2026, 11, 1), 3000),
                Invoice('I104', date(2026, 11, 10), 2000),
                Invoice('I105', date(2026, 12, 1), 4000)]
    print('TASK 1 - Due dates and overdue days')
    print('Reference date:', today)
    for i in invoices:
        print(i.invoice_id, 'Due:', due_date(i), 'Overdue:', overdue_days(i, today))
    print('\nTASK 2 - Time-zone conversion')
    for stamp in [datetime(2026, 1, 15, 2, tzinfo=ZoneInfo('UTC')),
                  datetime(2026, 7, 15, 20, tzinfo=ZoneInfo('UTC'))]:
        for zone in ['UTC', 'Asia/Kolkata', 'America/New_York']:
            print(zone, convert_timestamp(stamp, zone).isoformat())
    print('Naive datetime:', datetime(2026, 1, 15, 2))
    print('Aware datetime:', datetime(2026, 1, 15, 2, tzinfo=ZoneInfo('UTC')))
    print('\nTASK 3 - Next working day')
    holidays = {date(2026, 12, 7)}
    print('After Friday 2026-12-04:', next_working_day(date(2026, 12, 4), holidays))
    print('\nTASK 4 - Invoice lookup')
    show_invoice(invoices, 'I101')
    show_invoice(invoices, 'I999')
    print('\nTASK 5 - Sorted overdue invoices')
    for i in sorted_overdue(invoices, today):
        print(i.invoice_id, overdue_days(i, today), 'days', f'Amount: {i.amount:.2f}')
    print('\nTIME-ZONE AND BOUNDARY TESTS')
    winter = datetime(2026, 1, 15, 2, tzinfo=ZoneInfo('UTC'))
    summer = datetime(2026, 7, 15, 20, tzinfo=ZoneInfo('UTC'))
    ny = convert_timestamp(winter, 'America/New_York')
    kolkata = convert_timestamp(summer, 'Asia/Kolkata')
    cases = [
        ('New York previous-day rollover', ny.date() == date(2026, 1, 14)),
        ('Kolkata next-day rollover', kolkata.date() == date(2026, 7, 16)),
        ('New York winter offset', ny.utcoffset() == timedelta(hours=-5)),
        ('New York summer DST offset', convert_timestamp(summer, 'America/New_York').utcoffset() == timedelta(hours=-4)),
        ('Time-zone round trip', convert_timestamp(kolkata, 'UTC') == summer),
        ('Leap-year due date', due_date(Invoice('L', date(2024, 1, 30), 100)) == date(2024, 2, 29)),
        ('Exactly due today', overdue_days(invoices[3], today) == 0),
        ('Future due date', overdue_days(invoices[4], today) == 0),
        ('One day overdue', overdue_days(invoices[3], today + timedelta(days=1)) == 1),
        ('Weekend and holiday skipped', next_working_day(date(2026, 12, 4), holidays) == date(2026, 12, 8)),
        ('Missing invoice', find_invoice(invoices, 'I999') is None),
        ('Sorting and amount tie-break', [i.invoice_id for i in sorted_overdue(invoices, today)] == ['I102', 'I101', 'I103']),
    ]
    try:
        convert_timestamp(datetime(2026, 1, 1), 'UTC')
    except ValueError:
        cases.append(('Naive timestamp rejected', True))
    else:
        cases.append(('Naive timestamp rejected', False))
    for name, passed in cases:
        assert passed, name
        print('PASS:', name)
    print(f'{len(cases)}/{len(cases)} tests passed')


if __name__ == '__main__':
    main()
