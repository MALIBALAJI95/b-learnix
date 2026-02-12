import { useState, useEffect } from 'react';
import { sendMessage } from '../services/api';

const useChat = () => {
    const [messages, setMessages] = useState([]);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);

    const sendChatMessage = async (message) => {
        setLoading(true);
        setError(null);
        try {
            const response = await sendMessage(message);
            setMessages((prevMessages) => [...prevMessages, response.data]);
        } catch (err) {
            setError(err.message);
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        // Optionally, you can implement logic to fetch initial messages or handle other side effects here.
    }, []);

    return { messages, loading, error, sendChatMessage };
};

export default useChat;