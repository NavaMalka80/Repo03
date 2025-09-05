# logic.py
import math

class CalculatorLogic:
    def __init__(self):
        self.current_expression = ""

    def add_to_expression(self, value: str):
        self.current_expression += str(value)
        return self.current_expression

    def clear(self):
        self.current_expression = ""
        return self.current_expression

    def calculate(self):
        try:
            # החלפת סמלים מיוחדים לפייתון
            expression = self.current_expression.replace("^", "**")
            expression = expression.replace("√", "math.sqrt")
            expression = expression.replace("π", "math.pi")

            # הערכת הביטוי
            result = str(eval(expression, {"math": math, "__builtins__": {}}))
            self.current_expression = result
            return result
        except Exception:
            self.current_expression = ""
            return "Error"
