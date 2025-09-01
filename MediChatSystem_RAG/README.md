# MediChatSystem RAG

MediChatSystem RAG is a Retrieval-Augmented Generation (RAG)-based system designed to process and analyze medical documents, such as PDFs, and provide intelligent responses to user queries. This project includes a Streamlit-based user interface for uploading PDFs and interacting with the system.

---

## What is RAG?

**Retrieval-Augmented Generation (RAG)** is a technique that combines a retrieval system with a generative model. It works as follows:

1. **Retrieve:** Relevant documents or data are retrieved from a knowledge base (e.g., PDFs, databases).
2. **Augment:** The retrieved data is used to provide context to the generative model.
3. **Generate:** The generative model produces a response based on the augmented context.

This approach is particularly useful for:
- Providing accurate and context-aware responses.
- Reducing hallucinations in generative models.
- Leveraging domain-specific knowledge (e.g., medical documents).

---

## Features

- **PDF Upload via Streamlit:** Enables users to upload one or more PDF files through a user-friendly interface.
- **PDF Text Extraction:** Extracts text from PDF files using the `pypdf` library.
- **RAG Pipeline:** Combines the extracted text with a retrieval system to answer user queries.
- **Medical Use Case:** Tailored for processing medical documents to assist in healthcare-related queries.

---

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/MediChatSystem_RAG.git
   cd MediChatSystem_RAG
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

---

## Usage

### Run the Streamlit App
To launch the Streamlit app, run the following command:
```bash
streamlit run app/main.py
```
This will start the app, and you can access it in your browser at `http://localhost:8501`.

### Upload PDFs
- Use the sidebar to upload one or more PDF files.
- The app will extract text from the uploaded PDFs and process them.

### Integrate with RAG
1. Extract text from your PDFs.
2. Store the extracted text in a vector database (e.g., Weaviate, Pinecone, or ChromaDB).
3. Use a generative model (e.g., OpenAI GPT) to query the database and generate responses.

---

## Requirements

- Python 3.8+
- Libraries:
  - `streamlit`
  - `pypdf`
  - `openai`
  - `FAISS` (or other vector database client)
  - `numpy`

---

## Example Workflow

1. **Upload PDFs:**
   Use the Streamlit app to upload PDFs.
2. **Extract Text:**
   Extract text from the uploaded PDFs using the `extract_text_from_pdf` utility.
3. **Store in Vector Database:**
   Store the extracted text as embeddings in a vector database.
4. **Query and Generate:**
   Use a generative model to query the database and generate responses.

---

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

---

## License

This project is licensed under the MIT License.