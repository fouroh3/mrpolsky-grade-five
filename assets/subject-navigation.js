'use strict';
// Ordinary navigation links inside accessible, mutually exclusive disclosures.
(()=>{
 const groups=[...document.querySelectorAll('.subject-nav')];
 const fine=matchMedia('(hover:hover) and (pointer:fine)');
 function close(group,focus=false){clearTimeout(group.closeTimer);group.querySelector('button').setAttribute('aria-expanded','false');group.querySelector('.subject-nav-panel').hidden=true;group.dataset.openedBy='';if(focus)group.querySelector('button').focus();}
 function open(group,mode){groups.filter(g=>g!==group).forEach(g=>close(g));clearTimeout(group.closeTimer);group.querySelector('button').setAttribute('aria-expanded','true');group.querySelector('.subject-nav-panel').hidden=false;group.dataset.openedBy=mode;}
 groups.forEach(group=>{
  const button=group.querySelector('button'),panel=group.querySelector('.subject-nav-panel');
  button.addEventListener('click',()=>{const expanded=button.getAttribute('aria-expanded')==='true';if(expanded&&group.dataset.openedBy!=='hover')close(group);else open(group,'click');});
  group.addEventListener('mouseenter',()=>{if(fine.matches){clearTimeout(group.openTimer);group.openTimer=setTimeout(()=>open(group,'hover'),110);}});
  group.addEventListener('mouseleave',()=>{clearTimeout(group.openTimer);if(group.dataset.openedBy==='hover')group.closeTimer=setTimeout(()=>{if(!group.contains(document.activeElement))close(group);},180);});
  group.addEventListener('focusout',e=>{if(!group.contains(e.relatedTarget))close(group);});
  button.addEventListener('keydown',e=>{if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();open(group,'keyboard');const links=[...panel.querySelectorAll('a')];(e.key==='ArrowDown'?links[0]:links.at(-1)).focus();}});
  group.addEventListener('keydown',e=>{
   if(e.key==='Escape'){e.preventDefault();e.stopPropagation();close(group,true);return;}
   if(e.target===button)return;
   const links=[...panel.querySelectorAll('a')],i=links.indexOf(document.activeElement);
   if(i<0)return;
   if(['ArrowDown','ArrowUp','Home','End'].includes(e.key)){e.preventDefault();const n=e.key==='Home'?0:e.key==='End'?links.length-1:(i+(e.key==='ArrowDown'?1:-1)+links.length)%links.length;links[n].focus();}
  });
  panel.addEventListener('click',e=>{if(e.target.closest('a'))close(group);});
 });
 document.addEventListener('pointerdown',e=>{groups.forEach(g=>{if(!g.contains(e.target))close(g);});});
 document.addEventListener('keydown',e=>{if(e.key==='Escape')groups.forEach(g=>close(g));});
 window.addEventListener('resize',()=>groups.forEach(g=>close(g)));
})();
