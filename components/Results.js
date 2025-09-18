import React, { useState } from "react";
import axios from "axios";

function Results({ resumeId }) {
  const [answers, setAnswers] = useState("");
  const [feedback, setFeedback] = useState("");

  const evaluate = async () => {
    try {
      const res = await axios.post("http://localhost:8000/submit_test", {
        resume_id: resumeId,
        answers: JSON.parse(answers || "{}"), // expects object not string
      });
      setFeedback(res.data.feedback);
    } catch (err) {
      console.error("Error evaluating:", err);
    }
  };

  return (
    <div>
      <h2>Evaluate Test (Manual)</h2>
      <textarea
        placeholder='{"0": "Answer1", "1": "Answer2"}'
        value={answers}
        onChange={(e) => setAnswers(e.target.value)}
      />
      <button onClick={evaluate}>Evaluate</button>
      <pre>{JSON.stringify(feedback, null, 2)}</pre>
    </div>
  );
}

export default Results;
