import { Routes, Route, Link } from "react-router-dom";

import Login from "./pages/Login";
import Register from "./pages/Register";
import Dashboard from "./pages/Dashboard";
import Students from "./pages/Students";
import Organizations from "./pages/Organizations";
import Verification from "./pages/Verification";
import QRGenerate from "./pages/QRGenerate";
import Certificate from "./pages/Certificate";

import Profile from "./pages/Profile";
import Resume from "./pages/Resume";
import Portfolio from "./pages/Portfolio";
import Notifications from "./pages/Notifications";


function App() {

  return (
    <>

      <nav className="navbar navbar-dark bg-dark p-3">

        <Link className="navbar-brand" to="/dashboard">
          SCMS
        </Link>


        <div>

          <Link className="btn btn-light mx-1" to="/students">
            Students
          </Link>


          <Link className="btn btn-light mx-1" to="/organizations">
            Organizations
          </Link>


          <Link className="btn btn-light mx-1" to="/verification">
            Verification
          </Link>


          <Link className="btn btn-light mx-1" to="/qr">
            QR
          </Link>


          <Link className="btn btn-light mx-1" to="/certificate">
            Certificate
          </Link>


          <Link className="btn btn-light mx-1" to="/profile">
            Profile
          </Link>


          <Link className="btn btn-light mx-1" to="/resume">
            Resume
          </Link>


          <Link className="btn btn-light mx-1" to="/portfolio">
            Portfolio
          </Link>


          <Link className="btn btn-light mx-1" to="/notifications">
            Notifications
          </Link>

        </div>

      </nav>



      <Routes>

        <Route path="/" element={<Login />} />

        <Route path="/register" element={<Register />} />


        <Route path="/dashboard" element={<Dashboard />} />


        <Route path="/students" element={<Students />} />


        <Route path="/organizations" element={<Organizations />} />


        <Route path="/verification" element={<Verification />} />


        <Route path="/qr" element={<QRGenerate />} />


        <Route path="/certificate" element={<Certificate />} />


        <Route path="/profile" element={<Profile />} />


        <Route path="/resume" element={<Resume />} />


        <Route path="/portfolio" element={<Portfolio />} />


        <Route path="/notifications" element={<Notifications />} />


      </Routes>

    </>
  );
}


export default App;