const motionCss=document.createElement('link');motionCss.rel='stylesheet';motionCss.href='/static/css/animations.css';document.head.append(motionCss);
const signatureCss=document.createElement('link');signatureCss.rel='stylesheet';signatureCss.href='/static/css/signature.css';document.head.append(signatureCss);
document.querySelector('.theme')?.addEventListener('click',()=>document.body.classList.toggle('dark'));
const topButton=document.querySelector('.to-top'),header=document.querySelector('header');window.addEventListener('scroll',()=>{topButton.classList.toggle('visible',scrollY>500);header.classList.toggle('scrolled',scrollY>20)});topButton?.addEventListener('click',()=>scrollTo({top:0,behavior:'smooth'}));
document.querySelectorAll('.reveal').forEach(card=>new IntersectionObserver(entries=>entries.forEach(entry=>entry.isIntersecting&&entry.target.classList.add('in-view')),{threshold:.15}).observe(card));
document.querySelectorAll('.button').forEach(button=>button.addEventListener('pointermove',event=>{const box=button.getBoundingClientRect();button.style.setProperty('--x',`${event.clientX-box.left}px`);button.style.setProperty('--y',`${event.clientY-box.top}px`)}));
document.querySelectorAll('.contact-form,.newsletter').forEach(form=>form.addEventListener('submit',event=>{event.preventDefault();alert('Gracias. Hemos recibido tu mensaje.')}));
