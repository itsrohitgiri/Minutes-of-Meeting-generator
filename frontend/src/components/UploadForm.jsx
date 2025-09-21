import React, { useState } from 'react';

export default function UploadForm({ setMomText }) {
  const [file, setFile] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState('');

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
    setError('');
    setMomText('');
  };

  const handleUpload = async (e) => {
    e.preventDefault();
    if (!file) {
      alert("Please select a file first.");
      return;
    }

    setIsLoading(true);
    setError('');
    setMomText('');

    const formData = new FormData();
    formData.append("file", file);

    try {
      const res = await fetch("http://localhost:8000/upload", {
        method: "POST",
        body: formData,
      });

      if (!res.ok) {
        const errorData = await res.json();
        throw new Error(errorData.detail || `Server error: ${res.status}`);
      }

      const data = await res.json();
      console.log("MoM response from backend:", data);

      // Format into Markdown text
      const formattedMom = `
## Minutes of Meeting

### Summary
${data.summary || 'N/A'}

### Decisions Made
${data.decisions && data.decisions.length > 0 
  ? data.decisions.map(d => `- ${d}`).join('\n') 
  : 'N/A'}

### Action Items
${
  data.action_items && data.action_items.length > 0
    ? data.action_items
        .map(ai => `- ${ai.item} (Responsible: ${ai.responsible}${ai.deadline ? `, Deadline: ${ai.deadline}` : ''})`)
        .join('\n')
    : 'N/A'
}

### Open Questions
${data.open_questions && data.open_questions.length > 0 
  ? data.open_questions.map(q => `- ${q}`).join('\n') 
  : 'N/A'}
      `;

      setMomText(formattedMom);

    } catch (err) {
      console.error("Upload failed:", err);
      setError(`Failed to generate MoM: ${err.message}`);
      alert(`Failed to generate MoM. Check the backend logs and browser console.`);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <form onSubmit={handleUpload}>
      <input
        type="file"
        accept="audio/*,video/*"
        onChange={handleFileChange}
        disabled={isLoading}
      />
      <button type="submit" disabled={isLoading || !file}>
        {isLoading ? 'Generating...' : 'Generate MoM'}
      </button>
      {error && <p style={{ color: 'red' }}>{error}</p>}
    </form>
  );
}
