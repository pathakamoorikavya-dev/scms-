import { useState } from "react";
import axios from "axios";

function Register() {

  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const handleRegister = async () => {
    try {
      const response = await axios.post(
        "http://127.0.0.1:8000/users/register",
        {
          name,
          email,
          password
        }
      );

      alert("Registration Successful");
      console.log(response.data);

    } catch (error) {
      alert("Registration Failed");
      console.log(error);
    }
  };


  return (
    <div className="container mt-5">

      <div className="row justify-content-center">

        <div className="col-md-4">

          <div className="card shadow p-4">

            <h2 className="text-center mb-4">
              SCMS Register
            </h2>


            <input
              className="form-control mb-3"
              placeholder="Enter Name"
              onChange={(e)=>setName(e.target.value)}
            />


            <input
              type="email"
              className="form-control mb-3"
              placeholder="Enter Email"
              onChange={(e)=>setEmail(e.target.value)}
            />


            <input
              type="password"
              className="form-control mb-3"
              placeholder="Enter Password"
              onChange={(e)=>setPassword(e.target.value)}
            />


            <button
              className="btn btn-success w-100"
              onClick={handleRegister}
            >
              Register
            </button>


          </div>

        </div>

      </div>

    </div>
  );
}

export default Register;