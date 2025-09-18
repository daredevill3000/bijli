import React, { useState } from "react";
import ResumeUpload from "./components/ResumeUpload";
import TestUI from "./components/TestUI";
// import Results from "./components/Results"; // Optional, only if you keep it

function App() {
  const [resumeId, setResumeId] = useState(null);

  return (
    <div className="App">
      <h1>AI Test & Interview Prep</h1>
      {!resumeId && <ResumeUpload onResumeUploaded={setResumeId} />}
      {resumeId && (
        <>
          <TestUI resumeId={resumeId} />
          {/* <Results resumeId={resumeId} /> */}
        </>
      )}
    </div>
  );
}

export default App;
