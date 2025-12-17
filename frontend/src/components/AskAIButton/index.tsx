import React, { useState, useEffect, useRef } from 'react';
import styles from './styles.module.css';

export function Chatbot({ initialSelectedText = '', onClose }) {
  const [query, setQuery] = useState('');
  const [messages, setMessages] = useState([]);
  const chatRef = useRef(null);

  useEffect(() => {
    if (initialSelectedText) {
      setMessages([{ role: 'system', content: `Context: "${initialSelectedText}"` }]);
    }
  }, [initialSelectedText]);

  const handleSendMessage = async () => {
    if (!query) return;

    const userMessage = { role: 'user', content: query };
    const newMessages = [...messages, userMessage];
    setMessages(newMessages);
    setQuery('');

    // Backend API call
    try {
      const response = await fetch('/api/query', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ query: `${initialSelectedText ? `Context: "${initialSelectedText}"\n\n` : ''}${query}` }),
      });
      const data = await response.json();
      setMessages((prevMessages) => [...prevMessages, { role: 'assistant', content: data.response }]);
    } catch (error) {
      console.error('Error fetching AI response:', error);
      setMessages((prevMessages) => [...prevMessages, { role: 'assistant', content: 'Sorry, I am having trouble connecting to the backend.' }]);
    }
  };

  return (
    <div className={styles.chatContainer} ref={chatRef}>
      <div className={styles.chatHeader}>
        <h3>Ask AI</h3>
        <button onClick={onClose}>X</button>
      </div>
      <div className={styles.chatMessages}>
        {messages.map((msg, index) => (
          <div key={index} className={`${styles.message} ${styles[msg.role]}`}>
            {msg.content}
          </div>
        ))}
      </div>
      <div className={styles.chatInput}>
        <input
          type="text"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          onKeyPress={(e) => e.key === 'Enter' && handleSendMessage()}
          placeholder="Ask a follow-up question..."
        />
        <button onClick={handleSendMessage}>Send</button>
      </div>
    </div>
  );
}

export default function FloatingAskAIButton() {
  const [position, setPosition] = useState({ x: 0, y: 0 });
  const [selectedText, setSelectedText] = useState('');
  const [showButton, setShowButton] = useState(false);
  const [showChat, setShowChat] = useState(false);

  const handleMouseUp = () => {
    const selection = window.getSelection();
    const text = selection.toString().trim();
    if (text) {
      const range = selection.getRangeAt(0);
      const rect = range.getBoundingClientRect();
      setPosition({ x: rect.left + window.scrollX, y: rect.bottom + window.scrollY });
      setSelectedText(text);
      setShowButton(true);
    } else {
      setShowButton(false);
    }
  };

  useEffect(() => {
    document.addEventListener('mouseup', handleMouseUp);
    return () => {
      document.removeEventListener('mouseup', handleMouseUp);
    };
  }, []);

  const handleAskAI = () => {
    setShowButton(false);
    setShowChat(true);
  };

  const handleCloseChat = () => {
    setShowChat(false);
  };

  return (
    <>
      {showButton && (
        <button
          className={styles.askButton}
          style={{ top: position.y, left: position.x }}
          onClick={handleAskAI}
        >
          Ask AI
        </button>
      )}
      {showChat && (
        <Chatbot initialSelectedText={selectedText} onClose={handleCloseChat} />
      )}
    </>
  );
}

