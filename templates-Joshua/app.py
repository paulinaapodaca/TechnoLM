#import os
#from flask import Flask, render_template, request
#from supabase import create_client,client
#from dotenv import load_dotenv

# cargar variables de entorno desde el archivo .env
load_dotenv()

app = Flask(__name__)

#r Recuperación de credenciales del entorno
url: str = os.getenv("SUPABASE_URL")
key: str = os.getenv("SUPABASE_KEY")

# Inicialización de credenciales de supabase
supabase: Client = create_client(url, key)

# @app.route(´/´, methods[´GET´])
def inicio():
  # 1. Renderiza la página principal con el formulario
  return render_template('index.html')

@app. route('/guardar', methods=['POST'])
def guardar()
  try:
    #1. Obtencion de datos del formulario HTML
    nombre_completo = request.get('nombre_completo')
    correo_electronico = request.form.get('correo_electronico')
    
