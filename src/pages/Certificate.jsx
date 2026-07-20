function Certificate() {
  return (
    <div className="container mt-5">

      <div className="card shadow p-4">

        <h2>Certificate Generation</h2>

        <hr />

        <input
          className="form-control mb-3"
          placeholder="Enter Student ID"
        />

        <button className="btn btn-success">
          Generate Certificate
        </button>


        <div className="mt-4">
          <p>
            Generated certificate will appear here.
          </p>
        </div>


      </div>

    </div>
  );
}

export default Certificate;