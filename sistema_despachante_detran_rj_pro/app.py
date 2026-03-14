
from flask import Flask, render_template, request, jsonify, redirect, url_for, session, send_file
from services.detran_service import consultar_veiculo
from database.db import init_db, salvar_consulta, listar_consultas, validar_usuario
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

app = Flask(__name__)
app.secret_key = "segredo_despachante"

init_db()

@app.route("/", methods=["GET","POST"])
def login():
    if request.method == "POST":
        user = request.form.get("usuario")
        senha = request.form.get("senha")
        if validar_usuario(user, senha):
            session["user"] = user
            return redirect(url_for("dashboard"))
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))
    historico = listar_consultas()
    return render_template("dashboard.html", historico=historico)

@app.route("/consultar", methods=["POST"])
def consultar():
    placa = request.form.get("placa")
    renavam = request.form.get("renavam")
    dados = consultar_veiculo(placa, renavam)
    salvar_consulta(placa, renavam, str(dados))
    return jsonify(dados)

@app.route("/gerar_pdf", methods=["POST"])
def gerar_pdf():
    placa = request.form.get("placa")
    total = request.form.get("total")
    path = "resultado.pdf"
    styles = getSampleStyleSheet()
    story = []
    story.append(Paragraph("Relatorio de Debitos", styles["Title"]))
    story.append(Spacer(1,20))
    story.append(Paragraph(f"Placa: {placa}", styles["Normal"]))
    story.append(Paragraph(f"Total Debitos: {total}", styles["Normal"]))
    doc = SimpleDocTemplate(path)
    doc.build(story)
    return send_file(path, as_attachment=True)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
