import { useState } from "react";
import axios from "axios";

function Verification() {

  const [id, setId] = useState("");
  const [message, setMessage] = useState("");

  const verify = async () => {

    if (!id) {
      setMessage("Enter Certificate ID");
      return;
    }

    try {
      const res = await axios.get(
        `http://127.0.0.1:8000/verification/${id}`
      );

      setMessage(
        "Certificate Verified Successfully"
      );

      console.log(res.data);

    } catch (error) {

      setMessage(
        "Certificate Not Found"
      );

      console.log(error);
    }
  };


  return (
    <div className="container mt-5">

      <div className="card p-4 shadow">

        <h2>Certificate Verification</h2>

        <input
          className="form-control mt-3"
          placeholder="Enter Certificate ID"
          value={id}
          onChange={(e)=>setId(e.target.value)}
        />

        <button
          className="btn btn-primary mt-3"
          onClick={verify}
        >
          Verify
        </button>

        <h5 className="mt-4">
          Status:
        </h5>

        <p>{message}</p>

      </div>

    </div>
  );
}

export default Verification;