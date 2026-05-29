from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>HolaFlask</title>

    <style>
        *{
            margin:0;
            padding:0;
            box-sizing:border-box;
            font-family:Arial, Helvetica, sans-serif;
        }

        body{
            background:#0f172a;
            color:white;
        }

        header{
            display:flex;
            justify-content:space-between;
            align-items:center;
            padding:20px 80px;
            background:#111827;
            position:fixed;
            width:100%;
            top:0;
        }

        header h1{
            color:#38bdf8;
        }

        nav a{
            color:white;
            text-decoration:none;
            margin-left:25px;
            transition:0.3s;
        }

        nav a:hover{
            color:#38bdf8;
        }

        .hero{
            height:100vh;
            display:flex;
            justify-content:center;
            align-items:center;
            text-align:center;
            padding:20px;
            background:linear-gradient(to right,#0f172a,#1e293b);
        }

        .hero-content h2{
            font-size:60px;
            margin-bottom:20px;
        }

        .hero-content p{
            font-size:20px;
            color:#cbd5e1;
            margin-bottom:30px;
        }

        .btn{
            padding:15px 35px;
            background:#38bdf8;
            color:white;
            text-decoration:none;
            border-radius:10px;
            font-weight:bold;
            transition:0.3s;
        }

        .btn:hover{
            background:#0ea5e9;
        }

        .services{
            padding:80px;
            background:#111827;
        }

        .services h2{
            text-align:center;
            margin-bottom:50px;
            font-size:40px;
        }

        .cards{
            display:grid;
            grid-template-columns:repeat(auto-fit,minmax(250px,1fr));
            gap:25px;
        }

        .card{
            background:#1e293b;
            padding:30px;
            border-radius:15px;
            transition:0.3s;
        }

        .card:hover{
            transform:translateY(-10px);
        }

        .card h3{
            margin-bottom:15px;
            color:#38bdf8;
        }

        footer{
            text-align:center;
            padding:20px;
            background:#0f172a;
            color:#94a3b8;
        }
    </style>
</head>
<body>

    <header>
        <h1>HolaFlask</h1>

        <nav>
            <a href="#">Inicio</a>
            <a href="#">Servicios</a>
            <a href="#">Contacto</a>
        </nav>
    </header>

    <section class="hero">
        <div class="hero-content">
            <h2>Desarrollo Web Profesional</h2>
            <p>
                Creamos soluciones modernas, rápidas y seguras
                para empresas y proyectos tecnológicos.
            </p>

            <a href="#" class="btn">Comenzar</a>
        </div>
    </section>

    <section class="services">

        <h2>Nuestros Servicios</h2>

        <div class="cards">

            <div class="card">
                <h3>Desarrollo Web</h3>
                <p>
                    Aplicaciones modernas utilizando Python,
                    Flask y tecnologías actuales.
                </p>
            </div>

            <div class="card">
                <h3>Integración Continua</h3>
                <p>
                    Automatización con GitHub Actions,
                    testing y despliegue continuo.
                </p>
            </div>

            <div class="card">
                <h3>Cloud Computing</h3>
                <p>
                    Implementación de sistemas en la nube
                    con alto rendimiento y seguridad.
                </p>
            </div>

        </div>

    </section>

    <footer>
        © 2026 NovaStack - Todos los derechos reservados
    </footer>

</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML)


if __name__ == "__main__":
    app.run(debug=True, port=5000)