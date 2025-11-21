import { useState } from 'react'
import axios from 'axios'
import './App.css'

function App() {
  const [messages, setMessages] = useState([
    { sender: 'bot', text: 'Olá! Sou seu assistente de vendas. O que você procura hoje?' }
  ])
  const [input, setInput] = useState('')
  const [isLoading, setIsLoading] = useState(false)

  const sendMessage = async () => {
    if (!input.trim()) return

    // 1. Adiciona mensagem do usuário na tela
    const userMessage = { sender: 'user', text: input }
    setMessages((prev) => [...prev, userMessage])
    setInput('')
    setIsLoading(true)

    try {
      // 2. Chama o Backend (FastAPI)
      const response = await axios.post('http://127.0.0.1:8000/chat', {
        message: userMessage.text
      })

      // 3. Adiciona resposta da IA na tela
      const botMessage = { sender: 'bot', text: response.data.response }
      setMessages((prev) => [...prev, botMessage])
    } catch (error) {
      console.error("Erro:", error)
      const errorMessage = { sender: 'bot', text: 'Desculpe, tive um erro ao conectar com o servidor.' }
      setMessages((prev) => [...prev, errorMessage])
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <div className="chat-container">
      <header className="chat-header">
        🛍️ Assistente de Vendas IA (RAG)
      </header>

      <div className="messages-area">
        {messages.map((msg, index) => (
          <div key={index} className={`message ${msg.sender}`}>
            {msg.text}
          </div>
        ))}
        {isLoading && <div className="message bot">Digitando...</div>}
      </div>

      <div className="input-area">
        <input
          type="text"
          placeholder="Ex: Qual o notebook mais barato?"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyPress={(e) => e.key === 'Enter' && sendMessage()}
          disabled={isLoading}
        />
        <button onClick={sendMessage} disabled={isLoading}>
          {isLoading ? '...' : 'Enviar'}
        </button>
      </div>
    </div>
  )
}

export default App