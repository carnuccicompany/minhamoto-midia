#version 300 es
precision highp float; precision highp int;
// Oficina 3D suave: campos de distância + path tracing (luzes amostradas). cena 0 = balcão; 10+ = peças soltas com alfa.
layout(location=0) out vec4 oCor; layout(location=1) out vec4 oAux;
uniform vec2 res; uniform int quadro, cena; uniform vec4 elC[6], elR[6]; uniform vec4 cam; uniform vec4 placa; uniform vec4 fone; uniform float lampX; uniform float bal;
uniform sampler2D tinta;
#define PI 3.14159265
uint sem; float rnd(){ sem=sem*747796405u+2891336453u; uint w=((sem>>((sem>>28u)+4u))^sem)*277803737u; w=(w>>22u)^w; return float(w)/4294967296.; }
mat2 rot(float a){ float c=cos(a),s=sin(a); return mat2(c,-s,s,c); }
float cx(vec3 p, vec3 b, float r){ vec3 q=abs(p)-b+r; return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r; }
float cil(vec3 p, float r, float h, float e){ vec2 d=abs(vec2(length(p.xz),p.y))-vec2(r,h)+e; return min(max(d.x,d.y),0.)+length(max(d,0.))-e; }   // eixo y
float cilz(vec3 p, float r, float h, float e){ return cil(p.xzy,r,h,e); }
float cap(vec3 p, vec3 a, vec3 b, float r){ vec3 pa=p-a,ba=b-a; return length(pa-ba*clamp(dot(pa,ba)/dot(ba,ba),0.,1.))-r; }
float cone(vec3 p, float h, float r1, float r2){ vec2 q=vec2(length(p.xz),p.y),k1=vec2(r2,h),k2=vec2(r2-r1,2.*h); vec2 ca=vec2(q.x-min(q.x,q.y<0.?r1:r2),abs(q.y)-h),cb=q-k1+k2*clamp(dot(k1-q,k2)/dot(k2,k2),0.,1.); float s=cb.x<0.&&ca.y<0.?-1.:1.; return s*sqrt(min(dot(ca,ca),dot(cb,cb))); }
float hexz(vec3 p, float r, float h, float e){ const vec3 k=vec3(-.8660254,.5,.57735); p=abs(p); p.xy-=2.*min(dot(k.xy,p.xy),0.)*k.xy; vec2 d=vec2(length(p.xy-vec2(clamp(p.x,-k.z*r,k.z*r),r))*sign(p.y-r),p.z-h)+e; return min(max(d.x,d.y),0.)+length(max(d,0.))-e; }
float smin(float a,float b,float k){ float h=max(k-abs(a-b),0.)/k; return min(a,b)-h*h*k*.25; }
float smax(float a,float b,float k){ return -smin(-a,-b,k); }
vec2 u(vec2 a, float d, float m){ return d<a.x?vec2(d,m):a; }
// chave combinada no plano xy, comprimento 2*l
float chave(vec3 p, float l, float s){
  float c=cx(p,vec3(s*.36,l,s*.15),s*.10);
  vec3 q=p-vec3(0,l,0); float an=max(cilz(q,s*1.0,s*.22,s*.07),-hexz(q,s*.58,1.,0.)); c=smin(c,an,s*.35);
  q=p+vec3(0,l,0); q.xy=rot(.26)*q.xy; float b=cilz(q,s*1.12,s*.22,s*.07); b=max(b,-cx(q+vec3(0,s*.75,0),vec3(s*.50,s*.95,1.),.01)); return smin(c,b,s*.3); }
