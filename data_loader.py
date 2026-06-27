import json
from transaction import Transaction

def load_transactions():

    with open(
        "transactions.json",
        "r"#режим чтения файла
    ) as file:
        data = json.load(file)#Прочитай JSON файл и загрузи его в объекты Python.
    transactions = []#создай новый список транзакций 
    for item in data:#перебрать каждый словарь из json файла
        transaction = Transaction(
            item["amount"],#возьми значение по ключу amount
            item["category"],
            item["transaction_type"],
            item["date"]
        )
        transactions.append(
            transaction#добавь обьект Transaction в список
        )
    return transactions

def save_transactions(transactions):

    data = []
    for transaction in transactions:

        data.append(
            {#создать словарь
                "amount": transaction.amount,
                "category": transaction.category,
                "transaction_type": transaction.transaction_type,
                "date": transaction.date
            }
        )
        with open(
            "transactions.json",
            "w"#режим записи
        ) as file:
            
            json.dump(#сохранять данные в json файл
                data,
                file,
                indent=4#отступ в 4 пробела
            )

