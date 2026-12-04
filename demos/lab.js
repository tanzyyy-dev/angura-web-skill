"use strict";
const gate=document.getElementById("gate");
gate.addEventListener("submit",(event)=>{
  event.preventDefault();
  const correct=document.getElementById("word").value.trim()==="moon09";
  document.getElementById("gate-result").textContent=correct?"到達確認：T09-OK":"合言葉が違います。";
});
const bytes=new TextEncoder().encode("夜の資料庫 T12-OK");
const display=document.getElementById("encoding-result");
function decode(label){try{display.textContent=new TextDecoder(label).decode(bytes);}catch{display.textContent="このブラウザは指定の文字コードに対応していません。";}}
document.getElementById("wrong-encoding").addEventListener("click",()=>decode("shift_jis"));
document.getElementById("right-encoding").addEventListener("click",()=>decode("utf-8"));
decode("shift_jis");
