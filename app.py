from car_builder import CarBuilder
from editor import DocumentEditor

builder = CarBuilder()
car = (builder.set_engine("V8")
       .set_transmission("Automatic")
       .add_interior("Leather seats")
       .add_exterior("Black")
       .add_safety("ABS")
       .build())

editor = DocumentEditor()
doc = editor.create("html", "Car Order", car.info())

print(doc.show())
doc.save("order.html")

doc = editor.create("pdf", "Car Order", car.info())
print(doc.show())
doc.save("order.pdf")

doc = editor.create("word", "Car Order", car.info())
print(doc.show())
doc.save("order.word")