float fenda(vec3 p, float s){ float c=cap(p,vec3(0,-s*3.2,0),vec3(0,0,0),s*.16); return c; }
float cabo(vec3 p, float s){ float a=atan(p.z,p.x); float c=cil(p-vec3(0,s*1.3,0),s*.55+.035*s*cos(a*6.),s*1.3,s*.3); return c*.85; }
// coroa de transmissão no plano xy
float coroa(vec3 p, float R, float n, float h){
  float a=atan(p.y,p.x), r=length(p.xy), pa=2.*PI/n; float al=mod(a+pa*.5,pa)-pa*.5; vec2 q=r*vec2(cos(al),sin(al));
  float d=r-R; float dente=length(vec2(max(q.x-R-.02*R,0.)*.75,q.y))-R*pa*.24; d=smin(d,max(dente,q.x-R*1.085),R*.02); 
  float vale=length(vec2(q.x-R*1.03,abs(q.y)-R*pa*.5))-R*pa*.30; d=smax(d,-vale,R*.012);
  float pb=2.*PI/5., ab=mod(a+pb*.5,pb)-pb*.5; vec2 w=r*vec2(cos(ab),sin(ab)); float jan=max(abs(r-R*.60)-R*.155, abs(w.y)-R*.235); jan=length(max(vec2(abs(r-R*.60)-R*.10,abs(w.y)-R*.19),0.))-R*.055; d=smax(d,-jan,R*.02);
  d=max(d,-(r-R*.26)); float ac=mod(a,pb)-pb*.5; vec2 v=r*vec2(cos(ac),sin(ac)); d=max(d,-(length(v-vec2(R*.36,0))-R*.045));
  vec2 e=vec2(d,abs(p.z)-h)+h*.35; return min(max(e.x,e.y),0.)+length(max(e,0.))-h*.35; }
float disco(vec3 p, float R){
  float a=atan(p.y,p.x), r=length(p.xy); float pa=2.*PI/12., al=mod(a+pa*.5,pa)-pa*.5; float ond=R*(1.+.018*cos(a*12.)); float d=max(r-ond,R*.68-r);
  for(int i=0;i<3;i++){ float o=float(i); float ph=mod(a+o*.14+pa*.5,pa)-pa*.5; float rr=R*(.75+.085*o); d=smax(d,-(length(r*vec2(cos(ph),sin(ph))-vec2(rr,0))-R*.026),R*.006); }
  vec2 e=vec2(d,abs(p.z)-R*.022)+R*.008; float x=min(max(e.x,e.y),0.)+length(max(e,0.))-R*.008;
  float pb=2.*PI/6., ab=mod(a+pb*.5,pb)-pb*.5; vec2 w=r*vec2(cos(ab),sin(ab)); float br=max(abs(w.y)-R*.055,max(r-R*.72,R*.30-r)); float cu=min(br,max(r-R*.40,R*.25-r)); cu=min(cu,length(w-vec2(R*.70,0))-R*.062);
  e=vec2(cu,abs(p.z)-R*.035)+R*.012; return min(x,(min(max(e.x,e.y),0.)+length(max(e,0.))-R*.012)); }
float frasco(vec3 p, float s){ // embalagem de óleo, base em y=0
  float c=cx(p-vec3(0,s*.62,0),vec3(s*.42,s*.62,s*.24),s*.10); float o=cx(p-vec3(s*.05,s*1.18,0),vec3(s*.26,s*.16,s*.18),s*.10); c=smin(c,o,s*.22);
  c=smax(c,-cx(p-vec3(-s*.40,s*.98,0),vec3(s*.10,s*.22,s*.5),s*.08),s*.05); return min(c,cil(p-vec3(s*.12,s*1.36,0),s*.12,s*.08,.01*s)); }
