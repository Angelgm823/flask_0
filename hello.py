from flask import Flask, render_template, url_for, request
from markupsafe import escape
from datetime import datetime



app = Flask(__name__)
app.config.from_mapping(
    SECRET_KEY= 'dev'
)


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


from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired,Length


class RegisterForm(FlaskForm):
    nombre = StringField('Nombre de usuario: ', validators=[DataRequired(), Length(min=3, max=25)])
    password = PasswordField('Contraseña: ', validators=[DataRequired(), Length(min=6)])
    submit = SubmitField('Registrar')

# Registro de usuarios
@app.route('/auth/register', methods=['GET', 'POST'])
def register():
    formulario = RegisterForm()

    if formulario.validate_on_submit():
        nombre = formulario.nombre.data
        password = formulario.password.data
        return f'Nombre de usuario: {nombre}, contrasna: {password}'

    #if request.method == 'POST':
    #    nombre = request.form['nombre']
    #    password = request.form['password']
#
    #    if len(nombre) >=3 and len(nombre) <=25 and len(password) >=6 and len(password) <=40:
    #        return f'Nombre de usuario: {nombre}, contrasna: {password}'
    #    else:
    #        error = f'Nombre de usuario debe ser mayor a 3 caracteres  y la contraseña debe tener más de 6 caracteres'
    #        return render_template('auth/register.html', error = error)
    return render_template('auth/register.html', form = formulario)
