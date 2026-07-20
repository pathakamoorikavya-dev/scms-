function Organizations() {
  return (
    <div className="container mt-5">

      <div className="card shadow p-4">

        <h2>Organization Management</h2>

        <hr />

        <button className="btn btn-primary mb-3">
          Add Organization
        </button>


        <table className="table table-bordered">

          <thead>
            <tr>
              <th>ID</th>
              <th>Organization Name</th>
              <th>Email</th>
              <th>Action</th>
            </tr>
          </thead>


          <tbody>

            <tr>
              <td>1</td>
              <td>ABC Company</td>
              <td>abc@gmail.com</td>
              <td>
                <button className="btn btn-danger">
                  Delete
                </button>
              </td>
            </tr>

          </tbody>

        </table>


      </div>

    </div>
  );
}

export default Organizations;