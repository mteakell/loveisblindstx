/* Local phone in the header: closest Google profile number by visitor location.
   Built by build/local_phone.py from data/tx.json. Leaves the header alone when the
   page already shows a local number, or when the visitor is outside MAX miles. */
(function(){
var MAIN="8665182999",MAX=60,NEAR=15,P=[[32.9346,-97.2292,"8179693372","Keller"],[33.1273,-97.2656,"8175876007","Northlake"],[32.7357,-97.1081,"8176970553","Arlington"],[32.7255,-97.3449,"8176178826","Fort Worth"],[32.941,-97.0942,"6824521181","Grapevine"],[32.8898,-97.1489,"8178597116","Colleyville"],[33.1995,-97.1228,"9402040142","Denton"],[32.4427,-97.7871,"8177753212","Granbury"],[32.759,-97.7971,"8177749493","Weatherford"],[32.8235,-97.1706,"8178138846","Hurst"],[33.6248,-97.1428,"9402362599","Gainesville"],[32.8606,-96.9349,"9729475677","Irving"],[33.0183,-96.7939,"4697079424","Plano"],[33.6573,-96.6,"9032268817","Sherman"],[33.3194,-96.7876,"9728469683","Celina"],[32.8335,-96.7919,"4697153316","Highland Park"],[31.5262,-97.201,"2542325744","Waco"],[30.4497,-97.792,"5128868604","Austin"],[32.3905,-96.8486,"4699728287","Waxahachie"],[30.5714,-97.4092,"7372606887","Taylor"],[30.5083,-97.6789,"5126413922","Round Rock"],[30.6596,-97.6946,"7372576722","Georgetown"],[32.3349,-96.1386,"4304445359","Gun Barrel City"],[32.1307,-96.228,"9032075569","Kerens"],[30.2094,-95.7508,"2818643309","Magnolia"]],C=[[33.121,-97.183,"Argyle, TX"],[32.702,-97.1355,"Arlington, TX"],[30.4633,-97.793,"Austin, TX"],[32.844,-97.143,"Bedford, TX"],[33.079,-97.566,"Boyd, TX"],[33.3183,-96.7879,"Celina, TX"],[32.8898,-97.1489,"Colleyville, TX"],[32.955,-97.015,"Coppell, TX"],[32.0954,-96.4689,"Corsicana, TX"],[32.777,-96.797,"Dallas, TX"],[33.1996,-97.1226,"Denton, TX"],[32.837,-97.082,"Euless, TX"],[33.015,-97.097,"Flower Mound, TX"],[32.912,-97.2719,"Fort Worth, TX"],[33.151,-96.824,"Frisco, TX"],[33.626,-97.1336,"Gainesville, TX"],[30.6219,-97.6709,"Georgetown, TX"],[32.434,-97.7886,"Granbury, TX"],[32.746,-96.9978,"Grand Prairie, TX"],[32.936,-97.0733,"Grapevine, TX"],[32.3306,-96.1455,"Gun Barrel City, TX"],[32.7996,-97.2692,"Haltom City, TX"],[32.8334,-96.792,"Highland Park, TX"],[32.8235,-97.1706,"Hurst, TX"],[32.814,-96.9489,"Irving, TX"],[33.0849,-97.2961,"Justin, TX"],[32.9354,-97.2212,"Keller, TX"],[32.0832,-96.3689,"Kerens, TX"],[32.8604,-96.9347,"Las Colinas, TX"],[33.0462,-96.9942,"Lewisville, TX"],[33.2482,-96.6394,"McKinney, TX"],[32.9796,-97.1956,"North Richland Hills, TX"],[33.1243,-97.1656,"Northlake, TX"],[33.1537,-97.6839,"Paradise, TX"],[33.0184,-96.794,"Plano, TX"],[33.2362,-96.8011,"Prosper, TX"],[32.816,-97.2281,"Richland Hills, TX"],[33.004,-97.2256,"Roanoke, TX"],[30.5141,-97.689,"Round Rock, TX"],[33.6567,-96.6003,"Sherman, TX"],[32.9412,-97.1342,"Southlake, TX"],[30.5705,-97.4092,"Taylor, TX"],[33.0001,-97.1836,"Trophy Club, TX"],[32.3513,-95.3011,"Tyler, TX"],[32.0954,-96.4689,"Corsicana, TX"],[31.5242,-97.2113,"Waco, TX"],[32.4109,-96.8712,"Waxahachie, TX"],[32.7315,-97.7884,"Weatherford, TX"],[32.9912,-97.1953,"Westlake, TX"],[30.2315,-95.6877,"North Houston, TX"],[30.213,-95.7426,"Magnolia, TX"],[30.0951,-95.6197,"Tomball, TX"],[30.1726,-95.5098,"The Woodlands, TX"],[30.0622,-95.384,"Spring, TX"],[30.3287,-95.4846,"Conroe, TX"],[30.3931,-95.6941,"Montgomery, TX"],[30.4342,-95.4842,"Willis, TX"],[30.1886,-95.7035,"Pinehurst, TX"],[30.1418,-95.7001,"Stagecoach, TX"],[30.028,-95.844,"Hockley, TX"],[30.0724,-95.9316,"Waller, TX"],[30.0829,-95.9771,"Prairie View, TX"],[30.184,-95.4557,"Shenandoah, TX"],[30.157,-95.4421,"Oak Ridge North, TX"],[32.9744,-97.3483,"Haslet, TX"],[32.8601,-97.3639,"Saginaw, TX"],[32.8579,-97.2547,"Watauga, TX"],[32.5635,-97.142,"Mansfield, TX"],[32.6468,-97.2258,"Kennedale, TX"],[32.5421,-97.3208,"Burleson, TX"],[32.5784,-97.3586,"Crowley, TX"],[32.6732,-97.4606,"Benbrook, TX"],[32.8976,-97.5438,"Azle, TX"],[32.698,-97.604,"Aledo, TX"],[33.154,-97.0647,"Corinth, TX"],[33.0918,-97.0467,"Highland Village, TX"],[32.9515,-96.9034,"Carrollton, TX"],[32.9601,-96.83,"Addison, TX"],[32.9482,-96.7297,"Richardson, TX"],[32.8551,-96.7919,"University Park, TX"],[33.1032,-96.6706,"Allen, TX"],[33.1578,-96.6318,"Fairview, TX"],[33.0843,-96.5767,"Lucas, TX"],[33.089,-96.8864,"The Colony, TX"],[33.1626,-96.9375,"Little Elm, TX"],[33.3497,-96.5547,"Anna, TX"],[33.2862,-96.5722,"Melissa, TX"],[33.1801,-96.498,"Princeton, TX"],[33.422,-96.5765,"Van Alstyne, TX"],[33.7557,-96.5367,"Denison, TX"],[32.9126,-96.6389,"Garland, TX"],[32.8923,-96.4067,"Rockwall, TX"],[33.0152,-96.5388,"Wylie, TX"],[33.0151,-96.613,"Murphy, TX"],[32.9762,-96.5953,"Sachse, TX"],[32.9029,-96.5639,"Rowlett, TX"],[30.5217,-97.8278,"Cedar Park, TX"],[30.5736,-97.8567,"Leander, TX"],[30.6649,-97.9225,"Liberty Hill, TX"],[30.4394,-97.62,"Pflugerville, TX"],[30.5428,-97.5469,"Hutto, TX"],[31.4623,-97.1957,"Hewitt, TX"],[31.5059,-97.2051,"Woodway, TX"],[32.4824,-96.9944,"Midlothian, TX"],[32.5144,-96.8067,"Red Oak, TX"],[32.3293,-96.6253,"Ennis, TX"],[32.3665,-96.1008,"Mabank, TX"],[32.3209,-96.2134,"Seven Points, TX"]];
try{var st=document.createElement("style");st.textContent=".topbar .tb-right{line-height:1.3}.tb-city{display:block;font-size:11px;font-weight:600;opacity:.8;letter-spacing:.01em}.nav-phone .ph-stack{display:inline-flex;flex-direction:column;line-height:1.15}.topbar .ph-loc{font-weight:700}.nav-phone .ph-loc{display:none}.nav-phone .ph-city{font-size:11px;font-weight:600;color:var(--ink-muted,#67737C)}@media (min-width:881px){.tb-city{display:none}}@media (max-width:880px){.topbar .tb-right{text-align:center}.nav-phone .ph-city{display:none}}";document.head.appendChild(st)}catch(e){}
var links=[].slice.call(document.querySelectorAll('.topbar a[href^="tel:"],.site-header a[href^="tel:"]'));
function dg(s){return String(s||"").replace(/\D/g,"").slice(-10)}
if(!links.length||links.some(function(a){return dg(a.getAttribute("href"))!==MAIN}))return;
function f(d){return "("+d.slice(0,3)+") "+d.slice(3,6)+"-"+d.slice(6)}
function mi(a,b,c,d){var r=Math.PI/180,x=Math.sin((c-a)*r/2),y=Math.sin((d-b)*r/2);
  return 7917.6*Math.asin(Math.sqrt(x*x+Math.cos(a*r)*Math.cos(c*r)*y*y))}
function pick(g){
  if(!g||(g.country&&g.country!=="US")||typeof g.lat!=="number"||typeof g.lng!=="number")return null;
  var best=null,bd=1e9;
  for(var i=0;i<P.length;i++){var d=mi(g.lat,g.lng,P[i][0],P[i][1]);if(d<bd){bd=d;best=P[i]}}
  if(!best||bd>MAX)return null;
  var lab=null,ld=1e9;
  for(var j=0;j<C.length;j++){var e=mi(g.lat,g.lng,C[j][0],C[j][1]);if(e<ld){ld=e;lab=C[j][2]}}
  if(ld>NEAR||lab===best[3]+", TX")lab=null;
  return [best[2],lab,best[3]]}
function label(city){
  var tb=document.querySelector(".topbar .tb-right"),np=document.querySelector(".nav-phone .ph-text");
  if(tb&&!tb.querySelector(".tb-city")){var a=document.createElement("span");a.className="tb-city";a.textContent="Serving "+city;tb.appendChild(a)}
  if(np&&!np.parentNode.classList.contains("ph-stack")){var w=document.createElement("span");w.className="ph-stack";
    np.parentNode.insertBefore(w,np);w.appendChild(np);var b=document.createElement("span");b.className="ph-city";b.textContent="Serving "+city;w.appendChild(b)}}
function loc(name){
  links.forEach(function(a){if(a.querySelector(".ph-loc"))return;
    var s=document.createElement("span");s.className="ph-loc";s.textContent=name+" ";
    var t=a.querySelector(".ph-text")||a;var w=document.createTreeWalker(t,NodeFilter.SHOW_TEXT,null),n;
    while((n=w.nextNode())){if(/\(\d{3}\)/.test(n.nodeValue)){n.parentNode.insertBefore(s,n);break}}})}
function apply(ph){
  var old=f(MAIN),nu=f(ph);
  links.forEach(function(a){
    a.setAttribute("href","tel:+1"+ph);
    var w=document.createTreeWalker(a,NodeFilter.SHOW_TEXT,null),n;
    while((n=w.nextNode())){if(n.nodeValue.indexOf(old)>-1)n.nodeValue=n.nodeValue.replace(old,nu)}
  });
  document.documentElement.setAttribute("data-local-phone",ph)}
function go(g){var r=pick(g);if(r&&r[0]&&r[0]!==MAIN){apply(r[0]);loc(r[2]);if(r[1])label(r[1])}}
var K="lib-geo-v2",c=null;
try{c=JSON.parse(sessionStorage.getItem(K)||"null")}catch(e){}
if(c){go(c);return}
if(!window.fetch)return;
fetch("/api/geo",{credentials:"same-origin"}).then(function(r){return r.ok?r.json():null}).then(function(g){
  if(!g)return;try{sessionStorage.setItem(K,JSON.stringify(g))}catch(e){}go(g)}).catch(function(){});
})();
