import React from "react";
import ReactMarkdown from "react-markdown";

export default function MoMViewer({ text }) {
  return (
    <div
      className="mom-viewer"
      style={{
        marginTop: "20px",
        padding: "15px",
        border: "1px solid #ddd",
        borderRadius: "8px",
        background: "#fafafa",
      }}
    >
      <ReactMarkdown>{text}</ReactMarkdown>
    </div>
  );
}