float tampa(vec3 p, float s){ vec3 q=p-vec3(s*.12,s*1.52,0); float a=atan(q.z,q.x); return cil(q,s*.165+.006*s*cos(a*22.),s*.12,s*.03)*.9; }
// materiais: 1 parede 2 painel 3 balcao tampo 4 frente 5 aço 6 azul 7 limao 8 borracha 9 emissor lampada 10 preto fosco 11 placa 12 branco 13 rotulo 14 cromo 15 fita led 16 ceramica
vec2 pecas(vec3 p){
  vec2 r=vec2(1e3,0.);
  if(cena==10) r=u(r,coroa(p,1.,38.,.055),5.);
  if(cena==11){ float d=disco(p,1.); r=u(r,d,length(p.xy)>.735?14.:10.); }
  if(cena==12){ p.y+=.05; // vela
    float m=cil(p-vec3(0,-.62,0),.150+.010*cos(p.y*150.),.22,.01)*.7; r=u(r,m,14.); r=u(r,cil(p-vec3(0,-.335,0),.215,.045,.02),5.); r=u(r,hexz((p-vec3(0,-.16,0)).xzy,.25,.14,.02),14.); r=u(r,cil(p-vec3(0,.02,0),.20,.06,.03),14.);
    r=u(r,cil(p-vec3(0,.36,0),.130+.012*smoothstep(-.2,.9,cos(p.y*62.)),.36,.03)*.8,16.); r=u(r,cil(p-vec3(0,.80,0),.075,.10,.03),5.); r=u(r,cil(p-vec3(0,-.87,0),.05,.06,.02),16.); r=u(r,cil(p-vec3(0,-.93,0),.022,.06,.008),5.);
    float g=cx(p-vec3(.12,-.93,0),vec3(.022,.10,.035),.012); g=smin(g,cx(p-vec3(.05,-1.03,0),vec3(.09,.020,.035),.012),.03); r=u(r,g,5.); }
  if(cena==13){ float pa=.36; float id=floor(p.x/pa+.5); // corrente
    for(int i=-1;i<=1;i++){ float k=id+float(i); if(abs(k)>6.) continue; vec3 q=p-vec3(k*pa,0,0); float ev=mod(k,2.); r=u(r,cilz(q,.095,.20,.015),14.); r=u(r,cilz(q,.045,.30,.012),5.);
      vec3 w=q-vec3(pa*.5,0,0); w.z=abs(w.z)-(ev>.5?.245:.205); float el=length(vec2(max(abs(w.x)-pa*.5,0.),w.y))-.125; el=smax(el,-(length(vec2(w.x,abs(w.y)-.215))-.125),.03); vec2 e=vec2(el,abs(w.z)-.018)+.008; if(k<6.) r=u(r,min(max(e.x,e.y),0.)+length(max(e,0.))-.008,ev>.5?5.:14.); } }
  if(cena==14){ p.y+=.62; r=u(r,frasco(p,1.),6.); r=u(r,tampa(p,1.),7.); r=u(r,cx(p-vec3(0,.52,.235),vec3(.30,.34,.012),.01),12.); }
  if(cena==15){ float d=max(hexz(p,.5,.2,.05),-(length(p.xy)-.27-.012*cos(p.z*110.))); r=u(r,d,14.); }
  return r; }
