def print_report(account):

    print()
    print("=" * 40)
    print("     Personal Finance Report")
    print("=" * 40)

    print(
        f"Total Income:    {account.get_income():.2f} $"
    )
    print(
        f"Total Expense:    {account.get_expense():2f} $"
    )
    print(
        f"Balance:          {account.get_balance():2f} $"
    )

    print("=" * 40)