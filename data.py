class BudgetData:
    valid_budget = {"name": "Mercado", "value": "1000"}
    without_name = {"name": "", "value": "1000"}
    without_value = {"name": "Teste", "value": ""}
    empty_fields = {"name": "", "value": ""}
    letters_value = {"name": "Mercado", "value": "abcd"}
    decimal_value = {"name": "Curso", "value": "150.50"}
    long_value = {"name": "Curso", "value": "12345678912"}
    valid_budget_trans = "Mercado"
    msg_value_empty = "Budget value is empty"
    msg_type_empty = "Budget type is empty"
    msg_invalid_value = "Budget value is invalid"


class TransactionData:

    budget_name = "Mercado"

    valid_transaction = {
        "name": "Mensalidade Escola",
        "value": "150",
        "account": "Carteira",
        "note": "Pagamento mensal"
    }


    without_value = {
        "name": "Churrasco",
        "value": "",
        "account": "Carteira",
        "note": "Teste valor vazio"
    }

    letters_value = {
        "name": "Padaria",
        "value": "abcd",
        "account": "Carteira",
        "note": "Teste de valor com letras"
    }

    wrong_separator = {
        "name": "Padaria",
        "value": "123,45",
        "account": "Carteira",
        "note": "Teste separador vírgula"
    }

    without_name = {
        "name": "",
        "value": "300",
        "account": "Carteira",
        "note": "Teste nome vazio"
    }

    long_value = {
        "name": "Compra Longa",
        "value": "123456789012345678901",
        "account": "Carteira",
        "note": "Teste valor longo"
    }

    long_name = {
        "name": "Pedro_Henrique_de_Souza_Lima_II",
        "value": "2345",
        "account": "Carteira",
        "note": "Teste nome longo"
    }

    zero_value = {
        "name": "Compra Zero",
        "value": "0",
        "account": "Carteira",
        "note": "Transação sem custo"
    }

    # -------------------- Mensagens esperadas Transaction --------------------

    msg_value_required = "Value is empty"
    msg_invalid_value = "Value invalid"
    msg_invalid_name = "Name Invalid"

