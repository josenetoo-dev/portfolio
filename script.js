'use strict';
const button=document.querySelector('.menu-toggle');
const nav=document.querySelector('.nav');
const mq=window.matchMedia('(max-width: 700px)');
if(button&&nav){document.documentElement.classList.add('nav-enhanced');const close=()=>{nav.classList.remove('open');button.setAttribute('aria-expanded','false');button.setAttribute('aria-label','Abrir menu')};const sync=()=>{button.hidden=!mq.matches;close()};sync();button.addEventListener('click',()=>{const open=button.getAttribute('aria-expanded')!=='true';nav.classList.toggle('open',open);button.setAttribute('aria-expanded',String(open));button.setAttribute('aria-label',open?'Fechar menu':'Abrir menu')});nav.addEventListener('click',e=>{if(e.target.closest('a'))close()});document.addEventListener('keydown',e=>{if(e.key==='Escape')close()});if(mq.addEventListener)mq.addEventListener('change',sync);else mq.addListener(sync)}
const year=document.querySelector('#year');if(year)year.textContent=new Date().getFullYear();
