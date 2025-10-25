import unittest
from selenium.webdriver.common.by import By
from base_test import BaseTest
from data import BudgetData, TransactionData
import time


class AndroidBudget(BaseTest):

    # ---------- Funções auxiliares ----------

    def skip_intro(self):
        """Pula a tela de introdução"""
        try:
            skip = self.driver.find_element(By.ID, "protect.budgetwatch:id/skip")
            skip.click()
        except:
            pass

    def go_to_main_menu(self):
        """Retorna ao menu principal"""
        try:
            back_button = self.driver.find_element(
                By.XPATH, "//android.widget.ImageButton[@content-desc='Navigate up']"
            )
            back_button.click()
        except:
            pass

    def go_to_budget(self):
        """Acessa o menu Budgets"""
        budget = self.driver.find_element(
            By.XPATH, "//android.widget.TextView[contains(@text, 'Budgets')]"
        )
        budget.click()

    def go_to_transictions(self):
        """Acessa o menu Transactions"""
        trans = self.driver.find_element(
            By.XPATH, "//android.widget.TextView[contains(@text, 'Transactions')]"
        )
        trans.click()

    def add_budget(self, name, value):
        """Preenche e salva uma novo"""
        self.go_to_budget()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_add").click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/budgetNameEdit").send_keys(name)
        self.driver.find_element(By.ID, "protect.budgetwatch:id/valueEdit").send_keys(value)
        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_save").click()

    def add_transactions(self):
        """Preenche e salva uma nova transação"""
        self.go_to_transictions()

        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_add").click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/nameEdit").send_keys(
            TransactionData.valid_transaction["name"])

        self.driver.find_element(By.ID, "protect.budgetwatch:id/budgetSpinner").click()
        self.driver.find_element(
            By.XPATH,
            f"//android.widget.TextView[@resource-id='protect.budgetwatch:id/text' and @text='{TransactionData.budget_name}']"
        ).click()

        self.driver.find_element(By.ID, "protect.budgetwatch:id/accountEdit").send_keys(
            TransactionData.valid_transaction["account"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/valueEdit").send_keys(
            TransactionData.valid_transaction["value"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/noteEdit").send_keys(
            TransactionData.valid_transaction["note"])

        self.driver.find_element(By.ID, "protect.budgetwatch:id/dateEdit").click()
        self.driver.find_element(By.ID, "android:id/button1").click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_save").click()

    def get_error_message(self):
        """Retorna a mensagem de erro exibida"""
        return self.driver.find_element(
            By.ID, "protect.budgetwatch:id/snackbar_text"
        ).get_attribute("text")

    def get_budget_name(self, name):
        """Verifica se o nome do Budget aparece na lista"""
        return self.driver.find_element(
            By.XPATH, f"//android.widget.TextView[contains(@text, '{name}')]"
        ).get_attribute("text")

    def delete_transaction(self, name):
        """Exclui uma transação existente"""

        self.driver.find_element(By.XPATH, f"//android.widget.TextView[@text='{name}']").click()

        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_edit").click()

        self.driver.find_element(By.XPATH, "//android.widget.ImageView[@content-desc='More options']").click()

        self.driver.find_element(By.XPATH, "//android.widget.TextView[@text='Delete']").click()

        self.driver.find_element(By.ID, "android:id/button1").click()

    # ---------- Casos de Teste ----------

    def test_tc1_create_budget_success(self):
        """R-Budget-01-TC01 - Cadastrar um budget com sucesso"""
        self.skip_intro()
        self.add_budget(BudgetData.valid_budget["name"], BudgetData.valid_budget["value"])
        result = self.get_budget_name(BudgetData.valid_budget["name"])
        self.assertEqual(BudgetData.valid_budget["name"], result)

    def test_tc2_without_name(self):
        """R-Budget-02-TC02 - Cadastrar um budget sem nome"""
        self.skip_intro()
        self.add_budget(BudgetData.without_name["name"], BudgetData.without_name["value"])
        msg = self.get_error_message()
        self.assertEqual(BudgetData.msg_type_empty, msg)

    def test_tc3_without_value(self):
        """R-Budget-02-TC03 - Cadastrar um budget sem valor"""
        self.skip_intro()
        self.add_budget(BudgetData.without_value["name"], BudgetData.without_value["value"])
        msg = self.get_error_message()
        self.assertEqual(BudgetData.msg_value_empty, msg)

    def test_tc4_empty_fields(self):
        """R-Budget-02-TC04 - Cadastrar um budget sem preencher os campos"""
        self.skip_intro()
        self.add_budget(BudgetData.empty_fields["name"], BudgetData.empty_fields["value"])
        msg = self.get_error_message()
        self.assertEqual(BudgetData.msg_value_empty, msg)

    def test_tc5_letters_in_value(self):
        """R-Budget-03-TC05 - Cadastrar um budget com letras no campo valor"""
        self.skip_intro()
        self.add_budget(BudgetData.letters_value["name"], BudgetData.letters_value["value"])
        msg = self.get_error_message()
        self.assertEqual(BudgetData.msg_value_empty, msg)

    def test_tc6_decimal_value(self):
        """R-Budget-03-TC06 - Cadastrar um budget com valor decimal (duas casas)"""
        self.skip_intro()
        self.add_budget(BudgetData.decimal_value["name"], BudgetData.decimal_value["value"])
        msg = self.get_error_message()
        self.assertEqual(BudgetData.msg_value_empty, msg)

    def test_tc7_create_transaction_success(self):
        """R-Trans-01-TC07 - Cadastrar uma transação (Expense) com sucesso"""

        self.skip_intro()
        self.add_budget(BudgetData.valid_budget["name"], BudgetData.valid_budget["value"])

        self.driver.back()

        time.sleep(1)

        self.go_to_transictions()

        data = TransactionData.valid_transaction
        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_add").click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/nameEdit").send_keys(data["name"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/budgetSpinner").click()
        self.driver.find_element(
            By.XPATH,
            f"//android.widget.TextView[@resource-id='protect.budgetwatch:id/text' and @text='{TransactionData.budget_name}']"
        ).click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/accountEdit").send_keys(data["account"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/valueEdit").send_keys(data["value"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/noteEdit").send_keys(data["note"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/dateEdit").click()
        self.driver.find_element(By.ID, "android:id/button1").click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_save").click()

    def test_tc8_transaction_without_value(self):
        """R-Trans-02-TC08 - Cadastrar uma Transaction (Expense) sem preencher o campo Value"""

        self.skip_intro()
        self.add_budget(BudgetData.valid_budget["name"], BudgetData.valid_budget["value"])
        self.driver.back()
        self.go_to_transictions()

        data = TransactionData.without_value
        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_add").click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/nameEdit").send_keys(data["name"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/budgetSpinner").click()
        self.driver.find_element(
            By.XPATH,
            f"//android.widget.TextView[@resource-id='protect.budgetwatch:id/text' and @text='{TransactionData.budget_name}']"
        ).click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/accountEdit").send_keys(data["account"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/valueEdit").send_keys(data["value"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/noteEdit").send_keys(data["note"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/dateEdit").click()
        self.driver.find_element(By.ID, "android:id/button1").click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_save").click()

        error_message = self.get_error_message()
        self.assertEqual(error_message, TransactionData.msg_value_required)

    def test_tc9_letters_field_value(self):
        """R-Trans-03-TC09 - Cadastrar uma Transaction (Expense) com letras no campo Value"""

        self.skip_intro()
        self.add_budget(BudgetData.valid_budget["name"], BudgetData.valid_budget["value"])

        self.driver.back()

        time.sleep(1)

        self.go_to_transictions()

        data = TransactionData.letters_value
        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_add").click()

        self.driver.find_element(By.ID, "protect.budgetwatch:id/nameEdit").send_keys(data["name"])

        self.driver.find_element(By.ID, "protect.budgetwatch:id/budgetSpinner").click()
        self.driver.find_element(
            By.XPATH,
            f"//android.widget.TextView[@resource-id='protect.budgetwatch:id/text' and @text='{TransactionData.budget_name}']"
        ).click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/accountEdit").send_keys(data["account"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/valueEdit").send_keys(data["value"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/noteEdit").send_keys(data["note"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/dateEdit").click()
        self.driver.find_element(By.ID, "android:id/button1").click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_save").click()

        error_message = self.get_error_message()
        self.assertEqual(error_message, TransactionData.msg_invalid_value)

    def test_tc10_transaction_with_wrong_decimal_separator(self):
        """R-Trans-03-TC10 - Cadastrar uma Transaction (Expense) com separador decimal inválido"""
        self.skip_intro()
        self.add_budget(BudgetData.valid_budget["name"], BudgetData.valid_budget["value"])

        self.driver.back()
        time.sleep(1)
        self.go_to_transictions()

        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_add").click()

        data = TransactionData.wrong_separator
        self.driver.find_element(By.ID, "protect.budgetwatch:id/nameEdit").send_keys(data["name"])

        self.driver.find_element(By.ID, "protect.budgetwatch:id/budgetSpinner").click()
        self.driver.find_element(
            By.XPATH,
            f"//android.widget.TextView[@resource-id=\'protect.budgetwatch:id/text\' and @text=\'{TransactionData.budget_name}\' ]"
        ).click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/accountEdit").send_keys(data["account"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/valueEdit").send_keys(data["value"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/noteEdit").send_keys(data["note"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/dateEdit").click()
        self.driver.find_element(By.ID, "android:id/button1").click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_save").click()

        error_message = self.get_error_message()
        self.assertEqual(error_message, TransactionData.msg_invalid_value)

    def test_tc11_transaction_without_name(self):
        """R-Trans-02-TC11 - Cadastrar uma Transaction (Expense) sem preencher o campo name"""

        self.skip_intro()
        self.add_budget(BudgetData.valid_budget["name"], BudgetData.valid_budget["value"])
        self.driver.back()
        self.go_to_transictions()

        data = TransactionData.without_name
        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_add").click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/nameEdit").send_keys(data["name"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/budgetSpinner").click()
        self.driver.find_element(
            By.XPATH,
            f"//android.widget.TextView[@resource-id='protect.budgetwatch:id/text' and @text='{TransactionData.budget_name}']"
        ).click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/accountEdit").send_keys(data["account"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/valueEdit").send_keys(data["value"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/noteEdit").send_keys(data["note"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/dateEdit").click()
        self.driver.find_element(By.ID, "android:id/button1").click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_save").click()

        error_message = self.get_error_message()
        self.assertEqual(error_message, TransactionData.msg_invalid_name)

    def test_tc12_field_value_zero(self):
        """R-Trans-05-TC12 - Cadastrar Transaction (Expense) com valor igual a zero"""

        self.skip_intro()
        self.add_budget(BudgetData.valid_budget["name"], BudgetData.valid_budget["value"])
        self.driver.back()
        time.sleep(1)
        self.go_to_transictions()

        data = TransactionData.zero_value
        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_add").click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/nameEdit").send_keys(data["name"])

        self.driver.find_element(By.ID, "protect.budgetwatch:id/budgetSpinner").click()
        self.driver.find_element(
            By.XPATH,
            f"//android.widget.TextView[@resource-id=\'protect.budgetwatch:id/text\' and @text=\'{TransactionData.budget_name}\' ]"
        ).click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/accountEdit").send_keys(data["account"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/valueEdit").send_keys(data["value"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/noteEdit").send_keys(data["note"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/dateEdit").click()
        self.driver.find_element(By.ID, "android:id/button1").click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_save").click()

    def test_tc13_characters_over_30_name(self):
        """R-Trans-06-TC13 - Cadastrar uma Transaction (Expense) com nome longo (mais de 30 caracteres)"""
        self.skip_intro()
        self.add_budget(BudgetData.valid_budget["name"], BudgetData.valid_budget["value"])
        self.driver.back()
        time.sleep(1)
        self.go_to_transictions()

        data = TransactionData.long_name
        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_add").click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/nameEdit").send_keys(data["name"])

        self.driver.find_element(By.ID, "protect.budgetwatch:id/budgetSpinner").click()
        self.driver.find_element(
            By.XPATH,
            f"//android.widget.TextView[@resource-id=\'protect.budgetwatch:id/text\' and @text=\'{TransactionData.budget_name}\' ]"
        ).click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/accountEdit").send_keys(data["account"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/valueEdit").send_keys(data["value"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/noteEdit").send_keys(data["note"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/dateEdit").click()
        self.driver.find_element(By.ID, "android:id/button1").click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_save").click()

        error_message = self.get_error_message()
        self.assertEqual(error_message, TransactionData.msg_invalid_name)

    def test_tc14_characters_over_20(self):
        """R-Trans-07-TC14 - Cadastrar Transaction (Expense) com valor acima de 20 caracteres"""
        self.skip_intro()
        self.add_budget(BudgetData.valid_budget["name"], BudgetData.valid_budget["value"])
        self.driver.back()
        time.sleep(1)
        self.go_to_transictions()

        data = TransactionData.long_value
        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_add").click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/nameEdit").send_keys(data["name"])

        self.driver.find_element(By.ID, "protect.budgetwatch:id/budgetSpinner").click()
        self.driver.find_element(
            By.XPATH,
            f"//android.widget.TextView[@resource-id=\'protect.budgetwatch:id/text\' and @text=\'{TransactionData.budget_name}\' ]"
        ).click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/accountEdit").send_keys(data["account"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/valueEdit").send_keys(data["value"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/noteEdit").send_keys(data["note"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/dateEdit").click()
        self.driver.find_element(By.ID, "android:id/button1").click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_save").click()

        error_message = self.get_error_message()
        self.assertEqual(error_message, TransactionData.msg_invalid_value)

    def test_tc15_transaction_duplicate_record(self):
        """R-Trans-04-TC15 - Tentar cadastrar uma Transaction (Expense) duplicada"""

        self.skip_intro()
        self.add_budget(BudgetData.valid_budget["name"], BudgetData.valid_budget["value"])
        self.driver.back()
        time.sleep(1)
        self.go_to_transictions()

        data = TransactionData.valid_transaction
        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_add").click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/nameEdit").send_keys(data["name"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/budgetSpinner").click()
        self.driver.find_element(
            By.XPATH,
            f"//android.widget.TextView[@resource-id='protect.budgetwatch:id/text' and @text='{TransactionData.budget_name}']"
        ).click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/accountEdit").send_keys(data["account"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/valueEdit").send_keys(data["value"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/noteEdit").send_keys(data["note"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/dateEdit").click()
        self.driver.find_element(By.ID, "android:id/button1").click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_save").click()

        time.sleep(1)

        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_add").click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/nameEdit").send_keys(data["name"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/budgetSpinner").click()
        self.driver.find_element(
            By.XPATH,
            f"//android.widget.TextView[@resource-id='protect.budgetwatch:id/text' and @text='{TransactionData.budget_name}']"
        ).click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/accountEdit").send_keys(data["account"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/valueEdit").send_keys(data["value"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/noteEdit").send_keys(data["note"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/dateEdit").click()
        self.driver.find_element(By.ID, "android:id/button1").click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_save").click()

        time.sleep(1)
        error_message = self.get_error_message()
        self.assertEqual(error_message, TransactionData.msg_invalid_value)

    def test_tc16_edit_transaction(self):
        """R-Trans-08-TC16 - Editar uma Transaction (Expense) alterando valor e nota"""

        self.skip_intro()
        self.add_budget("Mercado", "1000")

        self.driver.back()
        time.sleep(1)

        self.go_to_transictions()

        data = TransactionData.valid_transaction
        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_add").click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/nameEdit").send_keys(data["name"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/budgetSpinner").click()
        self.driver.find_element(
            By.XPATH,
            f"//android.widget.TextView[@resource-id='protect.budgetwatch:id/text' and @text='Mercado']"
        ).click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/accountEdit").send_keys(data["account"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/valueEdit").send_keys(data["value"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/noteEdit").send_keys(data["note"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/dateEdit").click()
        self.driver.find_element(By.ID, "android:id/button1").click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_save").click()

        time.sleep(1)

        self.driver.find_element(By.XPATH, f"//android.widget.TextView[@text='{data['name']}']").click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_edit").click()

        value_field = self.driver.find_element(By.ID, "protect.budgetwatch:id/valueEdit")
        value_field.clear()
        value_field.send_keys("150.00")

        note_field = self.driver.find_element(By.ID, "protect.budgetwatch:id/noteEdit")
        note_field.clear()
        note_field.send_keys("Valor atualizado após reajuste")

        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_save").click()

        updated_value = self.driver.find_element(By.XPATH, "//android.widget.TextView[@text='150.00']").text
        self.assertEqual(updated_value, "150.00", "O valor da transação não foi atualizado corretamente.")

    def test_tc17_delete_transaction(self):
        """R-Trans-09-TC17 - Remover uma Transaction (Expense) com sucesso"""

        self.skip_intro()
        self.add_budget("Mercado", "1000")
        self.driver.back()
        time.sleep(1)
        self.go_to_transictions()

        data = TransactionData.valid_transaction
        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_add").click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/nameEdit").send_keys(data["name"])

        self.driver.find_element(By.ID, "protect.budgetwatch:id/budgetSpinner").click()
        self.driver.find_element(
            By.XPATH,
            f"//android.widget.TextView[@resource-id='protect.budgetwatch:id/text' and @text='Mercado']"
        ).click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/accountEdit").send_keys(data["account"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/valueEdit").send_keys(data["value"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/noteEdit").send_keys(data["note"])
        self.driver.find_element(By.ID, "protect.budgetwatch:id/dateEdit").click()
        self.driver.find_element(By.ID, "android:id/button1").click()
        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_save").click()

        time.sleep(1)

        self.driver.find_element(By.XPATH, f"//android.widget.TextView[@text='{data['name']}']").click()

        self.driver.find_element(By.ID, "protect.budgetwatch:id/action_edit").click()

        self.driver.find_element(By.XPATH, "//android.widget.ImageView[@content-desc='More options']").click()

        self.driver.find_element(By.XPATH, "//android.widget.TextView[@text='Delete']").click()

        self.driver.find_element(By.ID, "android:id/button1").click()

        time.sleep(1)
        elements = self.driver.find_elements(By.XPATH, f"//android.widget.TextView[@text='{data['name']}']")
        self.assertEqual(len(elements), 0, "A transação não foi removida com sucesso.")


if __name__ == '__main__':
    suite = unittest.TestLoader().loadTestsFromTestCase(AndroidBudget)
    unittest.TextTestRunner(verbosity=2).run(suite)
