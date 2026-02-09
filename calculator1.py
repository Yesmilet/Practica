import flet as ft
from dataclasses import field

def main(page: ft.Page):
    page.title = "Calc App"
    page.bgcolor = ft.Colors.BLACK
    
    Area de texto donde se ven los números
    result = ft.Text(value="0", color=ft.Colors.WHITE, size=40)

    Función que se activa al picar un botón
    def button_clicked(e):
        data = e.control.content
        
        if result.value == "0":
            result.value = data
        else:
            result.value += data
        
        page.update()

    @ft.control
    class CalcButton(ft.ElevatedButton):
        def __init__(self, content, bgcolor, color, expand=1):
            super().__init__()
            self.content = ft.Text(content, size=20)
            self.bgcolor = bgcolor
            self.color = color
            self.expand = expand
            self.on_click = button_clicked 

    class DigitButton(CalcButton):
        def __init__(self, content, expand=1):
            super().__init__(content, ft.Colors.WHITE_24, ft.Colors.WHITE, expand)

    class ActionButton(CalcButton):
        def __init__(self, content):
            super().__init__(content, ft.Colors.ORANGE, ft.Colors.WHITE)

    class ExtraActionButton(CalcButton):
        def __init__(self, content):
            super().__init__(content, ft.Colors.BLUE_GREY_100, ft.Colors.BLACK)

    # Diseño de la UI 
    page.add(
        ft.Container(
            width=350,
            padding=20,
            content=ft.Column(
                controls=[
                    # Fila del resultado
                    ft.Row(controls=[result], alignment=ft.MainAxisAlignment.END),
                    # Filas de botones
                    ft.Row(controls=[
                        ExtraActionButton("AC"), ExtraActionButton("+/-"), 
                        ExtraActionButton("%"), ActionButton("/")
                    ]),
                    ft.Row(controls=[
                        DigitButton("7"), DigitButton("8"), 
                        DigitButton("9"), ActionButton("*")
                    ]),
                    ft.Row(controls=[
                        DigitButton("4"), DigitButton("5"), 
                        DigitButton("6"), ActionButton("-")
                    ]),
                    ft.Row(controls=[
                        DigitButton("1"), DigitButton("2"), 
                        DigitButton("3"), ActionButton("+")
                    ]),
                    ft.Row(controls=[
                        DigitButton("0", expand=2), DigitButton("."), 
                        ActionButton("=")
                    ]),
                ]
            ),
        )
    )

if __name__ == "__main__":
    ft.app(target=main)
