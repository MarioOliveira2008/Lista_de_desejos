from flask import Flask, render_template, request, redirect, url_for
from models.desejo import Desejo
from models.database import init_db

app = Flask(__name__)

init_db()

@app.route('/')
def home():
    return render_template('home.html', titulo='Home')

@app.route('/lista_de_desejos', methods=['GET', 'POST'])
def agenda():
    desejo = None
    
    if request.method == 'POST':
        titulo_desejo = request.form['titulo-desejo']
        data_desejo = request.form['data-desejo']
        desejo = Desejo(titulo_desejo, data_desejo)
        desejo.salvar_desejo()

    desejo = Desejo.obter_desejos()
    return render_template('lista.html', titulo='Lista de Desejo', desejo=desejos)

@app.route('/delete/<int:idDesejo>')
def delete(idDesejo):
    desejo = Desejo.id(idDesejo)
    desejo.excluir_desejo()
    return redirect(url_for('lista'))

@app.route('/update/<int:idDesejo>', methods=['GET', 'POST'] )
def update(idDesejo):
    desejo = None
    
    if request.method == 'POST':
        titulo = request.form['titulo-desejo']
        data = request.form['data-desejo']
        desejo = Desejo(titulo, data, idDesejo)
        desejo.atualizar_desejo()
        return redirect(url_for('lista'))

    desejos = Desejo.obter_desejo()
    tarefa_selecionada = Tarefa.id(idTarefa)
    return render_template('agenda.html', titulo=f'Editando a tarefa ID: {idTarefa}', tarefas=tarefas, tarefa_selecionada=tarefa_selecionada)

@app.route('/ola')
def ola_mundo():
    return "Olá, Mundo!"