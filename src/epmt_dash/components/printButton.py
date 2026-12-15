from dash import html


def print_button():
    printButton = html.A(
        ['Print PDF'],
        className="button no-print print",
        style={
            'position': "absolute",
            'top': '-40',
            'right': '0'})
    return printButton
