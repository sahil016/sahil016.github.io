(()=>{
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;

// reveal sections and cards as they scroll into view
const io=new IntersectionObserver(es=>es.forEach(e=>{
  if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}
}),{threshold:.12});
document.querySelectorAll('.reveal').forEach(el=>io.observe(el));

// typed words in the masthead tagline
const t=document.querySelector('.typed');
if(t&&!reduce&&t.dataset.words){
  const w=t.dataset.words.split('|');
  let wi=0,ci=w[0].length,del=true;
  setTimeout(function step(){
    const s=w[wi];
    ci+=del?-1:1;
    t.textContent=s.slice(0,ci);
    if(del&&ci===0){del=false;wi=(wi+1)%w.length}
    else if(!del&&ci===w[wi].length){del=true;return setTimeout(step,1800)}
    setTimeout(step,del?45:85);
  },2200);
}

// progress bar, active nav link, back-to-top button
const bar=document.querySelector('.progress');
const links=[...document.querySelectorAll('.masthead-nav a')];
const secs=links.map(a=>document.querySelector(a.getAttribute('href')));
const topBtn=document.querySelector('.to-top');

const onScroll=()=>{
  const h=document.documentElement;
  if(bar)bar.style.transform=`scaleX(${h.scrollTop/((h.scrollHeight-h.clientHeight)||1)})`;
  let cur=-1;
  secs.forEach((s,i)=>{if(s&&s.getBoundingClientRect().top<innerHeight*.4)cur=i});
  links.forEach((a,i)=>a.classList.toggle('active',i===cur));
  if(topBtn)topBtn.classList.toggle('show',scrollY>560);
};
addEventListener('scroll',onScroll,{passive:true});
onScroll();

if(topBtn){
  topBtn.addEventListener('click',()=>scrollTo({top:0,behavior:reduce?'auto':'smooth'}));
}
})();
