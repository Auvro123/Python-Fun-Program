import pyttsx3
import PyPDF2
book = open('oop.pdf', 'rb')
pdf_reader = PyPDF2.PdfReader(book)
pages = len(pdf_reader.pages)
print(f"Total pages: {pages}")
friend = pyttsx3.init()
page = pdf_reader.pages[7]
text = page.extract_text()
friend.say(text)
friend.runAndWait()