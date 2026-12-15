const API="/api";
export async function getJSON(path){const r=await fetch(`${API}${path}`);if(!r.ok)throw new Error(`Request failed (${r.status})`);return r.json();}
export async function postJSON(path,body){const r=await fetch(`${API}${path}`,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(body)});const d=await r.json();if(!r.ok)throw new Error(d.error||JSON.stringify(d));return d;}
