import { useState } from "react";

function App() {
  const [text, setText] = useState("");
  const [model, setModel] = useState("rf");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setResult(null);

    try {
      const response = await fetch("http://127.0.0.1:8080/predict/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text, model }),
      });

      const data = await response.json();
      setResult(data.prediction);
    } catch (error) {
      console.error("Error:", error);
      setResult("Error connecting to backend");
    }

    setLoading(false);
  };

  return (
    <div style={{ padding: "20px", maxWidth: "600px", margin: "auto" }}>
      <h2>📰 Fake News Detection</h2>
      <form onSubmit={handleSubmit}>
        <textarea
          rows="5"
          style={{ width: "100%", marginBottom: "10px" }}
          placeholder="Enter news text here..."
          value={text}
          onChange={(e) => setText(e.target.value)}
          required
        />
        <br />
        <label>
          Choose model:
          <select
            value={model}
            onChange={(e) => setModel(e.target.value)}
            style={{ marginLeft: "10px" }}
          >
            <option value="rf">Random Forest</option>
            <option value="nb">Naive Bayes</option>
          </select>
        </label>
        <br />
        <button type="submit" style={{ marginTop: "10px" }}>
          {loading ? "Checking..." : "Check News"}
        </button>
      </form>

      {result && (
        <div style={{ marginTop: "20px", fontSize: "18px" }}>
          Prediction: <strong>{result}</strong>
        </div>
      )}
    </div>
  );
}

export default App;