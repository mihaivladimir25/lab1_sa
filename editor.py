from documents import PdfDocument, WordDocument, HtmlDocument

class DocumentEditor:
    def create(self, type, title, text):
        if type == "pdf":
            return PdfDocument(title, text)
        if type == "word":
            return WordDocument(title, text)
        if type == "html":
            return HtmlDocument(title, text)
        raise ValueError("Format invalid")