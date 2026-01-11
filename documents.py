class PdfDocument:
    def __init__(self, title, text):
        self.title = title
        self.text = text

    def show(self):
        return "[PDF]\n" + self.title + "\n" + self.text

    def save(self, file):
        with open(file, "w") as f:
            f.write(self.show())


class WordDocument:
    def __init__(self, title, text):
        self.title = title
        self.text = text

    def show(self):
        return "[WORD]\n" + self.title + "\n" + self.text

    def save(self, file):
        with open(file, "w") as f:
            f.write(self.show())


class HtmlDocument:
    def __init__(self, title, text):
        self.title = title
        self.text = text

    def show(self):
        return "<h1>" + self.title + "</h1><p>" + self.text + "</p>"

    def save(self, file):
        with open(file, "w") as f:
            f.write(self.show())