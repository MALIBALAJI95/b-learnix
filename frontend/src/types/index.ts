interface ChatMessage {
    id: string;
    user: string;
    message: string;
    timestamp: Date;
}

interface Document {
    id: string;
    title: string;
    content: string;
    uploadedAt: Date;
}

interface ApiResponse<T> {
    success: boolean;
    data?: T;
    error?: string;
}

export type { ChatMessage, Document, ApiResponse };