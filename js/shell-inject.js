window.__shellParts=window.__shellParts||{};
window.__shellInject=function(id){
  var ph=document.querySelector('[data-shell="'+id+'"]');
  if(!ph||!window.__shellParts[id])return;
  var tmp=document.createElement('div');
  tmp.innerHTML=window.__shellParts[id];
  var nodes=[];
  while(tmp.firstChild){nodes.push(tmp.firstChild);ph.parentNode.insertBefore(tmp.firstChild,ph);}
  ph.parentNode.removeChild(ph);
  nodes.forEach(function(n){
    if(n.nodeType!==1)return;
    var scripts=n.tagName==='SCRIPT'?[n]:Array.prototype.slice.call(n.querySelectorAll('script'));
    scripts.forEach(function(old){
      var s=document.createElement('script');
      for(var i=0;i<old.attributes.length;i++)s.setAttribute(old.attributes[i].name,old.attributes[i].value);
      s.textContent=old.textContent;
      old.parentNode.replaceChild(s,old);
    });
  });
};
