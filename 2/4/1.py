from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QLineEdit, QPushButton
from sympy import Eq, symbols, solve
from chempy import balance_stoichiometry

class EquationSolverApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("شبیه‌ساز معادله و واکنش شیمیایی")
        self.setGeometry(100, 100, 400, 200)

        self.layout = QVBoxLayout()

        self.label = QLabel("یک معادله ریاضی یا واکنش شیمیایی وارد کنید:")
        self.layout.addWidget(self.label)

        self.input_field = QLineEdit()
        self.layout.addWidget(self.input_field)

        self.solve_button = QPushButton("حل / موازنه")
        self.solve_button.clicked.connect(self.process_input)
        self.layout.addWidget(self.solve_button)

        self.result_label = QLabel("")
        self.layout.addWidget(self.result_label)

        self.setLayout(self.layout)

    def process_input(self):
        user_input = self.input_field.text().strip()

        if "=" in user_input and "+" in user_input:  # بررسی واکنش شیمیایی
            try:
                reactants, products = user_input.split("=")
                reactants = set(reactants.strip().split("+"))
                products = set(products.strip().split("+"))

                balanced = balance_stoichiometry(reactants, products)

                result_text = f"واکنش موازنه شده: {dict(balanced[0])} → {dict(balanced[1])}"
            except Exception as e:
                result_text = "واکنش نامعتبر! لطفاً فرمول را بررسی کنید."

        elif "=" in user_input:  # بررسی معادله ریاضی
            try:
                left, right = user_input.split("=")
                x = symbols("x")
                equation = Eq(eval(left, {"x": x}), eval(right, {"x": x}))
                solution = solve(equation, x)

                result_text = f"جواب: x = {solution}"
            except Exception as e:
                result_text = "معادله نامعتبر! لطفاً دوباره وارد کنید."

        else:
            result_text = "ورودی نامعتبر! لطفاً یک معادله یا واکنش شیمیایی بنویسید."

        self.result_label.setText(result_text)

if __name__ == "__main__":
    app = QApplication([])
    window = EquationSolverApp()
    window.show()
    app.exec_()
