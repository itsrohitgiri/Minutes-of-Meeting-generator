import React from "react";

export default function DownloadButtons({ text }) {
  const download = (type) => {
    const element = document.createElement("a");
    const file = new Blob([text], { type: type === "txt" ? "text/plain" : "application/json" });
    element.href = URL.createObjectURL(file);
    element.download = type === "txt" ? "mom.txt" : "mom.json";
    document.body.appendChild(element);
    element.click();
  };

  return (
    <div className="download-buttons">
      <button onClick={() => download("txt")}>Download TXT</button>
      <button onClick={() => download("json")}>Download JSON</button>
    </div>
  );
}
