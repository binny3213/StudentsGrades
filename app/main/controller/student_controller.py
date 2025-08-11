from flask_restx import Namespace, Resource, fields  # במקום flask_restplus

api = Namespace("students", description="Students endpoints")

@api.route("/")
class StudentController(Resource):
    @api.doc("hello_world")
    def get(self):
        return {"message": "Hello world"}, 200