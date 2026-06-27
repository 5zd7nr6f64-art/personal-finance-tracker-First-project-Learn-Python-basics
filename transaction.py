class Transaction:#создай новый тип данных Transaction

    def __init__(#создай метод _init_(автоматически запускается при создании обьекта self)
            self,#ссылка на текущий обьект
            amount,
            category,
            transaction_type,
            date


    ):
        self.amount = amount#создай внутри обьекта поле amount и запиши туда значение аргумента amount
        self.category = category
        self.transaction_type = transaction_type
        self.date = date