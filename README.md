# FastAPI Todo List

This project is a simple Todo List application built with FastAPI.

## Getting Started

### Prerequisites
- Python 3.8+
- pip (Python package installer)

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/joelproxi/fastapi_todo_list_dbzeo.git
   cd fastapi_todo_list_dbzeo
   ```
2. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Server
To start the FastAPI server, run either:

**Option 1: Using uvicorn directly (recommended)**
```bash
uvicorn main:app --reload
```

**Option 2: Using Python**
```bash
python main.py
```

The server will start at `http://127.0.0.1:8000` by default.

### Accessing Swagger UI
Once the server is running, you can access the Swagger UI at:

```
http://127.0.0.1:8000/docs
```

This interface allows you to test the API endpoints interactively.

## Usage
You can create, read, update, and delete todos using the provided API endpoints.

## License
This project is licensed under the MIT License.