import React, { useState } from "react";
import axios from "axios";

function TestUI({ resumeId }) {
  const [questions, setQuestions] = useState([]);
  const [answers, setAnswers] = useState({});
  const [feedback, setFeedback] = useState(null);

  // ✅ Send JSON instead of FormData
  const generateTest = async () => {
    try {
      const res = await axios.post("http://localhost:8000/generate_test", {
        resume_id: resumeId,
      });
      setQuestions(res.data.test);
    } catch (err) {
      console.error("Error generating test:", err);
    }
  };

  const handleAnswerChange = (index, value) => {
    setAnswers((prev) => ({ ...prev, [index]: value }));
  };

  // ✅ Send JSON instead of FormData
  const submitTest = async () => {
    try {
      const res = await axios.post("http://localhost:8000/submit_test", {
        resume_id: resumeId,
        answers: answers,
      });
      setFeedback(res.data.feedback);
    } catch (err) {
      console.error("Error submitting test:", err);
    }
  };

  if (!resumeId) return <p>Please upload resume first.</p>;

  return (
    <div>
      <h2>Test</h2>
      <button onClick={generateTest}>Take Test</button>
      {questions.map((q, idx) => (
        <div key={idx}>
          <p>{q.question}</p>
          {q.options.map((opt, i) => (
            <label key={i}>
              <input
                type="radio"
                name={`q${idx}`}
                value={opt}
                onChange={() => handleAnswerChange(idx, opt)}
              />
              {opt}
            </label>
          ))}
        </div>
      ))}
      {questions.length > 0 && <button onClick={submitTest}>Submit Test</button>}
      {feedback && (
        <div>
          <h3>Results</h3>
          <pre>{JSON.stringify(feedback, null, 2)}</pre>
        </div>
      )}
    </div>
  );
}

export default TestUI;
