import React, {useState} from 'react';
import {createRoot} from 'react-dom/client';
import './style.css';

function App() {
  const [messages, setMessages] = useState([{role:'assistant', text:'Hello! I’m your shopping assistant. Ask about products, orders (try A1001), shipping or returns.'}]);
  const [input, setInput] = useState('');
  const [busy, setBusy] = useState(false);
  async function send(e) {
    e.preventDefault();
    const message = input.trim();
    if (!message || busy) return;
    setMessages(m => [...m, {role:'user', text:message}]);
    setInput(''); setBusy(true);
    try {
      const res = await fetch('http://localhost:8000/chat', {
        method:'POST', headers:{'Content-Type':'application/json'},
        body:JSON.stringify({message, session_id:'browser-demo'})
      });
      if (!res.ok) throw new Error('Backend returned ' + res.status);
      const data = await res.json();
      setMessages(m => [...m, {role:'assistant', text:data.reply}]);
    } catch (err) {
      setMessages(m => [...m, {role:'assistant', text:'I could not reach the support service. Check that the backend is running on port 8000.'}]);
    } finally { setBusy(false); }
  }
  return <main className="shell">
    <header><div className="mark">✦</div><div><h1>Shop Support AI</h1><p>Product and customer service assistant</p></div><span className="status">● Demo online</span></header>
    <section className="chat">{messages.map((m,i)=><div key={i} className={'message '+m.role}><b>{m.role==='user'?'You':'Assistant'}</b><p>{m.text}</p></div>)}{busy&&<div className="typing">Assistant is thinking…</div>}</section>
    <form onSubmit={send}><input value={input} onChange={e=>setInput(e.target.value)} placeholder="Ask about a product, order or policy…" aria-label="Message" /><button disabled={busy||!input.trim()}>Send</button></form>
    <footer>Starter demo · Do not enter payment details or sensitive personal information.</footer>
  </main>;
}
createRoot(document.getElementById('root')).render(<App/>);
