# Setup Guide

## 1. Prerequisites

Before setting up the Adaptive AI Learning Planner, ensure you have the following installed:

*   **Python 3.10+**: The core backend language.
*   **PostgreSQL**: For persistent data storage.
*   **Redis** (Optional): For caching and task queues.
*   **Vector DB**: FAISS or ChromaDB for knowledge retrieval.

## 2. Environment Variables

Create a `.env` file in the root directory with the following keys:

```bash
DATABASE_URL=postgresql://user:password@localhost:5432/learning_planner
OPENAI_API_KEY=sk-...
VECTOR_DB_PATH=./data/vector_store
SECRET_KEY=your_secret_key
```

## 3. Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/cyfuture-india/learning-planner.git
    cd learning-planner
    ```

2.  **Create a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run migrations:**
    ```bash
    alembic upgrade head
    ```

## 4. Running the Application

To start the backend server:

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`.
Access the API documentation at `http://localhost:8000/docs`.

## 5. Testing

Run the test suite to verify the installation:

```bash
pytest
```
