from flask_restful import Resource
from flask import make_response, render_template

class HolaMundo(Resource):
    def get(self):

        return 'Hola esto será la página de inicio'



class PantallaInicio(Resource):
    def get(self):
        contenido = render_template('index.html')

        return make_response(contenido)
