from langchain_community.document_loaders import PyPDFLoader

file_path = "C:/Users/RENTIT/Downloads/LangChain_Interview_Guide.pdf"

loader = PyPDFLoader(file_path)

pages = loader.load()

if pages:
    print(f"Total Pages: {len(pages)}")
    print(f"First page snippet: {pages[0].page_content[:500]}")