import React, { useState } from 'react';
import { sendMessage } from '../services/api';
import MessageList from './MessageList';

const Chat: React.FC = () => {
    const [input, setInput] = useState('');
    const [messages, setMessages] = useState<string[]>([]);

    const handleSend = async () => {
        if (input.trim()) {
            const newMessages = [...messages, `You: ${input}`];
            setMessages(newMessages);
            setInput('');

            const response = await sendMessage(input);
            setMessages([...newMessages, `Bot: ${response}`]);
        }
    };

    return (
        <div>
            <MessageList messages={messages} />
            <input
                type="text"
                value={input}
                onChange={(e) => setInput(e.target.value)}
                onKeyPress={(e) => e.key === 'Enter' && handleSend()}
            />
            <button onClick={handleSend}>Send</button>
        </div>
    );
};

export default Chat;