vec2 mapa(vec3 p){
  if(cena>=10) return pecas(p);
  vec2 r=vec2(p.z+1.40,1.);                                             // parede
  r=u(r,-(p.z-5.2),1.); r=u(r,4.6-p.y,10.);
  { vec3 q=p-vec3(0,1.62,-1.36); float b=cx(q,vec3(1.30,.86,.03),.012); if(b<.08){ vec2 g=mod(q.xy+.05,.10)-.05; b=max(b,-(length(g)-.013)); } r=u(r,b,2.); r=u(r,cx(q-vec3(0,.875,.012),vec3(1.32,.02,.045),.01),10.); r=u(r,cx(q+vec3(0,.875,-.012),vec3(1.32,.02,.045),.01),10.); }
  { // ferramentas à direita
    vec3 q=p-vec3(1.02,1.60,-1.27); float bb=cx(q,vec3(.42,.80,.12),0.); if(bb>.25) r=u(r,bb,5.); else {
      for(int i=0;i<4;i++){ float o=float(i); float l=.30-.035*o, s=.062-.007*o; vec3 w=q-vec3(-.30+o*.145,.42+.02*o,.0); r=u(r,chave(w,l,s),14.); r=u(r,cap(w,vec3(0,l,-.1),vec3(0,l,.06),.012),10.); }
      for(int i=0;i<3;i++){ float o=float(i); vec3 w=q-vec3(-.26+o*.15,-.30,.02); r=u(r,cabo(w,.085),i==1?7.:6.); r=u(r,fenda(w,.085),14.); }
      r=u(r,cx(q-vec3(-.11,-.27,.0),vec3(.28,.018,.06),.008),10.);
      vec3 w=q-vec3(.25,-.22,.02); r=u(r,cap(w,vec3(0,-.34,0),vec3(0,.12,0),.026),8.); r=u(r,cx(w-vec3(0,.16,0),vec3(.12,.045,.04),.015),5.); } }
  { // roda à esquerda
    vec3 q=p-vec3(-1.36,1.52,-1.14); float R=length(q.xy); float bb=cilz(q,.64,.2,.0); if(bb>.2) r=u(r,bb,8.); else { float a=atan(q.y,q.x); vec2 t=vec2(R-.51,q.z); float pn=length(vec2(t.x,t.y*.82))-.115; pn+=.010*smoothstep(.0,.5,sin(a*44.+sign(t.y)*t.y*34.))*smoothstep(.02,.07,t.x); r=u(r,pn*.8,8.);
      r=u(r,max(abs(R-.395)-.022,abs(q.z)-.075),6.); r=u(r,abs(length(vec2(R-.395,abs(q.z)-.075)))-.013,7.); r=u(r,cilz(q,.085,.11,.02),14.);
      float pb=2.*PI/5., ab=mod(a+.3+pb*.5,pb)-pb*.5; vec2 w=R*vec2(cos(ab),sin(ab)); r=u(r,cx(vec3(w.x-.23,abs(w.y)-.045-.02*w.x,q.z),vec3(.17,.018,.035),.012),6.); vec3 d=q-vec3(0,0,.09); r=u(r,disco(d,.25),14.); } }
  { // prateleira de cima à direita e baixa à esquerda
    vec3 q=p-vec3(-1.02,.86,-1.16); r=u(r,cx(q,vec3(.46,.018,.17),.008),10.); r=u(r,cx(q-vec3(0,-.028,.15),vec3(.44,.006,.008),.003),15.);
    vec3 w=q-vec3(0,.018,0); float bb=cx(w-vec3(0,.2,0),vec3(.45,.24,.16),0.); if(bb<.2){ r=u(r,frasco(w-vec3(-.27,0,0),.22),6.); r=u(r,tampa(w-vec3(-.27,0,0),.22),7.); r=u(r,frasco(w-vec3(-.03,0,0),.22),10.); r=u(r,tampa(w-vec3(-.03,0,0),.22),6.); r=u(r,cil(w-vec3(.24,.11,0),.10,.11,.012),5.); r=u(r,cil(w-vec3(.24,.11,0),.102,.05,.005),6.);} else r=u(r,bb,6.); }
  { // luminária
    vec3 q=p-vec3(lampX,2.86+cam.x,-.25); float bb=length(q)-.62; if(bb>.3) r=u(r,bb,10.); else { float c=abs(cone(q,.17,.44,.12))-.010; c=max(c,-q.y-.168); r=u(r,c,10.); float ci=abs(cone(q+vec3(0,.030,0),.17,.412,.085))-.006; ci=max(ci,-q.y-.166); r=u(r,ci,17.); r=u(r,abs(length(vec2(length(q.xz)-.44,q.y+.17)))-.0075,7.); r=u(r,cil(q-vec3(0,.21,0),.10,.07,.02),14.); r=u(r,length((q-vec3(0,-.06,0))*vec3(1,1.0,1))-.13,9.); } r=u(r,cil(q-vec3(0,1.6,0),.013,1.35,.0),10.); }
  { // balcão
    r=u(r,cx(p-vec3(0,bal-.045,.53),vec3(1.9,.045,.50),.016),3.); r=u(r,cx(p-vec3(0,bal-.050,1.032),vec3(1.9,.0065,.006),.003),7.);
    float f=cx(p-vec3(0,bal-.80,.48),vec3(1.8,.72,.46),.01); f=max(f,-cx(p-vec3(0,bal-.385,.98),vec3(.79,.235,.07),.02)); r=u(r,f,4.); r=u(r,cx(p-vec3(0,bal-.385,.90),vec3(.80,.25,.01),.004),4.); }
  { // coisas em cima do balcão
    vec3 q=p-vec3(0,bal,0);
    if(cena==0){ vec3 w=q-vec3(-.70,0,.62); w.xz=rot(-.35)*w.xz; r=u(r,frasco(w,.215),6.); r=u(r,tampa(w,.215),7.); r=u(r,cx(w-vec3(0,.115,.0505),vec3(.062,.07,.003),.002),12.);
      w=q-vec3(.60,.020,.66); w.xz=rot(1.15)*w.xz; r=u(r,chave(w.xzy,.20,.045),14.); w=q-vec3(.30,.016,.80); r=u(r,hexz(w.xzy,.035,.016,.004),14.); w=q-vec3(.40,.014,.74); r=u(r,hexz(w.xzy,.028,.013,.004),14.); }
    if(cena==1){ vec3 w=q-vec3(.66,0,.60); w.xz=rot(.4)*w.xz; r=u(r,frasco(w,.215),6.); r=u(r,tampa(w,.215),7.); r=u(r,cx(w-vec3(0,.115,.0505),vec3(.062,.07,.003),.002),12.);
      w=q-vec3(-.56,.016,.66); r=u(r,coroa(w.xzy,.17,34.,.012),5.); w=q-vec3(-.22,.014,.82); r=u(r,hexz(w.xzy,.030,.014,.004),14.); }
    if(cena==2){ vec3 w=q-vec3(.62,.020,.72); w.xz=rot(1.35)*w.xz; r=u(r,chave(w.xzy,.17,.040),14.); w=q-vec3(.26,.014,.80); r=u(r,hexz(w.xzy,.030,.014,.004),14.); } }
  if(placa.z>0.){ vec3 q=p-vec3(placa.xy,cena==1?-.62:-1.27); r=u(r,cx(q,vec3(placa.zw,.022),.020),11.); if(cena==1){ vec3 w=vec3(abs(q.x)-placa.z*.82,q.yz); float k=mod(w.y+.02,.07)-.035; r=u(r,max(length(vec2(length(vec2(w.x,max(abs(k)-.016,0.)))-.013,w.z))-.0045,-(w.y-placa.w+.01)),14.);} else { vec3 w=vec3(abs(q.x)-placa.z+.045,abs(q.y)-placa.w+.045,q.z-.026); r=u(r,length(w)-.014,14.); } }
  return r; }
