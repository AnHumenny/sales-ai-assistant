import { useState } from "react";
import "./App.css";

function App() {
  const [message, setMessage] = useState("");
  const [customerMessage, setCustomerMessage] = useState(
    "Здравствуйте! Что можно предложить дополнительно к O-complex Clean?"    //      шаблон
  );
  const [customerReply, setCustomerReply] = useState("");
  const [managerHint, setManagerHint] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function handleSubmit(event) {
    event.preventDefault();

    const text = message.trim();

    if (!text || loading) {
      return;
    }

    setLoading(true);
    setError("");
    setCustomerReply("");
    setManagerHint("");

    setCustomerMessage(text);

    try {
      const response = await fetch("http://127.0.0.1:8000/api/v1/chat", {           // вынести
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          message: text,
        }),
      });

      if (!response.ok) {
        throw new Error(`HTTP ${response.status}`);
      }

      const data = await response.json();

      setCustomerReply(data.customer_reply);
      setManagerHint(data.manager_hint);
      setMessage("");
    } catch (err) {
      console.error(err);
      setError("Не удалось получить ответ от AI.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="app">
      <header className="header">
        <h1>AI Sales Assistant</h1>
        <span className="status">● AI готов</span>
      </header>

      <main className="workspace">
        <section className="chat-panel">
          <div className="panel-title">Диалог с клиентом</div>

          <div className="messages">
            <div className="message customer">
              <div className="message-label">Клиент</div>
              <div className="message-text">
                {customerMessage}
              </div>
            </div>
          </div>

          <form className="input-area" onSubmit={handleSubmit}>
            <textarea
              value={message}
              onChange={(event) => setMessage(event.target.value)}
              placeholder="Введите сообщение клиента..."
              rows="4"
              disabled={loading}
            />

            <button type="submit" disabled={loading}>
              {loading ? "AI думает..." : "Спросить AI"}
            </button>
          </form>

          {error && <div className="error">{error}</div>}
        </section>

        <aside className="assistant-panel">
          <div className="panel-title">AI Assistant</div>

          <div className="result-block">
            <div className="result-title">Ответ клиенту</div>

            <div className={`result-content ${!customerReply ? "muted" : ""}`}>
              {customerReply || "Здесь появится готовый ответ клиенту."}
            </div>
          </div>

          <div className="result-block manager">
            <div className="result-title">Подсказка менеджеру</div>

            <div className={`result-content ${!managerHint ? "muted" : ""}`}>
              {managerHint || "Здесь появится рекомендация для менеджера."}
            </div>
          </div>
        </aside>
      </main>
    </div>
  );
}

export default App;
