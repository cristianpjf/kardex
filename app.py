from flask import Flask, render_template, request, redirect, url_for ,flash

import sqlite3

app = Flask(__name__)
app.secret_key = 'Unaclavesercreta'

def init_database():
    conn = sqlite3.connect('kardex.db')
    conn.execute('''
        create table if not exists personas(
            id integer primary key,
            nombre text not null,
            telefono text not null,
            fecha_nac date not null
        )
    ''')
    conn.commit()
    conn.close()

init_database()

@app.route('/')
def index():
    conn = sqlite3.connect('kardex.db')
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()
    cursor.execute('SELECT * FROM personas')
    personas = cursor.fetchall()
    return render_template('index.html',personas=personas)

@app.route('/create')
def create():
    return render_template('create.html')

@app.route('/save',methods=['POST'])
def save():
    nombre = request.form['nombre']
    telefono = request.form['telefono']
    fecha_nac = request.form['fecha_nac']

    conn = sqlite3.connect('kardex.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO personas (nombre, telefono, fecha_nac) VALUES (?,?,?)',
                   (nombre, telefono, fecha_nac))
    conn.commit()
    return redirect(url_for('index'))

@app.route("/persona/editar/<int:id>", methods=['GET','POST'])
def editar_persona(id):
    conn = sqlite3.connect('kardex.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    persona = conn.execute("SELECT * FROM personas WHERE id = ?",(id,)).fetchone()
    if request.method == 'POST':
        nombre = request.form['nombre']
        telefono = request.form['telefono']
        fecha_nac = request.form['fecha_nac']
        conn.execute("UPDATE personas SET nombre = ?, telefono = ?, fecha_nac = ? WHERE id = ?",
                     (nombre,telefono,fecha_nac,id))
        conn.commit()
        conn.close()
        flash('persona actualizado','success')
        return redirect(url_for('index'))
        
    return render_template('edit.html',persona=persona)

@app.route("/persona/eliminar/<int:id>")
def eliminar_persona(id):
    conn = sqlite3.connect('kardex.db')
    cursor = conn.cursor()
    conn.execute("DELETE FROM personas WHERE id = ?",(id,))
    conn.commit()
    conn.close()
    flash('persona eliminado', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
    #para cambiar en puerto app.run(debug=True, port:5001)