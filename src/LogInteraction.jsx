import { useState } from "react";

export default function LogInteraction() {
  const [text, setText] = useState("");
  const [result, setResult] = useState(null);

  const sendToAI = async () => {
    const res = await fetch(
      `http://127.0.0.1:8000/chat?user_input=${encodeURIComponent(text)}`,
      { method: "POST" }
    );
    const data = await res.json();
    setResult(data.response);
  };

  return (
    <div style={{ display: "flex", gap: "20px", padding: "20px" }}>
      {/* LEFT: FORM */}
      <div style={{ width: "50%" }}>
        <h3>Log HCP Interaction (Form)</h3>
        <input placeholder="Doctor Name" /><br /><br />
        <input placeholder="Medicine" /><br /><br />
        <select>
          <option>Positive</option>
          <option>Neutral</option>
          <option>Negative</option>
        </select><br /><br />
        <textarea placeholder="Summary" /><br /><br />
        <button>Save</button>
      </div>

      {/* RIGHT: AI CHAT */}
      <div style={{ width: "50%" }}>
        <h3>Log using AI</h3>
        <textarea
          value={text}
          onChange={(e) => setText(e.target.value)}
          placeholder="Describe interaction..."
          style={{ width: "100%", height: "120px" }}
        /><br /><br />
        <button onClick={sendToAI}>Send to AI</button>

        {result && (
          <pre style={{ marginTop: "15px", background: "#f5f5f5", padding: "10px" }}>
            {JSON.stringify(result, null, 2)}
          </pre>
        )}
      </div>
    </div>
  );
}
