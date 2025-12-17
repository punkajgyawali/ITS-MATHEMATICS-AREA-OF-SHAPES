# ==========================================================
# INTELLIGENT TUTORING SYSTEM WITH OWLREADY2
# SINGLE PYTHON FILE THAT LOADS YOUR shapes.owl
# ==========================================================

import PySimpleGUI as sg
from owlready2 import *
import os

# ==========================================================
# 1. LOAD YOUR OWN OWL FILE
# ==========================================================

owl_file = "areaofshapes.owl"

if not os.path.exists(owl_file):
    raise FileNotFoundError(
        "❌ shapes.owl not found. Place it in the same folder as this script."
    )

onto_path.append(os.getcwd())
onto = get_ontology(owl_file).load()


# ==========================================================
# 2. FUNCTIONS TO RETRIEVE FORMULA TEXT FROM ONTOLOGY
# ==========================================================

def get_formula(shape_name):
    """Retrieve formulaText property for a shape class."""
    cls = onto.search_one(iri=f"*#{shape_name}")
    if cls is None:
        return f"⚠️ '{shape_name}' not found in ontology."

    if hasattr(cls, "formulaText") and cls.formulaText:
        return cls.formulaText[0]

    return f"⚠️ No formulaText found for {shape_name} in ontology."


def explain_triangle():
    return get_formula("Triangle")


def explain_square():
    return get_formula("Square")


def explain_rectangle():
    return get_formula("Rectangle")


# ==========================================================
# 3. AREA CALCULATION FUNCTIONS
# ==========================================================

def area_triangle(b, h):
    return 0.5 * b * h


def area_square(s):
    return s * s


def area_rectangle(l, w):
    return l * w


# ==========================================================
# 4. GUI (PySimpleGUI)
# ==========================================================

sg.theme("LightBlue")

layout = [
    [sg.Text("INTELLIGENT TUTORING SYSTEM - AREA OF SHAPES", font=("Arial", 16))],

    [sg.Text("Choose a shape:")],
    [sg.Combo(["Triangle", "Square", "Rectangle"], key="-SHAPE-", readonly=True)],

    [sg.Text("Enter values below depending on shape:")],
    [sg.Text("Base / Side / Length:"), sg.Input(key="-VAL1-")],
    [sg.Text("Height / Width (if required):"), sg.Input(key="-VAL2-")],

    [sg.Button("Explain Formula"), sg.Button("Calculate"), sg.Button("Clear")],

    [sg.Text("Output:", font=("Arial", 14))],
    [sg.Multiline(key="-OUTPUT-", size=(50, 10), disabled=True)]
]

window = sg.Window("Shape Area Tutor", layout)


# ==========================================================
# 5. EVENT LOOP
# ==========================================================

while True:
    event, values = window.read()

    if event == sg.WIN_CLOSED:
        break

    shape = values["-SHAPE-"]
    val1 = values["-VAL1-"]
    val2 = values["-VAL2-"]

    if event == "Clear":
        window["-OUTPUT-"].update("")
        continue

    if not shape:
        window["-OUTPUT-"].update("⚠️ Please select a shape first.")
        continue

    # ------------ Explain Formula ------------
    if event == "Explain Formula":
        if shape == "Triangle":
            window["-OUTPUT-"].update(explain_triangle())
        elif shape == "Square":
            window["-OUTPUT-"].update(explain_square())
        elif shape == "Rectangle":
            window["-OUTPUT-"].update(explain_rectangle())
        continue

    # ------------ Calculate Area ------------
    if event == "Calculate":
        try:
            val1 = float(val1)

            if shape == "Triangle":
                val2 = float(val2)
                area = area_triangle(val1, val2)

            elif shape == "Square":
                area = area_square(val1)

            elif shape == "Rectangle":
                val2 = float(val2)
                area = area_rectangle(val1, val2)

            window["-OUTPUT-"].update(f"Correct Area = {area}")

        except:
            window["-OUTPUT-"].update("⚠️ Please enter valid numbers.")

window.close()
