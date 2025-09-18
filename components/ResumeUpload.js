import React, { useState } from "react";
import axios from "axios";

function ResumeUpload({ onResumeUploaded }) {
  const [file, setFile] = useState(null);
  const [jobDesc, setJobDesc] = useState("");

  const uploadResume = async () => {
    const formData = new FormData();
    formData.append("file", file);
    formData.append("job_description", jobDesc);

    const res = await axios.post("http://localhost:8000/upload_resume", formData, {
      headers: { "Content-Type": "multipart/form-data" },
    });
    onResumeUploaded(res.data.resume_id);
  };

  return (
    <div>
      <h2>Upload Resume & Job Description</h2>
      <input type="file" onChange={e => setFile(e.target.files[0])} />
      <textarea placeholder="Job Description" value={jobDesc} onChange={e => setJobDesc(e.target.value)} />
      <button onClick={uploadResume}>Upload & Continue</button>
    </div>
  );
}

export default ResumeUpload;
