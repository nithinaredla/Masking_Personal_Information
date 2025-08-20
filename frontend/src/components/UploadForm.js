import React, { useState } from "react";
import API from "../services/api";

function UploadForm({ setMaskedImage, setOriginalImage }) {
  const [file, setFile] = useState(null);

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    setFile(selectedFile);
    setOriginalImage(URL.createObjectURL(selectedFile)); // preview original
  };

  const handleUpload = async () => {
    if (!file) {
      alert("Please select an image first.");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
      const res = await API.post("/upload", formData, { responseType: "blob" });
      setMaskedImage(URL.createObjectURL(res.data));
    } catch (error) {
      console.error("Upload failed:", error);
      alert("Something went wrong. Check if backend is running.");
    }
  };

  return (
    <div className="upload-form">
      <input type="file" accept="image/*" onChange={handleFileChange} />
      <button onClick={handleUpload}>Upload & Mask</button>
    </div>
  );
}

export default UploadForm;
