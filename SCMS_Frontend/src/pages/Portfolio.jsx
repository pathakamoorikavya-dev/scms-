function Portfolio(){

return(

<div className="container mt-5">

<div className="card shadow p-4">

<h2>AI Portfolio Builder 💼</h2>

<textarea
className="form-control"
placeholder="Enter prompt to create portfolio"
/>


<button className="btn btn-primary mt-3">
Generate Portfolio
</button>


<h4 className="mt-4">
My Projects
</h4>

<ul>
<li>SCMS Project</li>
<li>Smart Agriculture System</li>
<li>QR Verification System</li>
</ul>


</div>

</div>

)

}

export default Portfolio;