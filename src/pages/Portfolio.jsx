function Portfolio() {

  return (

    <div className="container mt-5">

      <div className="card shadow p-4">

        <h2 className="text-center">
          AI Portfolio Builder 💼
        </h2>


        <hr />


        <h4>About Me 👤</h4>

        <p>
          I am a Computer Science student specializing in Data Science.
          I am interested in Full Stack Development, Artificial Intelligence,
          and building innovative technology solutions.
        </p>


        <h4 className="mt-4">
          Skills 🛠️
        </h4>

        <div>
          <span className="badge bg-primary m-1">
            Python
          </span>

          <span className="badge bg-primary m-1">
            React.js
          </span>

          <span className="badge bg-primary m-1">
            FastAPI
          </span>

          <span className="badge bg-primary m-1">
            MySQL
          </span>

          <span className="badge bg-primary m-1">
            Data Science
          </span>
        </div>


        <h4 className="mt-4">
          Projects 🚀
        </h4>


        <ul>

          <li>
            <b>Smart Career Management System (SCMS)</b>
            <br />
            Student profile, resume, portfolio and certificate verification platform.
          </li>


          <li className="mt-2">
            <b>Smart Agriculture System</b>
            <br />
            IoT-based agriculture monitoring using sensors.
          </li>


          <li className="mt-2">
            <b>QR Verification System</b>
            <br />
            QR-based certificate authentication system.
          </li>

        </ul>


        <h4 className="mt-4">
          Certificates 🏆
        </h4>

        <p>
          Data Science | Full Stack Development | AI Workshops
        </p>


        <h4 className="mt-4">
          AI Portfolio Generator 🤖
        </h4>

        <textarea
          className="form-control"
          placeholder="Enter prompt to improve your portfolio..."
        />


        <button className="btn btn-success mt-3">
          Generate Portfolio
        </button>


      </div>

    </div>

  );
}

export default Portfolio;