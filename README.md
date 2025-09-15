# FastAPI Project

This project is built with [FastAPI](https://fastapi.tiangolo.com/) 🚀

## Requirements
- Python 3.9+ (recommended)
- [pip](https://pip.pypa.io/en/stable/)

## Setup

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd <your-repo-folder>

2. Create a virtual environment (optional but recommended)

```bash
python -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Run the server
Start the FastAPI server with:

```bash
uvicorn src.main:app --reload
```
The --reload flag restarts the server automatically on code changes.

The API will be available at: http://127.0.0.1:8000