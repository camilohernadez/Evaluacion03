from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def inicio():
    return render_template("index.html")

@app.route('/ejercicio1', methods=['GET','POST'])
def ejercicio1():
    if request.method == 'POST':
        Nota1= float(request.form ['Nota1'])
        Nota2 = float(request.form['Nota2'])
        Nota3 = float(request.form['Nota3'])
        asistencia = int(request.form['Asistencia'])
        promedio = (Nota1+Nota2+Nota3)/3
        return render_template('ejercicio1.html', prom= promedio, Asis= asistencia)
    return render_template('ejercicio1.html')

@app.route('/ejercicio2', methods=['GET','POST'])
def ejericio2():
    if request.method == 'POST':
        Nombre1 = (request.form['Nombre1'])
        Nombre2 = (request.form['Nombre2'])
        Nombre3 = (request.form['Nombre3'])
        len1 = len(Nombre1)
        len2 = len(Nombre2)
        len3 = len(Nombre3)
        if len1 >= len2 and len1 >= len3:
            nombre_largo = Nombre1
            cantidad = len1
        elif len2 >= len1 and len2 >= len3:
            nombre_largo = Nombre2
            cantidad = len2
        else:
            nombre_largo = Nombre3
            cantidad = len3
        return render_template('ejercicio2.html',nombre=nombre_largo,caracteres=cantidad)
    return render_template('ejercicio2.html')

if __name__ == '__main__':
    app.run(debug=True)