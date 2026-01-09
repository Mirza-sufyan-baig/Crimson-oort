document.addEventListener('DOMContentLoaded',()=>{
  const btn = document.querySelector('.btn');
  if(btn){
    btn.addEventListener('click',e=>{
      e.preventDefault();
      const target = document.querySelector('#features');
      if(target) target.scrollIntoView({behavior:'smooth'});
    });
  }
});
