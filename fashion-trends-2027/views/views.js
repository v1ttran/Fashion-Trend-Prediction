/* ---- fashion weeks ---- */
const W=D.weeks,BASE=(()=>{const keep=w;w={...START};const l=ranked();w=keep;return l})(),RANK=Object.fromEntries(BASE.map(d=>[d.id,d.rank]));
const nm=i=>D.trends[i].name,pct=x=>x.toFixed(1)+"%",byB=Object.fromEntries(W.brands.map(b=>[b.name,b]));
let city="Copenhagen",ms="Skirts",ba="Chanel",bb="Dior";
const best=b=>b.items.filter(x=>x.s==="SS27"&&x.t!=null).map(x=>x.t).sort((a,c)=>RANK[a]-RANK[c]);
const drawCity=()=>{const c=W.cities.find(x=>x.name===city),bs=W.brands.filter(b=>b.city===city);
 put("cities",W.cities.map(x=>`<button data-id="${x.name}" aria-pressed="${x.name===city}">${fig({id:x.look})}<b>${x.name}</b></button>`).join(""));
 $("city").innerHTML=`<div><h2>${esc(c.name)}</h2><p class="say" style="margin:18px 0">${esc(c.line)}</p><p>${esc(c.detail)}</p></div><div><dl><dd class="num">${c.looks.toLocaleString("en-US")}</dd><dt>looks counted</dt><dd class="num">${c.designers}</dd><dt>designers</dt></dl><p style="margin-top:22px">${esc(c.dates)}, 2026. Brands compared here: ${bs.map(b=>esc(b.name)).join(", ")}.</p></div>`};
const drawBars=()=>{const r=[...W.measures[ms]].sort((a,b)=>b[1]-a[1]),mx=Math.max(...Object.values(W.measures).flat().map(x=>Math.max(x[1],x[1]-(x[2]??0))));
 for(const b of $("ms").children)b.setAttribute("aria-pressed",b.textContent===ms);
 const gone=W.cities.filter(c=>!r.some(x=>x[0]===c.name));
 $("bars").innerHTML=r.map(([c,s,d],i)=>`<div class="cmp${i?"":" top"}"><span>${c}</span><div class="t"><i style="width:${s/mx*100}%"></i>${d==null?"":`<u style="left:${(s-d)/mx*100}%"></u>`}</div><span class="num big2">${pct(s)}</span><span class="num" style="color:var(--soft)">${d==null?"no change data":(d>0?"up ":"down ")+Math.abs(d).toFixed(1)+" pts"}</span></div>`).join("")+gone.map(c=>`<p class="note">${c.name}: no figure published for this one.</p>`).join("")};
const drawSide=(id,b,o)=>{const has=new Set(o.items.map(x=>x.t).filter(x=>x!=null)),t=best(b),n=new Set(t.filter(i=>RANK[i]<=10)).size;
 const li=s=>{const v=b.items.filter(x=>x.s===s).sort((x,y)=>(RANK[x.t]??99)-(RANK[y.t]??99));return v.length?`<ul class="rows">${v.map(x=>`<li>${x.t==null?"":`<b class="${has.has(x.t)?"both":""}">${esc(nm(x.t))}</b> `}<small>${esc(x.n)}. <a href="${esc(x.u)}">${esc(x.p)}</a></small></li>`).join("")}</ul>`:`<p class="note" style="margin-top:8px">Not covered in the reports used here.</p>`};
 $(id).innerHTML=`<div class="wall">${fig({id:t[0]})}</div><p class="say">${esc(b.city)}</p><p style="margin-top:8px">${n} of the site's top 10 trends seen in spring 2027.</p><h3>Spring/Summer 2027</h3>${li("SS27")}<h3>Fall/Winter 2026</h3>${li("FW26")}`};
const drawVs=()=>{$("ba").value=ba;$("bb").value=bb;drawSide("ca",byB[ba],byB[bb]);drawSide("cb",byB[bb],byB[ba])};
const bars1=(rows)=>{const mx=rows[0][1];return rows.map(([b,v],i)=>`<div class="cmp${i?"":" top"}" style="grid-template-columns:9em minmax(0,1fr) 3.6em"><span>${esc(b)}</span><div class="t" style="grid-column:auto;grid-row:auto"><i style="width:${v/mx*100}%"></i></div><span class="num big2">$${v}M</span></div>`).join("")};
$("ms").innerHTML=Object.keys(W.measures).map(m=>`<button>${m}</button>`).join("");
$("seas").innerHTML=Object.entries(W.seasons).map(([m,r])=>`<div><h3>${m}</h3>${r.map(([c,a,b])=>`<div class="pair"><span><span>${c}</span><span class="num">${pct(a)} to ${pct(b)}</span></span><i style="width:${a/57*100}%"></i><i style="width:${b/57*100}%"></i></div>`).join("")}</div>`).join("");
const opts=W.cities.map(c=>`<optgroup label="${c.name}">${W.brands.filter(b=>b.city===c.name).map(b=>`<option>${esc(b.name)}</option>`).join("")}</optgroup>`).join("");$("ba").innerHTML=$("bb").innerHTML=opts;
const PRE=[["Chanel","Dior"],["Prada","Gucci"],["Calvin Klein","Tommy Hilfiger"],["Burberry","Erdem"],["The Garment","Stine Goya"],["Saint Laurent","Miu Miu"]];
$("pre").innerHTML=PRE.map(p=>`<button class="pill">${p.join(" vs ")}</button>`).join("");
$("mny").innerHTML=bars1(W.media.ny);$("mall").innerHTML=bars1(W.media.all);
$("dir").innerHTML=W.cities.map(c=>`<div class="grp"><h3>${c.name}</h3><ul>${W.brands.filter(b=>b.city===c.name).map(b=>`<li><button data-b="${esc(b.name)}"><b>${esc(b.name)}</b><span>${[...new Set(best(b))].map(i=>esc(nm(i))).join(", ")}</span></button></li>`).join("")}</ul></div>`).join("");
$("wsrc").innerHTML=W.sources.map(s=>`<li><a href="${esc(s.u)}">${esc(s.p)}</a><span>${esc(s.t)}${s.partial?" (read as an excerpt)":""}</span></li>`).join("");
$("cities").onclick=e=>{const b=e.target.closest("button");if(b){city=b.dataset.id;drawCity()}};
$("ms").onclick=e=>{const b=e.target.closest("button");if(b){ms=b.textContent;drawBars()}};
$("ba").onchange=e=>{ba=e.target.value;drawVs()};$("bb").onchange=e=>{bb=e.target.value;drawVs()};
$("pre").onclick=e=>{const i=[...$("pre").children].indexOf(e.target.closest("button"));if(i>=0){[ba,bb]=PRE[i];drawVs()}};
$("dir").onclick=e=>{const b=e.target.closest("button");if(!b)return;if(b.dataset.b===bb)bb=ba;ba=b.dataset.b;drawVs();$("versus").scrollIntoView()};
drawCity();drawBars();drawVs();

