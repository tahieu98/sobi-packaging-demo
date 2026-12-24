const thumbs=document.querySelectorAll('[data-gallery-thumb]');
const photo=document.querySelector('#photo');
thumbs.forEach(button=>button.addEventListener('click',()=>{
 const image=button.querySelector('img');
 photo.src=image.src;
 photo.alt=image.alt;
 thumbs.forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
}));
