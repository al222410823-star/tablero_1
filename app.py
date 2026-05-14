from flask import Flask, render_template

app = Flask(__name__)

# Datos
entidades = ["CDMX", "Jalisco", "Puebla", "Monterrey", "Yucatán"]
aprovechamiento = [85, 70, 90, 60, 75]

total = sum(aprovechamiento)
promedio = total / len(aprovechamiento)

@app.route("/")
def inicio():
    return render_template(
        "index.html",
        entidades=entidades,
        aprovechamiento=aprovechamiento,
        total=total,
        promedio=promedio
    )

if __name__ == "__main__":
    app.run(debug=True)