
document.getElementById("consultaForm").addEventListener("submit",async function(e){
e.preventDefault()
const form=new FormData(this)
const r=await fetch("/consultar",{method:"POST",body:form})
const data=await r.json()
document.getElementById("resultado").innerText=JSON.stringify(data,null,2)
})
