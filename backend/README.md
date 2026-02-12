# B-Learnix AI Backend

## Overview
B-Learnix AI is a full-stack web platform that leverages Retrieval-Augmented Generation (RAG) to enhance user interactions through intelligent chat and document processing capabilities. This backend is built using FastAPI, providing a robust and efficient API for the frontend application.

## Project Structure
The backend is organized into several key directories:

- **app**: Contains the main application code.
  - **api**: Defines the API routes for chat and document handling.
  - **core**: Contains core configuration and security functionalities.
  - **services**: Implements business logic, including RAG, embedding, and LLM services.
  - **models**: Defines data schemas for request and response validation.
  - **utils**: Contains utility functions, including vector store interactions.

## Setup Instructions

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   cd b-learnix-ai/backend
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

### Running the Application
To start the FastAPI application, run:
```
uvicorn app.main:app --reload
```
This will start the server at `http://127.0.0.1:8000`.

### API Documentation
The automatically generated API documentation can be accessed at:
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Usage Guidelines
- Use the `/chat` endpoint to send and receive messages.
- Use the `/documents` endpoint to upload and retrieve documents.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for details.