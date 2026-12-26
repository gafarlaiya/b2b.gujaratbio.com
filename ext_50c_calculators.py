# Calculators for buyers (importers, brand owners / OEM, dealers, exporters, large growers).
# Loaded from ext_50_resources.py with exec(), after the formulation guides and before the auto-published guides.
# Rules: every number on the page is the user's own input or plain arithmetic; no prices, no doses, no promises.

HUMIC_CALC_HTML = '''<div class="calc" id="hcalc" data-wa="''' + WA + '''">
<noscript><p class="note-box">This calculator needs JavaScript. The working is written out under "How the calculator works" below, so you can do it on paper.</p></noscript>
<div class="calc-top">
 <div class="field"><label for="hc-cur">Currency</label><select id="hc-cur"><option value="₹">₹ Indian rupee</option><option value="US$">US$</option><option value="€">€ Euro</option><option value="AED">AED</option><option value="">Other</option></select></div>
 <div class="field"><label for="hc-basis">Compare on</label><select id="hc-basis"><option value="hf">Humic + fulvic acid together</option><option value="h">Humic acid only</option></select></div>
</div>
<div class="calc-prods" id="hc-prods"></div>
<h3 class="calc-h">Result</h3>
<div class="tbl-wrap"><table class="grades data calc-out" id="hc-out"><thead></thead><tbody></tbody></table></div>
<p class="calc-verdict" id="hc-verdict" aria-live="polite"></p>
<h3 class="calc-h">Plan an order or a season</h3>
<div class="calc-top">
 <div class="field"><label for="hc-mode">Work it out by</label><select id="hc-mode"><option value="area">Area (farm or a dealer's market)</option><option value="qty">Kilos of humic I need (for a batch or a container)</option></select></div>
 <div class="field hc-area"><label for="hc-ar">Area</label><input id="hc-ar" type="number" min="0" step="any" inputmode="decimal" value="10"></div>
 <div class="field hc-area"><label for="hc-au">Unit</label><select id="hc-au"><option value="1">Acre</option><option value="2.4711">Hectare</option></select></div>
 <div class="field hc-area"><label for="hc-rate">Humic you plan per acre, each application (kg)</label><input id="hc-rate" type="number" min="0" step="any" inputmode="decimal" placeholder="from your own plan"></div>
 <div class="field hc-area"><label for="hc-apps">Applications in the season</label><input id="hc-apps" type="number" min="1" step="1" inputmode="numeric" value="1"></div>
 <div class="field hc-qty" hidden><label for="hc-need">Humic you need in total (kg)</label><input id="hc-need" type="number" min="0" step="any" inputmode="decimal" placeholder="for example, for one batch"></div>
</div>
<div class="tbl-wrap"><table class="grades data calc-out" id="hc-plan"><thead></thead><tbody></tbody></table></div>
<p class="calc-small">"Humic" here means what you chose under "Compare on". The planned kilos per acre are your own figure or your agronomist's; this page does not give a dose.</p>
<div class="btn-row"><button type="button" class="btn btn-primary" id="hc-share">Copy a link to this comparison</button><a class="btn btn-wa" id="hc-wa" href="#">Ask us to quote the same grade</a></div>
<p class="calc-small" id="hc-msg" aria-live="polite"></p>
</div>
<script>
(function(){
var root=document.getElementById("hcalc");if(!root)return;
var L=["A","B","C"],DEF=[{n:"",f:"s",p:"25",h:"98",fu:"0"},{n:"",f:"l",p:"20",h:"12.5",fu:"0"},{n:"",f:"s",p:"",h:"",fu:""}];
var F=[["n","Name (supplier or grade)","text"],["f","Form","sel"],["p","Pack size","num"],["pr","Price per pack","num"],["oc","Other costs per pack: freight, duty, tax (optional)","num"],
["h","Humic acid on the label (%)","num"],["fu","Fulvic acid on the label (%)","num"],["b","Liquid label is","bas"],["d","Liquid density (kg per litre, from the spec sheet)","num"],
["k","Potassium as K2O (%, from the test report, optional)","num"],["na","Sodium as Na (%, from the test report, optional)","num"]];
var box=document.getElementById("hc-prods"),h="";
L.forEach(function(x,i){h+='<fieldset class="calc-prod"><legend>Product '+x+'</legend>';
F.forEach(function(f){var id="hc-"+f[0]+i,cls=(f[0]=="b"||f[0]=="d")?' class="field hc-liq"':' class="field"';h+='<div'+cls+'><label for="'+id+'">'+f[1]+(f[0]=="p"?' <span class="hc-u" data-i="'+i+'">(kg)</span>':'')+'</label>';
if(f[2]=="sel")h+='<select id="'+id+'"><option value="s">Powder, flakes or granules (kg)</option><option value="l">Liquid (litres)</option></select>';
else if(f[2]=="bas")h+='<select id="'+id+'"><option value="w">% by weight (w/w)</option><option value="v">% weight by volume (w/v)</option></select>';
else h+='<input id="'+id+'" type="'+(f[2]=="num"?'number" min="0" step="any" inputmode="decimal':'text" maxlength="40')+'"'+(f[0]=="d"?' placeholder="1.0 if not known"':'')+'>';
h+='</div>';});h+='</fieldset>';});
box.innerHTML=h;
function $(id){return document.getElementById(id)}
function v(id){var e=$(id);return e?e.value:""}
function n(id){var x=parseFloat(String(v(id)).replace(",","."));return isFinite(x)&&x>=0?x:null}
var q=new URLSearchParams(location.search);
L.forEach(function(x,i){F.forEach(function(f){var e=$("hc-"+f[0]+i),k=f[0]+i;if(q.has(k))e.value=q.get(k);else if(DEF[i][f[0]]!==undefined)e.value=DEF[i][f[0]];});});
["cur","basis","mode","ar","au","rate","apps","need"].forEach(function(k){if(q.has(k))$("hc-"+k).value=q.get(k);});
function fmt(x,d){if(x===null||!isFinite(x))return "–";return x.toLocaleString(v("hc-cur")=="₹"?"en-IN":"en-US",{minimumFractionDigits:d,maximumFractionDigits:d})}
function money(x){var c=v("hc-cur");return x===null||!isFinite(x)?"–":(c?c+" ":"")+fmt(x,x<100?2:0)}
function prod(i){var f=v("hc-f"+i),p=n("hc-p"+i),pr=n("hc-pr"+i),oc=n("hc-oc"+i)||0,hu=n("hc-h"+i),fu=n("hc-fu"+i)||0,b=v("hc-b"+i),d=n("hc-d"+i),k=n("hc-k"+i),na=n("hc-na"+i);
 var basis=v("hc-basis"),pct=hu===null?null:(basis=="hf"?hu+fu:hu),dens=(f=="l")?(d||1):1,used1=(f=="l"&&!d);
 var mass=p===null?null:p*dens;                         // kg of product in one pack
 var act=(p===null||pct===null)?null:(f=="l"&&b=="v"?p*pct/100:mass*pct/100); // kg of humic in one pack
 var cost=pr===null?null:pr+oc;
 return {name:v("hc-n"+i)||("Product "+L[i]),f:f,p:p,unit:f=="l"?"L":"kg",cost:cost,pct:pct,act:act,mass:mass,used1:used1,
  perUnit:(cost!==null&&p)?cost/p:null,perAct:(cost!==null&&act)?cost/act:null,
  k:(k!==null&&mass!==null)?mass*k/100:null,na:(na!==null&&mass!==null)?mass*na/100:null,on:(p!==null&&pct!==null&&pct>0)};}
function calc(){
 var P=[0,1,2].map(prod).filter(function(x){return x.on});
 L.forEach(function(x,i){var liq=v("hc-f"+i)=="l";root.querySelectorAll('.calc-prod')[i].querySelectorAll('.hc-liq').forEach(function(e){e.hidden=!liq});root.querySelector('.hc-u[data-i="'+i+'"]').textContent=liq?"(litres)":"(kg)";});
 var lab=v("hc-basis")=="hf"?"humic + fulvic":"humic acid";
 var out=$("hc-out");out.tHead.innerHTML="<tr><th></th>"+P.map(function(x){return "<th>"+esc(x.name)+"</th>"}).join("")+"</tr>";
 var rows=[["Cost per pack, with other costs",function(x){return money(x.cost)}],["Price per kg or litre of product",function(x){return x.perUnit===null?"–":money(x.perUnit)+" per "+x.unit}],
 ["Kilos of "+lab+" in one pack",function(x){return fmt(x.act,2)+" kg"+(x.used1?" *":"")}],["<strong>Cost per kg of "+lab+"</strong>",function(x){return "<strong>"+money(x.perAct)+"</strong>"}],
 ["Potassium (K2O) in one pack",function(x){return x.k===null?"not entered":fmt(x.k,2)+" kg"}],["Sodium (Na) in one pack",function(x){return x.na===null?"not entered":fmt(x.na,2)+" kg"}]];
 out.tBodies[0].innerHTML=P.length?rows.map(function(r){return "<tr><td>"+r[0]+"</td>"+P.map(function(x){return '<td data-label="'+esc(x.name)+'">'+r[1](x)+"</td>"}).join("")+"</tr>"}).join(""):'<tr><td>Enter a pack size and a humic percentage for at least one product.</td></tr>';
 var priced=P.filter(function(x){return x.perAct!==null}).sort(function(a,b){return a.perAct-b.perAct}),t="";
 if(priced.length>=2){var lo=priced[0],hi=priced[priced.length-1];t=esc(lo.name)+" costs the least per kg of "+lab+" on these label figures: "+money(lo.perAct)+", against "+money(hi.perAct)+" for "+esc(hi.name)+" ("+fmt((1-lo.perAct/hi.perAct)*100,0)+"% less). This holds only if both labels were tested by the same method.";}
 else if(priced.length==1)t="Enter the price of a second product to compare.";else t="Enter the price per pack to see the cost per kg of "+lab+".";
 if(P.some(function(x){return x.used1}))t+=" * Density not entered, so 1.0 kg per litre was used.";
 $("hc-verdict").innerHTML=t;
 var mode=v("hc-mode");root.querySelectorAll(".hc-area").forEach(function(e){e.hidden=mode!="area"});root.querySelectorAll(".hc-qty").forEach(function(e){e.hidden=mode!="qty"});
 var acres=(n("hc-ar")||0)*(parseFloat(v("hc-au"))||1),need=mode=="area"?(n("hc-rate")===null?null:n("hc-rate")*acres*(n("hc-apps")||1)):n("hc-need");
 var pl=$("hc-plan");pl.tHead.innerHTML="<tr><th></th>"+P.map(function(x){return "<th>"+esc(x.name)+"</th>"}).join("")+"</tr>";
 if(need===null||!need||!P.length){pl.tBodies[0].innerHTML='<tr><td>'+(mode=="area"?"Enter the humic you plan per acre to see packs, cost and the sodium that goes with it.":"Enter the kilos of humic you need.")+'</td></tr>';}
 else{var r2=[["Product needed",function(x){return x.act?fmt(need/x.act*x.p,1)+" "+x.unit:"–"}],["Packs to order",function(x){return x.act?fmt(Math.ceil(need/x.act),0)+" × "+fmt(x.p,0)+" "+x.unit:"–"}],
 ["Cost of those packs",function(x){return x.act&&x.cost!==null?money(Math.ceil(need/x.act)*x.cost):"–"}]];
 if(mode=="area"&&acres>0){r2.push(["Cost per acre for the season",function(x){return x.perAct!==null?money(need*x.perAct/acres):"–"}]);
 r2.push(["Sodium added per acre for the season",function(x){return x.na===null||!x.act?"not entered":fmt(need/x.act*x.na/acres,2)+" kg"}]);
 r2.push(["Potassium (K2O) added per acre for the season",function(x){return x.k===null||!x.act?"not entered":fmt(need/x.act*x.k/acres,2)+" kg"}]);}
 pl.tBodies[0].innerHTML=r2.map(function(r){return "<tr><td>"+r[0]+"</td>"+P.map(function(x){return '<td data-label="'+esc(x.name)+'">'+r[1](x)+"</td>"}).join("")+"</tr>"}).join("");}
 var g=P[0],m="Hello Gujarat Bio Organics, I compared humic products on your price calculator. Please quote";
 if(g)m+=" "+(g.f=="l"?"liquid":"powder/granules")+" with "+fmt(g.pct,1)+"% "+lab+", in "+fmt(g.p,0)+" "+g.unit+" packs";
 if(need)m+=", about "+fmt(need,0)+" kg of "+lab+" in total";
 $("hc-wa").href="https://wa.me/"+root.getAttribute("data-wa")+"?text="+encodeURIComponent(m+".");}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
root.addEventListener("input",calc);root.addEventListener("change",calc);calc();
$("hc-share").addEventListener("click",function(){var s=new URLSearchParams();
 L.forEach(function(x,i){F.forEach(function(f){var e=v("hc-"+f[0]+i);if(e!=="")s.set(f[0]+i,e)})});
 ["cur","basis","mode","ar","au","rate","apps","need"].forEach(function(k){var e=v("hc-"+k);if(e!=="")s.set(k,e)});
 var u=location.origin+location.pathname+"?"+s.toString()+"#calculator";
 function ok(){$("hc-msg").textContent="Link copied. Anyone who opens it sees the same figures."}
 if(navigator.clipboard)navigator.clipboard.writeText(u).then(ok,function(){$("hc-msg").textContent=u});else $("hc-msg").textContent=u;});
})();
</script>'''

