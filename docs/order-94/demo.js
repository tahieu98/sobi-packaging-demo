'use strict';
const get=id=>document.getElementById(id);
const samples=[
 ['C01','Ivory','11 × 11 × 6 cm','Quai trắng','Dùng'],
 ['C02','Kraft','17 × 19 × 9 cm','Quai đen','Dùng'],
 ['P02','Ivory','21 × 28 × 9,2','Chưa rõ đơn vị','Xác minh']
];
function item(parent,text){
 const li=document.createElement('li');
 li.textContent=text;
 parent.append(li);
}
for(const label of ['Tiêu đề','Tóm tắt','Nội dung chính','Nội dung bổ sung','Ứng dụng và lưu ý','Tiêu đề Rank Math','Mô tả Rank Math'])item(get('fields'),label);
function render(){
 get('facts').replaceChildren();
 let count=0,invalid=false;
 samples.forEach(([id,paper,size,detail],i)=>{
  const status=get(id).value;
  const badge=get('badge'+i);
  badge.dataset.status=status;
  badge.textContent=id+' · '+status;
  if(status!=='Dùng')return;
  if(!size.endsWith(' cm')){invalid=true;return}
  item(get('facts'),[paper,size,detail].join(' · '));
  count++;
 });
 get('state').textContent=invalid?'P02 thiếu đơn vị. Chuyển về Xác minh hoặc Loại.':count?'Cần rà soát · '+count+' tổ hợp được dùng':'Chọn một tổ hợp để thử duyệt.';
 get('approve').disabled=invalid||!count;
 get('prompt').textContent=get('guide').value;
}
function reset(){
 get('guide').value=get('guide').defaultValue;
 get('variants').replaceChildren();
 samples.forEach(([id,paper,size,detail,status],i)=>{
  const row=document.createElement('details');
  row.open=i===2;
  const title=document.createElement('summary');
  const badge=document.createElement('span');badge.id='badge'+i;
  title.append(badge,paper+' · '+size);
  const line=document.createElement('p');line.textContent='Cao × Ngang × Hông · '+size+' / '+detail;
  const label=document.createElement('label');label.textContent='Trạng thái '+id;
  const select=document.createElement('select');select.id=id;
  for(const choice of ['Dùng','Xác minh','Loại'])select.add(new Option(choice,choice,false,choice===status));
  label.append(select);row.append(title,line,label);get('variants').append(row);
 });
 render();
}
get('variants').addEventListener('change',render);
get('guide').addEventListener('input',render);
get('reset').addEventListener('click',reset);
get('approve').addEventListener('click',()=>{
 get('state').textContent='Đã xác nhận trong bản demo. Chưa gửi dữ liệu.';
 get('approve').disabled=true;
});
reset();
