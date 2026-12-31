export function predict(model,pixels){
 if(!Array.isArray(pixels)||pixels.length!==64||pixels.some(v=>typeof v!=="number"||!Number.isFinite(v)||v<0||v>16))throw new Error("Use exactly 64 numeric pixel values between 0 and 16.");
 if(pixels.every(v=>v===0))throw new Error("Add a digit or load a held-out example.");
 const scores=model.coefficients.map((row,i)=>row.reduce((sum,w,j)=>sum+w*pixels[j],model.intercepts[i]));
 const max=Math.max(...scores), ex=scores.map(s=>Math.exp(s-max)), total=ex.reduce((a,b)=>a+b,0);
 const ranking=ex.map((p,i)=>({label:model.classes[i],probability:p/total})).sort((a,b)=>b.probability-a.probability);
 return {label:ranking[0].label,confidence:ranking[0].probability,ranking};
}