_hum = [(n, f) for c, n, f in GRADES if c == "humic"]
_hum_links = ", ".join(f'<a href="/products/{slug(n + " " + f)}">{esc(n)} {f.lower()}</a>' for n, f in _hum)

art("humic-acid-price-calculator",
 "Humic acid price calculator: compare quotes by the cost per kg of real humic",
 "Humic Acid Price Calculator: Cost per kg of Real Humic | GBO",
 "Compare humic acid, potassium humate and liquid humic quotes by cost per kg of actual humic and fulvic acid, with packs, cost per acre and sodium added.",
 "The fair way to compare humic acid prices is the cost per kilo of humic acid you actually receive, not the price per bag or litre. Divide the price of a pack by the kilos of humic in it. The calculator below does this for up to three quotes, liquids included, and shows the sodium and potassium each one carries.",
 [("calculator", "Humic acid price calculator", '<p>Enter up to three products from your quotes or labels. Products A and B start with a 98% powder and a 12.5% liquid only to show how it works; type over every figure. Leave a box empty if you do not have the number.</p>' + HUMIC_CALC_HTML),
  ("why", "Why the price per bag or litre misleads",
   "<p>Two humic products can carry very different amounts of humic acid in each kilo. A liquid labelled 12.5% holds 0.125 kg of humic acid in every kilo. A powder labelled 98% would hold 0.98 kg, about 7.8 times as much. So the powder is the cheaper source of humic unless its price per kilo is more than about 7.8 times the liquid's. That is simple arithmetic on the label, and it is exactly what the calculator does.</p>"
   "<p>The same rule works between two liquids, two powders or two granules. A 1.5% granule and a 51% granule are different products for different jobs, but per kilo of humic the gap is about 34 times. Broadcasting convenience, freight and handling are real costs too, which is why the calculator has a box for other costs per pack.</p>"),
  ("method", "Compare only figures measured the same way",
   "<p>The calculator trusts the label, so the result is only as good as the label. A humic percentage can describe humic acid, humic plus fulvic together, or simply how much of the powder dissolves. Different test methods can also give very different numbers for the same sample. In one published comparison, across eight samples, a colour-based method overestimated humic acid by 120% against a classical gravimetric procedure.</p>"
   "<p>Before you rank quotes, ask each supplier which method they used and on what basis. Two standard methods are the ISO 19822:2018 procedure, which covers dry and liquid fertilizer materials, and the method published in the Journal of AOAC International in 2014, which weighs humic and fulvic acids on an ash-free basis. If one quote uses a colour test and another a gravimetric one, the calculator cannot make them comparable. Our guide on <a href=\"/resources/98-percent-humic-acid-label-meaning\">what a 98% humic acid claim can mean</a> explains this in detail.</p>"),
  ("sodium", "Why the sodium and potassium boxes matter",
   "<p>Raw humic material does not dissolve in water. It is made soluble with an alkali, and that alkali stays in the product. Potassium hydroxide gives potassium humate, which brings potassium, a crop nutrient. Caustic soda gives sodium humate, which brings sodium. The two look alike in the bag, and sodium humate usually costs less to make, so a low price per kilo of humic can come with sodium the soil does not need.</p>"
   "<p>Enter the potassium (K2O) and sodium (Na) figures from each supplier's test report. The calculator then shows how much of each goes on per acre over the season at the rate you plan. The FCO Schedule VI humic specifications describe the ingredient as potassium humate, which matters for any brand that resells. See <a href=\"/resources/potassium-humate-vs-humic-acid\">potassium humate vs humic acid</a> and <a href=\"/resources/sodium-humate-fco-risk-for-biostimulant-brands\">the sodium humate risk for brand owners</a>. This is a plain summary, not legal advice; check with your state agriculture department.</p>"),
  ("liquids", "Liquids: by weight, by volume and density",
   "<p>A liquid label can give the percentage by weight (w/w) or as weight by volume (w/v). The FCO humic specifications are written as per cent by weight. With w/w, a litre holds the density in kilos times the percentage. With w/v, the percentage is grams per 100 mL, so one litre of a 12.5% w/v liquid holds 125 g of humic whatever its density.</p>"
   "<p>Ask the supplier for the density (specific gravity) on the specification sheet and enter it. If you leave it empty, the calculator uses 1.0 kg per litre, the density of water, and marks the result with a star.</p>"),
  ("ask", "What to ask for with every humic quote",
   ul(["The exact grade name and the FCO Schedule VI entry it is sold under",
       "Humic acid and fulvic acid as two separate figures, and on what basis (as is, dry or ash-free)",
       "The test method, such as ISO 19822:2018, and the name and date of the lab report",
       "Potassium (K2O) and sodium (Na) content",
       "pH, and the share that does not dissolve in water",
       "For liquids: w/w or w/v, and the density",
       "Pack size, lead time and, for export, the Incoterm (FOB or CIF) and port"], "checks")
   + '<p>Our <a href="/resources/biostimulant-label-and-documents-checklist">label and documents checklist</a> and <a href="/resources/choosing-a-biostimulant-manufacturer-checklist">manufacturer checklist</a> cover the rest.</p>'),
  ("who", "How different buyers use it",
   table(["You are", "What to enter", "What to read"], [
     ["Importer", "The CIF price per pack, plus duty, local freight and tax under other costs", "Landed cost per kg of humic, and packs for one container's worth of humic"],
     ["Brand owner or OEM buyer", "Each raw material or ready product you are offered", "Cost per kg of active, for costing a formulation or a private-label pack"],
     ["Dealer or distributor", "The two or three stocks you are offered, with freight to your shop", "Which stock gives the most humic for the money, and packs for your area's season"],
     ["Exporter", "Your own grade against what the buyer quotes from elsewhere", "Where you stand per kg of humic, so the talk is about content, not bag price"],
     ["Large grower or farm manager", "The products in your area and the rate your agronomist plans", "Cost per acre for the season and the sodium each product adds"]])
   + '<p>Importing from India? See <a href="/resources/how-to-import-biostimulants-from-india">how to import biostimulants from India</a> and our <a href="/export">export page</a>.</p>'),
  ("gbo", "Our humic grades, and how to get a quote",
   f"<p>We make eight humic grades: {_hum_links}. Our humic is potassium-based and extracted in-house at our own plant at GIDC Shihor, Bhavnagar, by a mild process without harsh chemicals, very high pH or heat. The plant makes 100 KL of liquids and 2,500 t of solid products a month, and we have worked with farmers since 2006 under Gujarat NOCs for 36 Schedule VI biostimulant grades.</p>"
   f"<p>{PRICE_A} Each quote comes with a specification sheet and a test report you can enter straight into the calculator above. See all grades on our <a href=\"/humic-acid-manufacturer-india\">humic acid manufacturer page</a>.</p>")],
 [("What is the price of humic acid per kg in India?", "It depends on the grade, the form, the pack and the quantity, so a single figure means little. Compare quotes by the cost per kilo of humic acid in each product: price per pack divided by the kilos of humic it holds. Our calculator does this for you."),
  ("Is 98% humic acid powder cheaper than liquid humic acid?", "Per kilo of humic it often is, because a 98% powder carries about 7.8 times the humic of a 12.5% liquid. Enter both prices to check, and confirm both labels were measured by the same test method."),
  ("How do I compare liquid and powder humic acid?", "Turn both into kilos of humic per pack. For a powder, multiply the pack weight by the percentage. For a liquid labelled by weight, multiply litres by density and by the percentage. Then divide each pack's price by its kilos of humic."),
  ("What is the price of potassium humate?", "Like humic acid, it varies with grade, pack and quantity. Compare offers by the cost per kilo of humic, and check the test report for potassium and sodium so you know you are buying potassium humate and not sodium humate."),
  ("Why does sodium matter when I compare humic acid prices?", "Sodium humate is made with caustic soda and adds sodium to the soil with every application. A low price per kilo of humic can hide that. Enter the sodium figure from the test report to see how much goes on per acre."),
  ("Does this calculator tell me how much humic acid to apply?", "No. It multiplies the rate you or your agronomist plan by your area. Follow the product label for the dose.")],
 [("/resources/98-percent-humic-acid-label-meaning", "What a 98% humic acid claim can mean", ""), ("/resources/potassium-humate-vs-humic-acid", "Potassium humate vs humic acid", ""),
  ("/resources/sodium-humate-fco-risk-for-biostimulant-brands", "Sodium humate and FCO risk", ""), ("/humic-acid-manufacturer-india", "Our humic grades", "")],
 "humic acid price", ["humic acid price per kg", "potassium humate price", "humic acid liquid price", "fulvic acid price", "humic acid price calculator", "humic acid price comparison"],
 aud="Importers, brand owners, OEM buyers, dealers, exporters, large growers", updated="26 December 2026", date="2026-12-26",
 author="Gafar Laiya and the Gujarat Bio Organics R&amp;D team",
 sources=[("ISO 19822:2018, Fertilizers and soil conditioners: determination of humic and hydrophobic fulvic acids concentrations in fertilizer materials", "https://www.iso.org/standard/66271.html"),
          ("A new standardized method for quantification of humic and fulvic acids in humic ores and commercial products, J AOAC Int 97(3), 2014", "https://pubmed.ncbi.nlm.nih.gov/25051616/"),
          ("Lamar and Talbot (2009), Critical comparison of humic acid test methods, Communications in Soil Science and Plant Analysis 40(15)", "https://agris.fao.org/search/en/records/65dfd3bd7c7033e84bef1256")])
