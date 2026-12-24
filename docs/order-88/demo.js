const $=id=>document.getElementById(id);
const pics=['sobi-o40-window-red','ivory-window','window-collection','ivory-sm'];
let saved=[0,1,2],photos=[...saved],published=false;
const history=['Lưu nháp'];
function paint(message){
 $('status').textContent=message;
 $('review').hidden=false;
 $('send').hidden=true;
 $('photos').replaceChildren();
 $('pool').replaceChildren();
 const choices=pics.map((_,i)=>i).filter(i=>!photos.includes(i));
 function tile(id,selected){
  const card=document.createElement('article');
  const img=new Image();
  img.src='../../assets/media/2026/11/'+pics[id]+'.jpg';
  img.alt='Mẫu túi '+(id+1);
  card.append(img);
  function action(label,fn){
   const button=document.createElement('button');
   button.textContent=label;
   button.onclick=()=>{fn();paint('Đã sửa ảnh. Hãy duyệt lại trước khi gửi.')};
   card.append(button);
  }
  if(selected){
   const i=photos.indexOf(id);
   if(i===0)card.append('Ảnh đại diện');
   else action('Làm đại diện',()=>{[photos[0],photos[i]]=[id,photos[0]]});
   if(i>1)action('Lên trước',()=>{[photos[i-1],photos[i]]=[id,photos[i-1]]});
   action('Gỡ ảnh',()=>photos.splice(i,1));
  }else action('Thêm ảnh',()=>photos.push(id));
  $(selected?'photos':'pool').append(card);
 }
 photos.forEach(id=>tile(id,true));
 choices.forEach(id=>tile(id,false));
 if(!photos.length)$('photos').textContent='Chọn ảnh từ thư viện.';
 if(!choices.length)$('pool').textContent='Đã dùng toàn bộ ảnh.';
 $('summary').textContent='#761 · '+history.length+' lần gửi';
 $('events').replaceChildren(...history.map(s=>{const li=document.createElement('li');li.textContent=s;return li}));
}
$('review').onclick=()=>{
 $('status').textContent='Đã duyệt '+photos.length+' ảnh cho #761.';
 $('review').hidden=true;
 $('draft').hidden=published;
 $('send').hidden=false;
};
function send(live){
 if($('send').hidden||(!live&&published))return;
 published=live;
 saved=[...photos];
 history.unshift(live?'Đăng công khai':'Lưu nháp');
 paint('Đã cập nhật #761 trong bản minh họa.');
}
$('draft').onclick=()=>send(false);
$('publish').onclick=()=>send(true);
$('read').onclick=()=>{photos=[...saved];paint('Đã đọc lại ảnh của #761.')};
paint('Bản nháp · 1 đại diện và 2 ảnh album.');