// corpos invisíveis para a câmera (só sombra, reflexo e luz rebatida do mascote e do celular)
float corpos(vec3 ro, vec3 rd, out int id, out vec3 n){ float t=1e9; id=-1; n=vec3(0);
  for(int i=0;i<6;i++){ if(elR[i].x<=0.) continue; vec3 o=(ro-elC[i].xyz)/elR[i].xyz,d=rd/elR[i].xyz; float a=dot(d,d),b=dot(o,d),c=dot(o,o)-1.,h=b*b-a*c; if(h<0.) continue; float x=(-b-sqrt(h))/a; if(x>1e-3&&x<t){ t=x; id=i; n=normalize((o+d*x)/elR[i].xyz); } }
  if(fone.z>0.){ vec3 c=vec3(fone.xy,.56),b=vec3(fone.zw,.02),m=1./rd,k=abs(m)*b,t1=-m*(ro-c)-k,t2=-m*(ro-c)+k; float tn=max(max(t1.x,t1.y),t1.z),tf=min(min(t2.x,t2.y),t2.z); if(tn<tf&&tn>1e-3&&tn<t){ t=tn; id=9; n=-sign(rd)*step(t1.yzx,t1.xyz)*step(t1.zxy,t1.xyz); } }
  return t; }
float marcha(vec3 ro, vec3 rd, float tm, out float m){ float t=.002; m=0.; for(int i=0;i<150;i++){ vec2 h=mapa(ro+rd*t); if(h.x<.0004*(1.+t*.5)){ m=h.y; return t; } t+=h.x*.92; if(t>tm) break; } return 1e9; }
vec3 normal(vec3 p){ vec3 n=vec3(0); for(int i=min(quadro,0);i<4;i++){ vec3 e=.5773*(2.*vec3((((i+3)>>1)&1),((i>>1)&1),(i&1))-1.); n+=e*mapa(p+e*.0012).x; } return normalize(n); }
void mat_(float m, vec3 p, out vec3 al, out float ro_, out float me, out vec3 em){ al=vec3(.5); ro_=.6; me=0.; em=vec3(0); int k=int(m+.5);
  if(k==1){ al=vec3(.030,.052,.105); ro_=.8; } if(k==2){ al=vec3(.026,.040,.078); ro_=.5; } if(k==3){ al=vec3(.030,.036,.050); ro_=.26; } if(k==4){ al=vec3(.018,.050,.150); ro_=.38; }
  if(k==5){ al=vec3(.30,.33,.38); ro_=.34; me=1.; } if(k==6){ al=vec3(.012,.105,.62); ro_=.28; } if(k==7){ al=vec3(.50,.80,.02); ro_=.32; } if(k==8){ al=vec3(.018,.019,.022); ro_=.6; }
  if(k==9){ em=vec3(7.,7.6,8.5); } if(k==10){ al=vec3(.016,.019,.027); ro_=.35; } if(k==11){ al=vec3(.012,.030,.085); ro_=.42; } if(k==12){ al=vec3(.55,.60,.68); ro_=.4; }
  if(k==14){ al=vec3(.66,.70,.76); ro_=.20; me=1.; } if(k==15){ em=vec3(.25,1.1,4.2)*1.6; } if(k==17){ em=vec3(1.0,1.12,1.35)*mix(.55,2.6,smoothstep(.42,.0,length(p.xz-vec2(lampX,-.25)))); } if(k==16){ al=vec3(.86,.88,.90); ro_=.12; } }
