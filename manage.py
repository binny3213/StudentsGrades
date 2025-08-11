# wsgi.py
import unittest
from app.main import create_app
from app import blueprint

app = create_app()
app.register_blueprint(blueprint)

@app.cli.command("test")
def run_tests():
    """Runs the unit tests."""
    tests = unittest.TestLoader().discover('app/test', pattern='test*.py')
    result = unittest.TextTestRunner(verbosity=2).run(tests)
    raise SystemExit(0 if result.wasSuccessful() else 1)

if __name__ == "__main__":
    app.run(debug=True)
