from langchain_community.document_loaders import PyPDFLoader
from typing import List
from langchain_core.documents import Document

def load_pdf(pdf_path: str) -> List[Document]:

    try:
        loader = PyPDFLoader(pdf_path)
        pages = loader.load()
        print(f"Successfully loaded the file with {len(pages)} pages in the pdf.")
        return pages
    except Exception as e:
        print(f"Error in loading: {e}")
        return []

if __name__=="__main__":
    file_path = "C:/Users/RENTIT/Downloads/LangChain_Interview_Guide.pdf"
    data = load_pdf(file_path)

    if data:
        print(f"Texts in the page: {data[0].page_content[:200]}")
