import { useState } from "react";

function Resume() {

  const [file, setFile] = useState(null);

  const uploadResume = () => {

    if (!file) {
      alert("Please select a resume");
      return;
    }

    alert("Resume uploaded successfully");

  };


  const downloadResume = () => {

    if (file) {

      const url = URL.createObjectURL(file);

      const link = document.createElement("a");
      link.href = url;
      link.download = file.name;

      document.body.appendChild(link);
      link.click();

      document.body.removeChild(link);

    }

  };


  return (

    <div className="container mt-5">

      <div className="card shadow p-4">

        <h2>Resume Management 📄</h2>


        <input
          type="file"
          className="form-control"
          onChange={(e)=>setFile(e.target.files[0])}
        />


        <button
          className="btn btn-success mt-3"
          onClick={uploadResume}
        >
          Upload Resume
        </button>


        {file && (

          <div className="mt-4">

            <h5>Resume:</h5>

            <p>✅ {file.name}</p>


            <button
              className="btn btn-primary"
              onClick={downloadResume}
            >
              Download Resume
            </button>

          </div>

        )}

      </div>

    </div>

  );
}

export default Resume;