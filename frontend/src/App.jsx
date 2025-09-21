import React, { useState } from "react";
import UploadForm from "./components/UploadForm.jsx";
import MoMViewer from "./components/MoMViewer.jsx";
import DownloadButtons from "./components/DownloadButtons.jsx";

export default function App() {
  const [momText, setMomText] = useState("");

  return (
    <div className="container" style={{ maxWidth: "900px", margin: "0 auto", padding: "20px" }}>
      <h1>Meeting Minutes Generator</h1>
      <UploadForm setMomText={setMomText} />
      
      {momText && (
        <>
          {/* Viewer will render Markdown */}
          <MoMViewer text={momText} />
          
          {/* Download as PDF/Docx/etc. */}
          <DownloadButtons text={momText} />
        </>
      )}
    </div>
  );
}
