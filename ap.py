from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "clave_secreta_demo"

# Página principal
@app.route("/")
def home():
    return render_template("base.html")

# Página de login
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        usuario = request.form["username"]
        contraseña = request.form["password"]

        # 🔐 Validación simulada
        if usuario == "admin" and contraseña == "1234":
            session["user"] = usuario
            return redirect(url_for("home"))
        else:
            return render_template("login.html", error="Usuario o contraseña incorrectos")

    return render_template("login.html")

@app.route("/registro", methods=["GET", "POST"])
def registro():
    if request.method == "POST":
        usuario = request.form["username"]
        correo = request.form["email"]
        telefono = request.form["phone"]
        edad = request.form["age"]
        contraseña = request.form["password"]
        confirm = request.form["confirm"]

        # 🔍 Validación simulada con condiciones
        if not usuario or not correo or not telefono or not edad or not contraseña or not confirm:
            return render_template("registro.html", error="Por favor, completa todos los campos.")

        # Validar edad
        try:
            edad = int(edad)
            if edad < 18:
                return render_template("registro.html", error="Debes ser mayor de edad para registrarte.")
        except ValueError:
            return render_template("registro.html", error="La edad debe ser un número válido.")

        # Validar teléfono
        if not telefono.isdigit() or len(telefono) < 10:
            return render_template("registro.html", error="El número de teléfono debe tener al menos 10 dígitos numéricos.")

        # Validar contraseña
        if len(contraseña) < 8:
            return render_template("registro.html", error="La contraseña debe tener al menos 8 caracteres.")
        if contraseña != confirm:
            return render_template("registro.html", error="Las contraseñas no coinciden.")

        # Si todo es válido, simular éxito
        session["user"] = usuario
        return render_template("registro_exitoso.html", user=usuario)

    return render_template("registro.html")

# Cerrar sesión
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))



if __name__ == "__main__":
    app.run(debug=True)
