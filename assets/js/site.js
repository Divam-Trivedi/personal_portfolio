(function(){
  // scrollspy (home only)
  var links=[].slice.call(document.querySelectorAll('.rail a[data-sec]'));
  var secs=links.map(function(a){return document.getElementById(a.dataset.sec)}).filter(Boolean);
  if(secs.length>3){
    var on=function(){var c=0;secs.forEach(function(s,i){if(s.getBoundingClientRect().top<160)c=i});
      links.forEach(function(a){a.classList.toggle('on',secs[c]&&a.dataset.sec===secs[c].id)})};
    addEventListener('scroll',on,{passive:true});on();
  }
  // project filter
  var fb=document.querySelectorAll('.filters button');
  fb.forEach(function(b){b.addEventListener('click',function(){
    fb.forEach(function(x){x.setAttribute('aria-pressed',x===b)});
    var t=b.dataset.t;document.querySelectorAll('.li[data-tags]').forEach(function(r){r.hidden=!(t==='all'||r.dataset.tags.split(' ').indexOf(t)>-1)});
  })});
  // feedback form (Formspree, no identifying fields)
  var f=document.getElementById('fb');
  if(f)f.addEventListener('submit',function(e){e.preventDefault();var b=f.querySelector('button');b.disabled=true;
    fetch(f.action,{method:'POST',body:new FormData(f),headers:{Accept:'application/json'}}).then(function(r){
      f.innerHTML=r.ok?'<p class="ok">Thank you, that was sent anonymously.</p>':'<p class="ok">Could not send. Please email me instead.</p>';
    }).catch(function(){b.disabled=false});
  });
  // creative: new random order on every load
  document.querySelectorAll('.masonry,.poems').forEach(function(c){
    var k=[].slice.call(c.children);for(var i=k.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=k[i];k[i]=k[j];k[j]=t}
    k.forEach(function(n){c.appendChild(n)});
  });
  // creative tabs
  var tabs=document.querySelectorAll('.toggle button');
  tabs.forEach(function(t){t.addEventListener('click',function(){tabs.forEach(function(x){x.setAttribute('aria-selected',x===t);document.getElementById(x.dataset.p).hidden=x!==t});history.replaceState(null,'','#'+t.dataset.p)})});
  if(tabs.length&&location.hash==='#words')tabs[1].click();
  // hero arm (2-link IK, follows cursor)
  var svg=document.getElementById('arm');
  if(svg){
    var q=function(s){return svg.querySelector(s)},B=[200,236],L1=104,L2=88,tx=290,ty=110,mx=null,tm;
    var set=function(x,y){var dx=x-B[0],dy=y-B[1],d=Math.min(Math.max(Math.hypot(dx,dy),30),L1+L2-1),a=Math.atan2(dy,dx),
      c=(L1*L1+d*d-L2*L2)/(2*L1*d),A=a-Math.acos(Math.max(-1,Math.min(1,c))),
      ex=B[0]+L1*Math.cos(A),ey=B[1]+L1*Math.sin(A),hx=B[0]+d*Math.cos(a),hy=B[1]+d*Math.sin(a),r=Math.atan2(hy-ey,hx-ex);
      q('#l1').setAttribute('d','M'+B[0]+' '+B[1]+'L'+ex+' '+ey);q('#l2').setAttribute('d','M'+ex+' '+ey+'L'+hx+' '+hy);
      q('#g').setAttribute('d','M'+(hx+9*Math.cos(r-1.2))+' '+(hy+9*Math.sin(r-1.2))+'L'+hx+' '+hy+'L'+(hx+9*Math.cos(r+1.2))+' '+(hy+9*Math.sin(r+1.2)));
      [[B[0],B[1],'#j0'],[ex,ey,'#j1'],[hx,hy,'#j2']].forEach(function(j){q(j[2]).setAttribute('cx',j[0]);q(j[2]).setAttribute('cy',j[1])});
      q('#tg').setAttribute('transform','translate('+x+' '+y+')')};
    if(matchMedia('(prefers-reduced-motion:reduce)').matches){set(290,110);q('#tg').remove();return}
    addEventListener('mousemove',function(e){var r=svg.getBoundingClientRect(),k=400/r.width;mx=[(e.clientX-r.left)*k,(e.clientY-r.top)*k];clearTimeout(tm);tm=setTimeout(function(){mx=null},2500)});
    (function f(t){if(mx){tx+=(mx[0]-tx)*.15;ty+=(mx[1]-ty)*.15}else{tx+=(200+95*Math.cos(t/1400)-tx)*.05;ty+=(120+45*Math.sin(t/900)-ty)*.05}set(tx,ty);requestAnimationFrame(f)})(0);
  }
})();
