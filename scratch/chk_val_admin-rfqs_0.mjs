
import { initializeApp } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-app.js";
import { getAuth,onAuthStateChanged,signOut } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-auth.js";
import { getFirestore,collection,addDoc,getDocs,updateDoc,deleteDoc,doc,serverTimestamp } 
from "https://www.gstatic.com/firebasejs/10.7.1/firebase-firestore.js";

const ADMIN_EMAILS=["admin@apdglobaltrade.com","ashishchaturvedi@ymail.com"];

const app=initializeApp({
  apiKey:"AIzaSyABA-KRY6bY7K2QZwLhQ2piHjQVLLceiGs",
  authDomain:"apd-globaltrade-prod.firebaseapp.com",
  projectId:"apd-globaltrade-prod"
});

const auth=getAuth(app);
const db=getFirestore(app);
const rfqsDiv=document.getElementById("rfqs");

onAuthStateChanged(auth,user=>{
  const uEmail = (user?.email || "").toLowerCase().trim();
  if(!user || !ADMIN_EMAILS.includes(uEmail)){
    location.href="/supplier-login.html";
    return;
  }
  loadRFQs();
});

window.postRFQ=async()=>{
  await addDoc(collection(db,"rfqs"),{
    product:product.value,
    quantity:quantity.value,
    country:country.value,
    buyerName:buyerName.value,
    email:email.value,
    phone:phone.value,
    status:"live",
    createdAt:serverTimestamp()
  });
  product.value=quantity.value=country.value=buyerName.value=email.value=phone.value="";
  loadRFQs();
};

async function loadRFQs(){
  rfqsDiv.innerHTML="";
  const snap=await getDocs(collection(db,"rfqs"));

  if(snap.empty){
    rfqsDiv.innerHTML="<p>No RFQs yet</p>";
    return;
  }

  snap.forEach(d=>{
    const r=d.data();
    rfqsDiv.innerHTML+=`
      <div class="rfq">
        <b>${r.product}</b> (${r.country})<br>
        ${r.quantity}<br>
        <span class="small">Buyer: ${r.buyerName||"-"}</span><br>
        <span class="status">Status: ${r.status||"live"}</span><br>

        <button class="edit" onclick="editRFQ('${d.id}')">Edit</button>
        <button class="live" onclick="setStatus('${d.id}','live')">Live</button>
        <button class="draft" onclick="setStatus('${d.id}','draft')">Draft</button>
        <button class="hide" onclick="setStatus('${d.id}','hidden')">Hide</button>
        <button class="del" onclick="del('${d.id}')">Delete</button>
      </div>
    `;
  });
}

window.setStatus=async(id,status)=>{
  await updateDoc(doc(db,"rfqs",id),{status});
  loadRFQs();
};

window.del=async(id)=>{
  if(confirm("Delete this RFQ?")){
    await deleteDoc(doc(db,"rfqs",id));
    loadRFQs();
  }
};

window.editRFQ=async(id)=>{
  const p=prompt("Product name");
  if(!p) return;
  await updateDoc(doc(db,"rfqs",id),{product:p});
  loadRFQs();
};

logout.onclick=async()=>{
  await signOut(auth);
  location.href="/supplier-login.html";
};
