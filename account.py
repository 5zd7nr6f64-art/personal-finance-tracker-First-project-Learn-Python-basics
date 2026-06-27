class Account:
    def __init__(self):
        self.transactions = []

    def add_transaction(
            self,#текущий обьект
            transaction#транзакция которую надо сохранить
    ):
        self.transactions.append(#append добавь элемент в конце списка self.transactions
            transaction
        )
    def get_balance(self):#посчитать баланс аккаунта

        balance = 0# начальное значение 0

        for transaction in self.transactions:#возьми каждую транзакцию из списка transactions по очереди / self.transactions - список всех транзакций аккаунта

            if transaction.transaction_type == "Income":#если тип транзакции income / возьми поле transaction_type у текущей транзакции
                balance += transaction.amount #увеличить баланс на значение amount
            elif transaction.transaction_type == "Expense":#если тип транзакции expense

                balance -= transaction.amount #уменьши баланс на значение amount

        return balance#верни рассчитанный баланс
        
    def get_income(self):#посчитай общий доход

        income = 0#создать перепенную income с нач. значением 0
        for transaction in self.transactions:#перебрать все транзакции аккаунат
            if transaction.transaction_type == "Income":

                income += transaction.amount

            return income
        
    def get_expenses(self):
        expenses = 0
        for transaction in self.transactions:
            if transaction.transaction_type == "Expense":
                expenses += transaction.amount
            return expenses
    def get_transactions(self):
        return self.transactions# вернуть список всех transactions