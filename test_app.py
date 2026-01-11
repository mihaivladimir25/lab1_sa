from car_builder import CarBuilder
from editor import DocumentEditor

def test_car_creation():
    car = CarBuilder().set_engine("V6").set_transmission("Manual").build()
    assert car.engine == "V6"

def test_document_creation():
    editor = DocumentEditor()
    doc = editor.create("pdf", "Test", "Hello")
    assert "Test" in doc.show()