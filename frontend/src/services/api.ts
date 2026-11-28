import type{Context,Language,Result}from'../types';
async function post(path:string,body:unknown):Promise<Result>{const response=await fetch(path,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body),signal:AbortSignal.timeout(15000)});if(!response.ok)throw new Error('Request failed. Check the backend and your inputs.');return response.json();}
export const compare=(context:Context)=>post('/api/compare',{context});
export const ask=(text:string,language:Language,context:Context)=>post('/api/assistant',{text,language,context});