struct Luz{ vec3 c; vec3 u_; vec3 v_; vec3 e; };
Luz luz(int i){
  if(cena>=10){ if(i==0) return Luz(vec3(-2.2,3.0,2.6),vec3(1.2,.6,0),vec3(0,.7,-.9),vec3(13.,13.5,14.5)); if(i==1) return Luz(vec3(3.4,.2,1.4),vec3(0,0,.8),vec3(0,1.8,0),vec3(2.2,5.,13.)); return Luz(vec3(-3.4,-1.2,.8),vec3(0,0,.5),vec3(0,1.2,0),vec3(1.2,3.2,9.)); }
  if(i==0) return Luz(vec3(lampX,2.67+cam.x,-.25),vec3(.33,0,0),vec3(0,0,.33),vec3(34.,36.5,41.));
  if(i==1) return Luz(vec3(-1.5,3.5,3.4),vec3(.9,0,.4),vec3(0,.5,-.5),vec3(5.0,5.6,7.0));      // enchimento frontal
  return Luz(vec3(2.1,1.9,.2),vec3(0,0,.35),vec3(0,.9,0),vec3(.8,3.4,13.)); }                    // recorte azul à direita
vec3 cosd(vec3 n){ float a=rnd()*2.*PI,z=rnd()*2.-1.; vec3 s=vec3(sqrt(1.-z*z)*vec2(cos(a),sin(a)),z); return normalize(n+s*.9999); }
float ggxD(float nh,float a){ float a2=a*a,d=nh*nh*(a2-1.)+1.; return a2/(PI*d*d); }
float G1(float x,float a){ return 2.*x/(x+sqrt(a*a+(1.-a*a)*x*x)); }
vec3 brdf(vec3 n,vec3 v,vec3 l,vec3 al,float r,float me){ vec3 h=normalize(v+l); float nl=max(dot(n,l),0.),nv=max(dot(n,v),1e-3),nh=max(dot(n,h),0.),vh=max(dot(v,h),0.),a=max(r*r,.01); vec3 f0=mix(vec3(.04),al,me),F=f0+(1.-f0)*pow(1.-vh,5.); return ((1.-F)*(1.-me)*al/PI+F*ggxD(nh,a)*G1(nl,a)*G1(nv,a)/max(4.*nl*nv,1e-4))*nl; }
vec3 ceu(vec3 d){ if(cena>=10){ float a=smoothstep(.2,.9,d.y); return mix(vec3(.02,.035,.08),vec3(.9,1.,1.15),a)*.8+vec3(.1,.35,1.1)*smoothstep(.75,.98,d.x)*1.4+vec3(1.)*smoothstep(.93,.99,dot(d,normalize(vec3(-.5,.25,.85)))); } return vec3(0); }
void main(){
  sem=uint(gl_FragCoord.x)*1973u+uint(gl_FragCoord.y)*9277u+uint(quadro)*26699u; sem^=sem>>13; for(int i=0;i<3;i++) rnd();
  vec2 px=vec2(gl_FragCoord.x,res.y-gl_FragCoord.y)+vec2(rnd()+rnd()-1.,rnd()+rnd()-1.)*.75; vec3 ro,rd; float prof=0.;
  if(cena<10){ float D=cam.z; vec3 f=vec3((px.x-540.)/cam.w,-(px.y-cam.y)/cam.w,-1.); ro=vec3(0,1.5,D); float a=rnd()*2.*PI,s=sqrt(rnd())*.032; vec3 l=vec3(cos(a)*s,sin(a)*s,0); rd=normalize(f*(D-.1)-l); ro+=l; }
  else { vec2 q=(px-res*.5)/res.y*2.*1.22; ro=vec3(0,0,6.); rd=normalize(vec3(q.x,-q.y,-6.)); mat2 a=rot(cam.x),b=rot(cam.y),c=rot(cam.z); ro.yz=a*ro.yz; rd.yz=a*rd.yz; ro.xz=b*ro.xz; rd.xz=b*rd.xz; ro.xy=c*ro.xy; rd.xy=c*rd.xy; }
  mat3 M=mat3(1.); if(cena>=10){ mat2 a=rot(cam.x),b=rot(cam.y),c=rot(cam.z); vec3 e[3]; e[0]=vec3(1,0,0); e[1]=vec3(0,1,0); e[2]=vec3(0,0,1); for(int i=0;i<3;i++){ vec3 w=e[i]; w.yz=a*w.yz; w.xz=b*w.xz; w.xy=c*w.xy; M[i]=w; } }
  vec3 L=vec3(0),T=vec3(1); float alfa=0.,frente=0.; vec3 alb=vec3(0); bool lum=true;
  for(int b=0;b<4;b++){ float m; float t=marcha(ro,rd,14.,m); int id=-1; vec3 nc; float tc=b>0?corpos(ro,rd,id,nc):1e9;
    if(min(t,tc)>1e8){ L+=T*ceu(transpose(M)*rd)*(b==0?0.:1.); break; }
    vec3 p,n,al,em; float r,me; 
    if(tc<t){ p=ro+rd*tc; n=nc; me=0.; r=.35; em=vec3(0); al=id==9?vec3(.02):elR[id].w>1.5?vec3(.42,.62,.02):elR[id].w>.5?vec3(.015,.09,.55):vec3(.03); }
    else { p=ro+rd*t; n=normal(p); mat_(m,p,al,r,me,em); }
    if(dot(n,rd)>0.) n=-n;
    if(b==0){ alfa=1.; frente=p.z>.01?1.:0.; if(m>10.5&&m<12.5&&n.z>.8||m>3.5&&m<4.5){ vec4 k=texture(tinta,px/res); al=mix(al,pow(k.rgb,vec3(2.2)),k.a); r=mix(r,.5,k.a); vec2 e=vec2(1.5)/res; float gx=texture(tinta,px/res+vec2(e.x,0)).a-texture(tinta,px/res-vec2(e.x,0)).a, gy=texture(tinta,px/res+vec2(0,e.y)).a-texture(tinta,px/res-vec2(0,e.y)).a; n=normalize(n+vec3(-gx,gy,0)*.45); } }
    if(dot(em,em)>0.){ if(lum) L+=T*em; break; }
    vec3 v=-rd; vec3 o=p+n*.003;
    for(int i=min(quadro,0);i<3;i++){ Luz q=luz(i); if(cena>=10){ q.c=M*q.c; q.u_=M*q.u_; q.v_=M*q.v_; } vec3 s=q.c+q.u_*(rnd()*2.-1.)+q.v_*(rnd()*2.-1.); vec3 d=s-o; float l2=dot(d,d),l=sqrt(l2); d/=l; vec3 cr=cross(q.u_,q.v_); float ar=4.*length(cr); float cl=abs(dot(normalize(cr),d)); if(i==0&&cena<10&&d.y<0.) continue; if(dot(n,d)<=0.) continue;
      float mm; int ii; vec3 nn; float ts=marcha(o,d,l-.02,mm); if(ts<l-.02&&mm!=9.&&mm!=17.) continue; if(corpos(o,d,ii,nn)<l) continue; L+=T*min(brdf(n,v,d,al,r,me)*q.e*cl*ar/l2,vec3(b==0?30.:4.)); }
    float a=max(r*r,.01); vec3 f0=mix(vec3(.04),al,me); float pe=me>.5?1.:.35; if(rnd()<pe){ float x=rnd(),ph=2.*PI*rnd(),ct=sqrt((1.-x)/(1.+(a*a-1.)*x)),st=sqrt(1.-ct*ct); vec3 w=abs(n.y)<.9?vec3(0,1,0):vec3(1,0,0),tx=normalize(cross(w,n)),ty=cross(n,tx),h=normalize(tx*st*cos(ph)+ty*st*sin(ph)+n*ct); vec3 d=reflect(rd,h); if(dot(d,n)<=0.) break; float vh=max(dot(v,h),1e-3); vec3 F=f0+(1.-f0)*pow(1.-vh,5.); T*=F*G1(max(dot(n,d),1e-3),a)*G1(max(dot(n,v),1e-3),a)*vh/max(dot(n,v)*max(dot(n,h),1e-3),1e-3)/pe; rd=d; }
    else { T*=al*(1.-me)*(1.-f0)/(1.-pe); rd=cosd(n); }
    T=min(T,vec3(3.)); ro=p+n*.003; lum=r<.3; if(max(T.x,max(T.y,T.z))<.01) break; }
  L=min(L,vec3(40.)); if(any(isnan(L))||any(isinf(L))) L=vec3(0);
  oCor=vec4(L,1.); oAux=vec4(frente,alfa,0.,1.); }
