import React, { useState } from "react";
import UploadForm from "./components/UploadForm";
import ImagePreview from "./components/ImagePreview";
import "./styles.css";

function App() {
  const [originalImage, setOriginalImage] = useState(null);
  const [maskedImage, setMaskedImage] = useState(null);

  return (
    <div className="app">
      <h2>🔒 PII Masking App</h2>
      <UploadForm setMaskedImage={setMaskedImage} setOriginalImage={setOriginalImage} />
      <div className="preview-container">
        <ImagePreview originalImage={originalImage} maskedImage={maskedImage} />
      </div>
    </div>
  );
}

export default App;
