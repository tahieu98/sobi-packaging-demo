document.querySelectorAll('[data-sobi-models]').forEach(list=>{
  const models=JSON.parse(list.dataset.sobiModels);
  if(!models.length)return;
  const box=list.closest('.sobi-detail-copy'),cta=box.querySelector('[data-quote-add]');
  const buttons=[...list.querySelectorAll('[data-model-ids]')];
  const ids=button=>button.dataset.modelIds.split(',').map(Number);
  const initial=cta?.href;
  let active=0;
  function choose(i){
    active=i;
    const {code,price}=models[i];
    const amount=box.querySelector('.sobi-model-price strong');
    if(amount && price)amount.textContent=price;
    buttons.forEach(b=>b.setAttribute('aria-pressed',String(ids(b).includes(i))));
    box.querySelector('.sobi-model-current strong').textContent=code;
    const title=box.querySelector('.sobi-eyebrow');
    if(title)title.textContent='SOBI PACKAGING / '+code;
    if(cta){
      cta.dataset.sku=code;
      const u=new URL(initial);u.searchParams.set('sobi_ma_mau',code);cta.href=u.href;
    }
  }
  buttons.forEach(button=>button.addEventListener('click',()=>{
    const match=ids(button);
    choose(match.includes(active)?active:match[0]);
  }));
  choose(0);
});
