import React from "react";

function ImagePreview({ originalImage, maskedImage }) {
  if (!originalImage && !maskedImage) {
    return null; // show nothing until something is uploaded
  }

  return (
    <div className="image-preview">
      {originalImage && (
        <div>
          <h3>Original</h3>
          <img src={originalImage} alt="Original Upload" />
        </div>
      )}
      {maskedImage && (
        <div>
          <h3>Masked</h3>
          <img src={maskedImage} alt="Masked Result" />
        </div>
      )}
    </div>
  );
}

export default ImagePreview;
