/* Local phone in the header: closest Google profile number by visitor location.
   Built by build/local_phone.py from data/tx.json. Leaves the header alone when the
   page already shows a local number, or when the visitor is outside MAX miles. */
(function(){
var MAIN="8665182999",MAX=60,P=[[33.121,-97.183,"9402918144"],[32.702,-97.1355,"8176970553"],[30.4633,-97.793,"5128868604"],[32.844,-97.143,"8178596699"],[33.079,-97.566,"8178596699"],[33.3183,-96.7879,"9728469683"],[32.8898,-97.1489,"8178597116"],[32.0954,-96.4689,"9034209161"],[32.777,-96.797,"2143025442"],[33.1996,-97.1226,"9402040142"],[32.837,-97.082,"9403295166"],[32.912,-97.2719,"8176178826"],[33.151,-96.824,"4697079424"],[33.626,-97.1336,"9402362599"],[30.6219,-97.6709,"7372576722"],[32.434,-97.7886,"8177753212"],[32.936,-97.0733,"8175629262"],[32.3306,-96.1455,"4304445359"],[32.8334,-96.792,"4697153316"],[32.8235,-97.1706,"8178138846"],[32.814,-96.9489,"9729475677"],[32.9354,-97.2212,"8179693372"],[32.0832,-96.3689,"9032075569"],[32.8604,-96.9347,"9729475677"],[33.2482,-96.6394,"4696533656"],[32.9796,-97.1956,"8175876007"],[33.0184,-96.794,"4697079424"],[33.2362,-96.8011,"9728469683"],[30.5141,-97.689,"5126413922"],[33.6567,-96.6003,"9032268817"],[32.9412,-97.1342,"8179619004"],[30.5705,-97.4092,"7372606887"],[32.3513,-95.3011,"9035013899"],[32.0954,-96.4689,"9035056553"],[31.5242,-97.2113,"2542325744"],[32.4109,-96.8712,"4699728287"],[32.7315,-97.7884,"8177749493"],[30.2315,-95.6877,"2818643309"],[30.213,-95.7426,"2818643309"],[30.0951,-95.6197,"2818643309"],[30.1726,-95.5098,"2818643309"],[30.0622,-95.384,"2818643309"],[30.3287,-95.4846,"2818643309"],[30.3931,-95.6941,"2818643309"],[30.4342,-95.4842,"2818643309"],[30.1886,-95.7035,"2818643309"],[30.1418,-95.7001,"2818643309"],[30.028,-95.844,"2818643309"],[30.0724,-95.9316,"2818643309"],[30.0829,-95.9771,"2818643309"],[30.184,-95.4557,"2818643309"],[30.157,-95.4421,"2818643309"]];
var links=[].slice.call(document.querySelectorAll('.topbar a[href^="tel:"],.site-header a[href^="tel:"]'));
function dg(s){return String(s||"").replace(/\D/g,"").slice(-10)}
if(!links.length||links.some(function(a){return dg(a.getAttribute("href"))!==MAIN}))return;
function f(d){return "("+d.slice(0,3)+") "+d.slice(3,6)+"-"+d.slice(6)}
function mi(a,b,c,d){var r=Math.PI/180,x=Math.sin((c-a)*r/2),y=Math.sin((d-b)*r/2);
  return 7917.6*Math.asin(Math.sqrt(x*x+Math.cos(a*r)*Math.cos(c*r)*y*y))}
function pick(g){
  if(!g||(g.country&&g.country!=="US")||typeof g.lat!=="number"||typeof g.lng!=="number")return null;
  var best=null,bd=1e9;
  for(var i=0;i<P.length;i++){var d=mi(g.lat,g.lng,P[i][0],P[i][1]);if(d<bd){bd=d;best=P[i][2]}}
  return bd<=MAX?best:null}
function apply(ph){
  var old=f(MAIN),nu=f(ph);
  links.forEach(function(a){
    a.setAttribute("href","tel:+1"+ph);
    var w=document.createTreeWalker(a,NodeFilter.SHOW_TEXT,null),n;
    while((n=w.nextNode())){if(n.nodeValue.indexOf(old)>-1)n.nodeValue=n.nodeValue.replace(old,nu)}
  });
  document.documentElement.setAttribute("data-local-phone",ph)}
function go(g){var ph=pick(g);if(ph&&ph!==MAIN)apply(ph)}
var K="lib-geo-v1",c=null;
try{c=JSON.parse(sessionStorage.getItem(K)||"null")}catch(e){}
if(c){go(c);return}
if(!window.fetch)return;
fetch("/api/geo",{credentials:"same-origin"}).then(function(r){return r.ok?r.json():null}).then(function(g){
  if(!g)return;try{sessionStorage.setItem(K,JSON.stringify(g))}catch(e){}go(g)}).catch(function(){});
})();
