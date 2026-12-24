/* Shared Motaalem Smart header: edit the central files once to update all connected GitHub Pages. */
customElements.define('motaalem-global-header',class extends HTMLElement{
 async connectedCallback(){
  if(this.shadowRoot)return;
  const root=this.attachShadow({mode:'open'});
  const css=document.createElement('link');
  css.rel='stylesheet';
  css.href='https://motaalemsmart.github.io/smart-learner-tools/shared/header.css';
  const font=document.createElement('link');
  font.rel='stylesheet';
  font.href='https://fonts.googleapis.com/css2?family=Beiruti:wght@400;500;600;700;800&display=swap';
  root.append(font,css);
  try{
   const response=await fetch('https://motaalemsmart.github.io/smart-learner-tools/shared/header.html',{cache:'no-cache'});
   if(!response.ok)throw new Error('Header source unavailable: '+response.status);
   root.insertAdjacentHTML('beforeend',await response.text());
   
const header=this.shadowRoot.querySelector('#siteHeader');
const toggle=this.shadowRoot.querySelector('#mobileToggle');
if(toggle) toggle.addEventListener('click',()=>{
 const open=header.classList.toggle('mobile-open');
 toggle.setAttribute('aria-expanded',String(open));
 toggle.setAttribute('aria-label',open?'إغلاق القائمة':'فتح القائمة');
 toggle.textContent=open?'×':'☰';
});
this.shadowRoot.querySelectorAll('details.nav-item').forEach(item=>item.addEventListener('toggle',()=>{
 if(item.open){
  [...item.parentElement.children].filter(x=>x.matches('details.nav-item')&&x!==item).forEach(x=>x.open=false);
 }
}));
document.addEventListener('click',e=>{
 if(!this.contains(e.target)) this.shadowRoot.querySelectorAll('details.nav-item').forEach(x=>x.open=false);
});

  }catch(error){
   root.innerHTML='<div dir="rtl" style="padding:12px;background:#fff4df;color:#704b00;font:14px Tahoma,sans-serif">تعذر تحميل شريط التنقل الموحد مؤقتًا.</div>';
   console.error(error);
  }
 }
});