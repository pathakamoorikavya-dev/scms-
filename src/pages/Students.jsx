function Students() {
  return (
    <div className="container mt-5">

      <div className="card shadow p-4">

        <h2>Student Management</h2>

        <hr />

        <button className="btn btn-primary mb-3">
          Add Student
        </button>

        <table className="table table-bordered">
          <thead>
            <tr>
              <th>ID</th>
              <th>Name</th>
              <th>Email</th>
              <th>Action</th>
            </tr>
          </thead>

          <tbody>
            <tr>
              <td>1</td>
              <td>Kavya</td>
              <td>kavya@gmail.com</td>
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

export default Students;