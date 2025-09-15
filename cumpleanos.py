# Variables dinámicas para el mensaje de cumpleaños
nombre = "Freyman Guillermo"
mensaje = "Espero que tengas un día increíble lleno de alegría y risas. 🎉🎂"

# Contenido HTML completo con CSS y JavaScript incrustado
html_content = f"""
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>¡Feliz Cumpleaños, {nombre}!</title>
    <style>
        body {{
            font-family: 'Arial', sans-serif;
            background-color: #fce4ec;
            color: #d81b60;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
            text-align: center;
            overflow: hidden;
            position: relative;
        }}
        .container {{
            background-color: #ffffff;
            padding: 40px;
            border-radius: 15px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
            animation: fadeIn 2s;
            z-index: 10;
            position: relative;
        }}
        h1 {{
            font-size: 3em;
            margin-bottom: 10px;
            color: #ad1457;
        }}
        p {{
            font-size: 1.2em;
        }}
        @keyframes fadeIn {{
            from {{ opacity: 0; }}
            to {{ opacity: 1; }}
        }}
        .confetti {{
            position: absolute;
            width: 10px;
            height: 10px;
            background-color: #f00;
            animation: fall linear forwards;
            pointer-events: none;
            border-radius: 50%;
        }}
        @keyframes fall {{
            to {{
                transform: translateY(100vh) rotateZ(360deg);
                opacity: 0;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>¡Feliz Cumpleaños, {nombre}!</h1>
        <p>{mensaje}</p>
        <p>Con mucho cariño,<br>MG</p>
    </div>
    <script>
        const colors = ['#e60000', '#ff8000', '#ffff00', '#00ff00', '#0000ff', '#4b0082', '#9400d3'];

        function createConfetti() {{
            const confetti = document.createElement('div');
            confetti.classList.add('confetti');
            confetti.style.left = Math.random() * 100 + 'vw';
            confetti.style.animationDuration = Math.random() * 3 + 2 + 's';
            confetti.style.backgroundColor = colors[Math.floor(Math.random() * colors.length)];
            confetti.style.opacity = Math.random() * 0.8 + 0.2;
            confetti.style.width = Math.random() * 8 + 5 + 'px';
            confetti.style.height = confetti.style.width;
            document.body.appendChild(confetti);

            confetti.addEventListener('animationend', () => {{
                confetti.remove();
            }});
        }}
        let confettiInterval = setInterval(createConfetti, 100);
        setTimeout(() => {{
            clearInterval(confettiInterval);
        }}, 5000);
    </script>
</body>
</html>
"""

# Guardar el archivo HTML final listo para subir a GitHub
with open("pagina_final.html", "w", encoding="utf-8") as file:
    file.write(html_content)

print("¡pagina_final.html se ha generado con éxito!")