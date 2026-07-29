const studentForm=document.getElementById("studentForm");
const studentTable=document.getElementById("studentTable");

studentForm.addEventListener("submit",function(e){

e.preventDefault();

const name=document.getElementById("name").value;

const roll=document.getElementById("roll").value;

const email=document.getElementById("email").value;

const dept=document.getElementById("dept").value;

const row=`
<tr>

<td>${name}</td>

<td>${roll}</td>

<td>${email}</td>

<td>${dept}</td>

</tr>
`;

studentTable.innerHTML+=row;

studentForm.reset();

});

const grievanceForm=document.getElementById("grievanceForm");

const grievanceList=document.getElementById("grievanceList");

grievanceForm.addEventListener("submit",function(e){

e.preventDefault();

const name=document.getElementById("gname").value;

const roll=document.getElementById("groll").value;

const subject=document.getElementById("subject").value;

const message=document.getElementById("message").value;

const card=document.createElement("div");

card.className="card";

card.innerHTML=`

<h3>${subject}</h3>

<p><b>Name:</b> ${name}</p>

<p><b>Roll:</b> ${roll}</p>

<p>${message}</p>

<p><b>Status:</b> Pending</p>

`;

grievanceList.appendChild(card);

grievanceForm.reset();

});
