import { useState } from "react";
import axios from "axios";

function QRGenerate() {

  const [data, setData] = useState("");
  const [qrImage, setQrImage] = useState("");

  const generateQR = async () => {
    try {

      const response = await axios.post(
        `http://127.0.0.1:8000/qr/generate?data=${data}`
      );

      const path = response.data.file_path.replace("\\", "/");

      setQrImage(
        `http://127.0.0.1:8000/${path}`
      );

    } catch (error) {
      console.log(error);
      alert("QR Generation Failed");
    }
  };


  return (
    <div className="container mt-5">

      <div className="card shadow p-4 text-center">

        <h2>QR Code Generation</h2>

        <input
          className="form-control mt-3"
          placeholder="Enter Data"
          value={data}
          onChange={(e) => setData(e.target.value)}
        />


        <button
          className="btn btn-primary mt-3"
          onClick={generateQR}
        >
          Generate QR
        </button>


        {qrImage && (
          <div className="mt-4">

            <h5>Generated QR Code</h5>

            <img
              src={qrImage}
              width="250"
              alt="QR Code"
            />

          </div>
        )}

      </div>

    </div>
  );
}

export default QRGenerate;