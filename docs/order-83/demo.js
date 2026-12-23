const get=id=>document.getElementById(id);
const items=[];
const types=['Sản phẩm','Bài blog','Danh mục sản phẩm','Danh mục blog','Trang'];
for(const row of document.querySelectorAll('tbody tr')){
 const [n,kind,main,extra,source]=Array.from(row.cells,c=>c.textContent);
 if(main)items.push({n,main,source,words:[],type:{Product:0,Blog:1,'Product Category':2}[kind]});
 if(extra)items.at(-1).words.push(extra);
}
function reset(){
 get('list').replaceChildren();
 items.forEach((item,i)=>{
  const div=document.createElement('div');
  div.className='row';
  div.innerHTML='<label><input type="checkbox" checked> <strong></strong></label><select aria-label="Loại bài '+(i+1)+'"></select><span></span>';
  div.querySelector('strong').textContent=item.main;
  const select=div.querySelector('select');
  types.forEach(name=>select.add(new Option(name,name)));
  select.selectedIndex=item.type;
  div.querySelector('span').textContent='Hàng '+item.n+(item.words.length?'–'+(+item.n+item.words.length):'')+' · '+item.source;
  get('list').append(div);
 });
 update();
}
const rows=()=>Array.from(document.querySelectorAll('.row'));
const chosen=()=>rows().filter(r=>r.querySelector('input').checked);
function update(){
 const count=chosen().length;
 get('all').checked=count===items.length;
 get('all').indeterminate=!!count&&count<items.length;
 get('count').textContent='Đã chọn '+count+'/'+items.length;
 get('create').disabled=!count;
 get('result').replaceChildren();
}
get('all').onchange=()=>{rows().forEach(r=>r.querySelector('input').checked=get('all').checked);update()};
get('list').onchange=update;
get('reset').onclick=reset;
get('create').onclick=()=>{
 update();
 for(const row of chosen()){
  const item=items[rows().indexOf(row)],section=document.createElement('section');
  const h=document.createElement('h2'),p=document.createElement('p');
  h.textContent=row.querySelector('select').value+' · '+item.main;
  p.textContent=[item.source,...item.words].join(' · ');
  section.append(h,p);get('result').append(section);
 }
 get('result').scrollIntoView({block:'nearest'});
};
reset();
