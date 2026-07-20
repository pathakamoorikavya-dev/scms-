import { useState } from "react";
import axios from "axios";

function Login() {

  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const handleLogin = async () => {
    try {
      const response = await axios.post(
        "http://127.0.0.1:8000/users/login",
        {
          email: email,
          password: password
        }
      );

      console.log(response.data);
      alert("Login Successful");

    } catch (error) {
      console.log(error);
      alert("Login Failed");
    }
  };


  return (
    <div className="container mt-5">
      <div className="row justify-content-center">

        <div className="col-md-4">

          <div className="card shadow p-4">

            <h2 className="text-center mb-4">
              SCMS Login
            </h2>


            <label>Email</label>
            <input
              type="email"
              className="form-control mb-3"
              placeholder="Enter your email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
            />


            <label>Password</label>
            <input
              type="password"
              className="form-control mb-3"
              placeholder="Enter your password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
            />


            <button
              className="btn btn-primary w-100"
              onClick={handleLogin}
            >
              Login
            </button>


          </div>

        </div>

      </div>
    </div>
  );
}


export default Login;