from flask import Flask, render_template
import random
app = Flask(__name__)

@app.route('/')
def index():
    
    nombre = "Manuel"
    fruta = ["pera", "manzana" , "uva"]
    nota = random.randint(1,5)
    return render_template('index.html', nombre=nombre, fruta = fruta, nota = nota)
    

app.run(debug=True)