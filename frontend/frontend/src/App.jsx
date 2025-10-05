import { useState } from 'react';
import axios from 'axios';

function App() {
  const [file, setFile] = useState(null);
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");

  const uploadFile = async () => {
    const formData = new FormData();
    formData.append("file", file);
    const res = await axios.post("http://127.0.0.1:8000/upload", formData);
    alert(res.data.status);
  };

  const askQuestion = async () => {
    const res = await axios.post("http://127.0.0.1:8000/query", { question });
    setAnswer(res.data.answer);
  };

  return (
    <div style={{ padding: "2rem" }}>
      <h1>Research Project Assistant</h1>

      <h2>Upload PDF</h2>
      <input type="file" onChange={e => setFile(e.target.files[0])} />
      <button onClick={uploadFile}>Upload</button>

      <h2>Ask a Question</h2>
      <input value={question} onChange={e => setQuestion(e.target.value)} placeholder="Ask about your PDF" />
      <button onClick={askQuestion}>Ask</button>

      <p><b>Answer:</b> {answer}</p>
    </div>
  );
}

export default App;
