from kivy.app import App
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.utils import get_color_from_hex
import ast
import math
import operator

KV = r"""
BoxLayout:
    orientation: "vertical"
    padding: "12dp"
    spacing: "8dp"
    canvas.before:
        Color:
            rgba: .055, .075, .11, 1
        Rectangle:
            pos: self.pos
            size: self.size

    TextInput:
        id: display
        text: "0"
        readonly: True
        halign: "right"
        valign: "middle"
        font_size: "34sp"
        size_hint_y: .22
        background_normal: ""
        background_active: ""
        background_color: .12, .17, .24, 1
        foreground_color: 1, 1, 1, 1
        cursor_color: 1, 1, 1, 1
        padding: "14dp", "14dp"

    GridLayout:
        cols: 4
        spacing: "7dp"
        size_hint_y: .78
        row_default_height: "64dp"
        row_force_default: True

        Button:
            text: "C"
            on_release: app.clear()
            background_normal: ""
            background_color: .78, .22, .25, 1
            font_size: "23sp"
        Button:
            text: "⌫"
            on_release: app.backspace()
            background_normal: ""
            background_color: .22, .30, .40, 1
            font_size: "23sp"
        Button:
            text: "√"
            on_release: app.square_root()
            background_normal: ""
            background_color: .22, .30, .40, 1
            font_size: "23sp"
        Button:
            text: "÷"
            on_release: app.add("/")
            background_normal: ""
            background_color: .16, .43, .66, 1
            font_size: "23sp"

        Button:
            text: "7"
            on_release: app.add("7")
            background_normal: ""
            background_color: .16, .21, .29, 1
            font_size: "23sp"
        Button:
            text: "8"
            on_release: app.add("8")
            background_normal: ""
            background_color: .16, .21, .29, 1
            font_size: "23sp"
        Button:
            text: "9"
            on_release: app.add("9")
            background_normal: ""
            background_color: .16, .21, .29, 1
            font_size: "23sp"
        Button:
            text: "×"
            on_release: app.add("*")
            background_normal: ""
            background_color: .16, .43, .66, 1
            font_size: "23sp"

        Button:
            text: "4"
            on_release: app.add("4")
            background_normal: ""
            background_color: .16, .21, .29, 1
            font_size: "23sp"
        Button:
            text: "5"
            on_release: app.add("5")
            background_normal: ""
            background_color: .16, .21, .29, 1
            font_size: "23sp"
        Button:
            text: "6"
            on_release: app.add("6")
            background_normal: ""
            background_color: .16, .21, .29, 1
            font_size: "23sp"
        Button:
            text: "−"
            on_release: app.add("-")
            background_normal: ""
            background_color: .16, .43, .66, 1
            font_size: "23sp"

        Button:
            text: "1"
            on_release: app.add("1")
            background_normal: ""
            background_color: .16, .21, .29, 1
            font_size: "23sp"
        Button:
            text: "2"
            on_release: app.add("2")
            background_normal: ""
            background_color: .16, .21, .29, 1
            font_size: "23sp"
        Button:
            text: "3"
            on_release: app.add("3")
            background_normal: ""
            background_color: .16, .21, .29, 1
            font_size: "23sp"
        Button:
            text: "+"
            on_release: app.add("+")
            background_normal: ""
            background_color: .16, .43, .66, 1
            font_size: "23sp"

        Button:
            text: "%"
            on_release: app.add("%")
            background_normal: ""
            background_color: .22, .30, .40, 1
            font_size: "23sp"
        Button:
            text: "0"
            on_release: app.add("0")
            background_normal: ""
            background_color: .16, .21, .29, 1
            font_size: "23sp"
        Button:
            text: "."
            on_release: app.add(".")
            background_normal: ""
            background_color: .16, .21, .29, 1
            font_size: "23sp"
        Button:
            text: "="
            on_release: app.calculate()
            background_normal: ""
            background_color: .12, .62, .43, 1
            font_size: "23sp"
"""

_ALLOWED_BIN = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}
_ALLOWED_UNARY = {ast.UAdd: operator.pos, ast.USub: operator.neg}

def safe_eval(expression):
    tree = ast.parse(expression, mode="eval")

    def visit(node):
        if isinstance(node, ast.Expression):
            return visit(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_BIN:
            return _ALLOWED_BIN[type(node.op)](visit(node.left), visit(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED_UNARY:
            return _ALLOWED_UNARY[type(node.op)](visit(node.operand))
        raise ValueError("عبارت نامعتبر است")

    return visit(tree)

class CalculatorApp(App):
    expression = ""

    def build(self):
        self.title = "ماشین حساب"
        Window.clearcolor = get_color_from_hex("#0E131C")
        return Builder.load_string(KV)

    def update(self):
        self.root.ids.display.text = self.expression or "0"

    def add(self, value):
        if self.root.ids.display.text == "Error":
            self.expression = ""
        self.expression += value
        self.update()

    def clear(self):
        self.expression = ""
        self.update()

    def backspace(self):
        self.expression = self.expression[:-1]
        self.update()

    def square_root(self):
        try:
            if not self.expression:
                return
            value = safe_eval(self.expression.replace("%", "/100"))
            if value < 0:
                raise ValueError()
            self.expression = self.format_number(math.sqrt(value))
            self.update()
        except Exception:
            self.expression = ""
            self.root.ids.display.text = "Error"

    @staticmethod
    def format_number(value):
        if isinstance(value, float) and value.is_integer():
            return str(int(value))
        return str(value)

    def calculate(self):
        try:
            expr = self.expression
            if not expr:
                return
            # A trailing percentage means divide the preceding value by 100.
            if expr.endswith("%"):
                expr = expr[:-1] + "/100"
            else:
                expr = expr.replace("%", "/100")
            result = safe_eval(expr)
            self.expression = self.format_number(result)
            self.update()
        except Exception:
            self.expression = ""
            self.root.ids.display.text = "Error"

if __name__ == "__main__":
    CalculatorApp().run()