/* ---- the math ---- */
const TONE={runway:"var(--ink)",forecast:"var(--pink)",search:"var(--soft)",history:"light-dark(#f9bfc3,#94495a)"};
$("mt").innerHTML=BASE.map(d=>`<option value="${d.id}">${esc(d.name)}</option>`).join("");
$("chk").textContent=D.check.toFixed(2);
const cells=(names,v)=>names.map((n,i)=>`<div class="${v[i]===1?"full":v[i]?"half":""}"><span>${esc(n)}</span><b class="num">${v[i]}</b></div>`).join("");
const f3=x=>String(+x.toFixed(3)),sumOf=v=>v.reduce((a,b)=>a+b,0);
const med=v=>{const s=[...v].sort((a,b)=>a-b),h=s.length>>1;return s.length%2?s[h]:(s[h-1]+s[h])/2};
function drawMath(){const d=BASE.find(x=>x.id===+$("mt").value),P=d.parts,g=d.sig,[tn,tm]=D.topSearch;
 $("mfig").innerHTML=fig(d);$("msc").textContent=r0(d.score);
 $("m1").innerHTML=cells(D.cols.runway,P.runway);
 $("m2").innerHTML=`( ${P.runway.join(" + ")} ) ÷ 6<br>= ${f3(sumOf(P.runway))} ÷ 6 = <b>${f3(g.runway)}</b>`;
 $("m3").innerHTML=cells(D.cols.forecast,P.forecast);$("m3e").innerHTML=`Highest mark = <b>${g.forecast}</b>`;
 if(d.terms.length){const v=d.terms.map(t=>t[1]),m=med(v);$("m4").innerHTML=`Growth figures: ${v.map(x=>x+"%").join(", ")}<br>Middle value: ${m}%<br>ln(1 + ${f3(m/100)}) = ${f3(Math.log1p(m/100))}<br>Largest of all trends (${esc(tn)}): ln(1 + ${f3(tm/100)}) = ${f3(Math.log1p(tm/100))}<br>${f3(Math.log1p(m/100))} ÷ ${f3(Math.log1p(tm/100))} = <b>${f3(g.search)}</b>`}
 else $("m4").innerHTML=`No published search term for this trend, so search = <b>0</b>`;
 $("m5").innerHTML=cells(D.cols.history,P.history);$("m5e").innerHTML=`${f3(sumOf(P.history))} ÷ 4 = <b>${f3(g.history)}</b>`;
 $("m6").innerHTML=KEYS.map(k=>`<i style="--c:${TONE[k]};width:${g[k]*D.weights[k]*100}%"></i>`).join("");
 $("m6l").innerHTML=KEYS.map(k=>`<li style="--c:${TONE[k]}"><span>${NAME[k][0]}</span><span class="num">100 × ${D.weights[k].toFixed(2)} × ${f3(g[k])}</span><span class="num">${(100*g[k]*D.weights[k]).toFixed(1)}</span></li>`).join("")+`<li style="--c:transparent"><b style="font-weight:600">Total</b><span></span><b class="num" style="font-weight:600">${d.score.toFixed(1)}</b></li>`;
 const mx=Math.max(...d.spread);$("m7").innerHTML=d.spread.map((s,i)=>`<i class="${i+1>=d.low&&i+1<=d.high?"in80":""}" style="height:${s/mx*100}%" title="Rank ${i+1}: ${s}% of reruns"></i>`).join("");
 const say=d.low===d.high?`rank ${d.low}`:`ranks ${d.low} to ${d.high}`;$("m7").setAttribute("aria-label",`Rank spread for ${d.name}: mostly ${say}`);
 $("m7n").textContent=`Taller bars are ranks this trend landed on more often. The pink stretch, ${say}, runs from the 10th to the 90th percentile of the reruns.`}
$("mt").onchange=drawMath;drawMath();
