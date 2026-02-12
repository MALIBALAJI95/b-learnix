# B-Learnix AI

B-Learnix AI is a full-stack web platform that leverages FastAPI for the backend and React for the frontend, implementing a Retrieval-Augmented Generation (RAG) system. This project aims to provide an interactive learning experience by integrating AI-driven chat capabilities and document processing.

## Project Structure

```
b-learnix-ai
├── backend
│   ├── app
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── api
│   │   │   ├── __init__.py
│   │   │   └── routes
│   │   │       ├── __init__.py
│   │   │       ├── chat.py
│   │   │       └── documents.py
│   │   ├── core
│   │   │   ├── __init__.py
│   │   │   ├── config.py
│   │   │   └── security.py
│   │   ├── services
│   │   │   ├── __init__.py
│   │   │   ├── rag_service.py
│   │   │   ├── embedding_service.py
│   │   │   └── llm_service.py
│   │   ├── models
│   │   │   ├── __init__.py
│   │   │   └── schemas.py
│   │   └── utils
│   │       ├── __init__.py
│   │       └── vector_store.py
│   ├── requirements.txt
│   └── README.md
├── frontend
│   ├── src
│   │   ├── App.tsx
│   │   ├── index.tsx
│   │   ├── components
│   │   │   ├── Chat.tsx
│   │   │   ├── DocumentUpload.tsx
│   │   │   └── MessageList.tsx
│   │   ├── services
│   │   │   └── api.ts
│   │   ├── hooks
│   │   │   └── useChat.ts
│   │   └── types
│   │       └── index.ts
│   ├── public
│   │   └── index.html
│   ├── package.json
│   ├── tsconfig.json
│   └── README.md
├── docker-compose.yml
└── README.md
```

## Backend

The backend is built using FastAPI and includes the following components:

- **API Routes**: Handles chat and document-related requests.
- **Core Services**: Manages configuration, security, and the RAG logic.
- **Models**: Defines data schemas for validation.
- **Utilities**: Provides helper functions for vector storage and retrieval.

### Setup Instructions

1. Navigate to the `backend` directory.
2. Install the required dependencies using:
   ```
   pip install -r requirements.txt
   ```
3. Run the FastAPI application:
   ```
   uvicorn app.main:app --reload
   ```

## Frontend

The frontend is developed using React and includes:

- **Components**: For chat interaction and document uploads.
- **Services**: To communicate with the backend API.
- **Hooks**: For managing chat state.

### Setup Instructions

1. Navigate to the `frontend` directory.
2. Install the required dependencies using:
   ```
   npm install
   ```
3. Start the React application:
   ```
   npm start
   ```

## Docker

To run the application using Docker, use the provided `docker-compose.yml` file. Execute the following command in the root directory:

```
docker-compose up
```

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.