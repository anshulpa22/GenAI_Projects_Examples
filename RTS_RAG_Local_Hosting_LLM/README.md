# RTS RAG ChatBot: Cloud-Powered Medical Insights with Hyperstack, AWS S3, and ChromaDB

RTS RAG Local Hosting LLM is a Retrieval-Augmented Generation (RAG)-based system designed for processing and analyzing medical reports. The system leverages Hyperstack for cloud processing, utilizing H100 cloud GPUs for generating multilingual embeddings and chat completions. It provides a user-friendly interface for uploading, storing, and managing medical reports, while enabling advanced querying and communication features.

---

## Features

### 1. **Cloud Processing with Hyperstack**
- Utilizes **H100 cloud GPUs** for:
  - Generating multilingual embeddings using the `BAAI/bge-m3` model.
  - Chat completions using the `openai/gpt-oss-20b` model.

### 2. **User Interface**
- Upload medical reports via an intuitive interface.
- Reports are securely stored in an **AWS S3 bucket**.
- Embedded reports are stored in **ChromaDB**, enabling efficient vector-based search.

### 3. **Email Integration**
- Send medical reports via email.
- Raise support tickets directly from the interface.
- Uses Gmail SMTP for email communication.

### 4. **RAG Pipeline**
- Combines embeddings from ChromaDB with the LLM for context-aware responses.
- Enables semantic search and intelligent querying of medical documents.

---

## Architecture

1. **Input:**
   - Users upload medical reports through the interface.
2. **Storage:**
   - Reports are stored in an AWS S3 bucket.
   - Embeddings are generated and stored in ChromaDB.
3. **Processing:**
   - H100 GPUs process embeddings and chat completions.
4. **Output:**
   - Users receive insights, responses, or emails based on their queries.

---

## Setup

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/RTS_RAG_Local_Hosting_LLM.git
cd RTS_RAG_Local_Hosting_LLM
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables
- Update the `.env` file with your credentials:
  ```properties
  OPENAI_API_KEY=not-needed
  OPENAI_API_BASE=http://"public_ip":8000/v1
  OPENAI_EMBEDDING_BASE=http://"public_ip":8000/v1
  OPENAI_EMBEDDING_KEY=dummy
  LLM_MODEL=openai/gpt-oss-20b
  EMBEDDING_MODEL=BAAI/bge-m3

  EMAIL_SENDER=your-email@example.com
  EMAIL_PASSWORD=your-email-password
  EMAIL_SMTP_SERVER=smtp.gmail.com
  EMAIL_SMTP_PORT=587

  CHROMA_API_KEY=your-chroma-api-key
  CHROMA_TENANT=your-chroma-tenant-id
  CHROMA_DATABASE=your-chroma-database
  CHROMA_COLLECTION=your-chroma-collection

  S3_ACCESS_KEY=your-s3-access-key
  S3_SECRET_KEY=your-s3-secret-key
  S3_BUCKET_NAME=your-s3-bucket-name
  S3_REGION=your-s3-region
  ```

---

## Usage

### 1. Run the Application
Start the Streamlit app:
```bash
streamlit run main.py
```

### 2. Upload Medical Reports
- Use the interface to upload one or more medical reports.
- Reports are stored in the S3 bucket and embedded in ChromaDB.

### 3. Query the System
- Ask questions about the uploaded reports.
- The system uses the RAG pipeline to generate intelligent responses.

### 4. Send Emails
- Send reports or raise tickets via email directly from the interface.

---

## Requirements

- Python 3.8+
- Libraries:
  - `streamlit`
  - `pypdf`
  - `chromadb`
  - `openai`
  - `langchain`

---

## Notes

- Ensure your AWS S3 bucket and ChromaDB credentials are correctly configured in the `.env` file.
- The system is optimized for medical use cases but can be adapted for other domains.

---

## License

This project is licensed under the MIT License.

---

## Acknowledgments

- **Hyperstack** for providing H100 cloud GPUs.
- **ChromaDB** for efficient vector database management.
- **AWS S3** for secure storage solutions.