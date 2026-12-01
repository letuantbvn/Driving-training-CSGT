/* Offline glossary, independent of report navigation and simulation state. */
(()=>{"use strict";
const data=window.CSGTGlossary||[];
const groups=[["all","Tất cả"],["de","Bộ đề"],["nguon","Nguồn tài liệu"],["luat","Pháp luật"],["cd","Chuyên đề"],["video","Video & tình huống"],["viettat","Chữ viết tắt"],["vidu","Ví dụ tra cứu"]];
const groupName=Object.fromEntries(groups);
const norm=s=>String(s||"").normalize("NFD").replace(/[\u0300-\u036f]/g,"").replace(/[đĐ]/g,"d").toLowerCase().trim().replace(/\s+/g," ");
const compact=s=>norm(s).replace(/\s+/g,"");
const indexed=data.map(e=>({...e,search:norm([e.code,e.title,e.detail,e.where,e.source,...e.aliases].join(" "))}));
const dialog=document.createElement("dialog");dialog.id="glossaryDialog";dialog.className="glossary-dialog";dialog.setAttribute("aria-labelledby","glossaryTitle");
dialog.innerHTML='<div class="gl-head"><div><div class="gl-eyebrow">THƯ VIỆN THAM CHIẾU / GIÁO ÁN 02 BUỔI</div><h2 id="glossaryTitle">Tra cứu ký hiệu</h2><p>Giải nghĩa mã câu hỏi, tài liệu, pháp luật và video.</p></div><button type="button" class="gl-close" aria-label="Đóng tra cứu">×</button></div><div class="gl-tools"><label for="glQuery">Nhập mã hoặc cụm nguồn</label><div class="gl-search"><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 5 5"/></svg><input id="glQuery" type="search" autocomplete="off" placeholder="A01, V01, điểm mù, K tr.2,5; T2/T3; V01"><button type="button" id="glClear" hidden>Xóa</button></div><div class="gl-samples" aria-label="Gợi ý tra cứu"></div><div class="gl-tabs" role="group" aria-label="Lọc nhóm ký hiệu"></div></div><div class="gl-body"><div class="gl-summary"><span id="glCount" aria-live="polite"></span><button id="glCopyAll" type="button" class="gl-link">Sao chép kết quả</button></div><div id="glDecoded" hidden></div><div id="glResults" class="gl-results"></div></div><div class="gl-footer"><span>Quy ước nội bộ · Theo tài liệu 06 · Không chứa đáp án hoặc liên kết hồ sơ riêng tư.</span><span id="glStatus" role="status"></span></div>';
document.body.append(dialog);
const $=id=>document.getElementById(id),input=$("glQuery"),results=$("glResults"),decoded=$("glDecoded"),tabs=dialog.querySelector(".gl-tabs"),samples=dialog.querySelector(".gl-samples");
let group="all",last=[],lastParts=[],opener=null;
const el=(tag,cls,txt)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(txt!==undefined)n.textContent=txt;return n};
const button=(txt,cls,fn)=>{const b=el("button",cls,txt);b.type="button";b.addEventListener("click",fn);return b};
function setGroup(g){group=g;for(const b of tabs.children)b.setAttribute("aria-pressed",String(b.dataset.group===g));render()}
for(const [id,label] of groups){const b=button(label,"gl-tab",()=>setGroup(id));b.dataset.group=id;tabs.append(b)}
for(const value of ["A01","V04","L1 Điều 9","K tr.2,5; T2/T3; V01"]){samples.append(button(value,"gl-chip",()=>{input.value=value;setGroup("all");input.focus()}))}
function partsOf(s){
 const text=norm(s);if(!text)return [];
 const re=/(?<![a-z0-9])(?:[abcr]\d{2}|[tln]\d|cd[1-5]|i\.[1-5]|[vm]\d{2}|stt\s*\d+|k)(?![a-z0-9])/gi;
 const hits=[...text.matchAll(re)].map(m=>compact(m[0]));
 if(!hits.length)return [];
 const valid=hits.filter(h=>indexed.some(e=>compact(e.code)===h||e.aliases.some(a=>compact(a)===h)));
 // A bare code is exact search, not a compound citation.
 if(valid.length===1&&compact(text)===valid[0])return [];
 if(!valid.length)return [];
 // Only decode if the text looks like a citation rather than arbitrary prose.
 if(!/^(?:[abcr]\d{2}|[tln]\d|cd[1-5]|i\.[1-5]|[vm]\d{2}|stt\s*\d+|k)(?:\b|(?=\s|;|\/|$))/i.test(text))return [];
 let remainder=text.replace(re," ").replace(/\btr\.?\s*\d+(?:\s*[,–\-]\s*\d+)*/g," ").replace(/\bdieu\s*\d+(?:\s*\(\d+\))?/g," ").replace(/[;\/,.:–\-\s]/g,"");
 if(remainder)return [];
 return [...new Set(valid)].flatMap(h=>indexed.filter(e=>compact(e.code)===h||e.aliases.some(a=>compact(a)===h))).filter((e,i,a)=>a.findIndex(x=>x.code===e.code)===i);
}
function info(e){return [e.code+" — "+e.title,e.detail,e.where?"Vị trí: "+e.where:"",e.source?"Nguồn câu hỏi: "+e.source:""].filter(Boolean).join("\n")}
async function copy(txt){try{if(navigator.clipboard&&window.isSecureContext){await navigator.clipboard.writeText(txt)}else throw Error("fallback")}catch(_){const t=el("textarea","gl-copy-buffer");t.value=txt;dialog.append(t);t.select();try{if(!document.execCommand("copy"))throw Error("copy failed")}catch(err){$("glStatus").textContent="Không sao chép được; hãy chọn văn bản trực tiếp.";t.remove();return}t.remove()}$("glStatus").textContent="Đã sao chép."}
function card(e){const a=el("article","gl-card"),top=el("div","gl-card-top");top.append(el("span","gl-code",e.code),el("span","gl-type",groupName[e.group]));a.append(top,el("h3","gl-card-title",e.title));if(e.detail)a.append(el("p","gl-detail",e.detail));if(e.where)a.append(el("p","gl-location","Vị trí: "+e.where));if(e.source){const b=button(e.source,"gl-source",()=>{input.value=e.source;setGroup("all");input.focus()});b.title="Giải mã nguồn của câu hỏi";const wrap=el("div","gl-source-wrap");wrap.append(el("span","gl-source-label","Nguồn tham chiếu"),b);a.append(wrap)}a.append(button("Sao chép","gl-link gl-card-copy",()=>copy(info(e))));return a}
function render(){
 const q=norm(input.value),cq=compact(q),pool=indexed.filter(e=>group==="all"||e.group===group);
 const exact=q?pool.filter(e=>compact(e.code)===cq||e.aliases.some(a=>compact(a)===cq)):[];
 lastParts=q&&group==="all"?partsOf(q):[];
 const keyword=q?pool.filter(e=>q.split(" ").every(w=>e.search.includes(w))):pool;
 // Prefer exact codes; otherwise show constituent codes for compound references.
 last=exact.some(e=>e.group!=="vidu")?exact:lastParts.length?[...exact,...lastParts]:exact.length?exact:keyword;
 last=[...new Map(last.map(e=>[e.code,e])).values()];
 decoded.replaceChildren();decoded.hidden=!lastParts.length;
 if(lastParts.length){const text=el("p","gl-decoded-text","Đã nhận diện "+lastParts.length+" mã trong cụm nguồn. Số sau “tr.” là trang; số sau “Điều” là điều luật.");decoded.append(text);const pages=q.match(/tr\.?\s*\d+(?:\s*[,–\-]\s*\d+)*/g),laws=q.match(/dieu\s*\d+(?:\s*\(\d+\))?/g);if(pages||laws)decoded.append(el("p","gl-decoded-extra",[pages&&"Trang: "+pages.join("; "),laws&&"Điều luật: "+laws.map(x=>x.replace("dieu","Điều")).join("; ")].filter(Boolean).join(" · ")))}
 results.replaceChildren();$("glCount").textContent=last.length+" kết quả"+(!q?" · "+data.length+" mục tra cứu":"");$("glClear").hidden=!input.value;$("glCopyAll").disabled=!last.length;$("glStatus").textContent="";
 if(!last.length){results.append(el("div","gl-empty","Không tìm thấy mã phù hợp. Thử A01, V01, T4, CD2 hoặc từ khóa không dấu."));return}
 for(const e of last)results.append(card(e));
}
input.addEventListener("input",render);$("glClear").onclick=()=>{input.value="";setGroup("all");input.focus()};
$("glCopyAll").onclick=()=>copy(last.map(info).join("\n\n"));
function open(e){if(dialog.open)return;opener=e||document.querySelector(".glossary-top");document.body.classList.remove("nav-open");document.getElementById("menuToggle")?.setAttribute("aria-expanded","false");document.getElementById("searchPanel").hidden=true;dialog.showModal();setGroup("all");input.focus()}
document.querySelectorAll(".glossary-open").forEach(b=>b.addEventListener("click",()=>open(b)));
dialog.querySelector(".gl-close").onclick=()=>dialog.close();
dialog.addEventListener("click",e=>{if(e.target===dialog){const r=dialog.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)dialog.close()}});
dialog.addEventListener("close",()=>{if(opener&&opener.getClientRects().length)opener.focus();else document.querySelector(".glossary-top")?.focus()});
document.addEventListener("keydown",e=>{if((e.ctrlKey||e.metaKey)&&e.shiftKey&&e.key.toLowerCase()==="k"){e.preventDefault();e.stopImmediatePropagation();open()}},true);
setGroup("all");
})();
