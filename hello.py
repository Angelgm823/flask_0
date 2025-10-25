from flask import Flask, render_template, url_for
from markupsafe import escape
from datetime import datetime

app = Flask(__name__)


#filtros personalizados
#@app.add_template_filter
def today(date):
    return date.strftime('%d-%m-%Y')

app.add_template_filter(today, 'today')

# funcion personalizada
def repeat(s,n):
    return s * n

app.add_template_global(repeat,'repeat')

@app.route('/')
def index():
    print(url_for('index'))
    print(url_for('hello', nombre = 'Angel'))
    print(url_for('code', code = 'print("hola")'))
    nombre= 'Angel'
    amigos=[
        'Alexander',
        'Pedro',
        'Juan'
    ]
    date = datetime.now()
    return render_template(
        'index.html', 
        nombre = nombre, 
        amigos = amigos,
        date = date
        )


#valores que puede recibir
#string
#int
#float
#path
#uuid
@app.route('/hello')
@app.route('/hello/nombre')
@app.route('/hello/<nombre>/<int:edad>')
@app.route('/hello/<nombre>/<int:edad>/<email>')
def hello(nombre = None, edad = None, email=None):
    my_Data = {
        'nombre': nombre,
        'edad': edad,
        'email': email
    }
    return render_template('hello.html', data = my_Data)


@app.route('/code/<code>')
def code(code):
    return f'<code> {escape (code)} </code>'