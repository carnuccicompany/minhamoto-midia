//@comum
// P[] = parâmetros do instante (nomes em rig_motor.py). Espaço "s" = px da arte 560x560.
uniform vec4 P[NP4];
#define p_(i) P[(i)>>2][(i)&3]
const float ESC=1.42; const vec2 ORI=vec2(132.,444.);
mat2 R(float a){ float c=cos(a),s=sin(a); return mat2(c,s,-s,c); }              // positivo = horário na tela (y para baixo)
vec2 cena(vec2 s){ vec2 q=ORI+s*ESC+vec2(MX,MY)-vec2(540.,800.); float k=4.2/(CD+.2); return vec2(540.,800.)+q*k-vec2(CX,-CY)*1900./(CD+.2); }
vec2 clip(vec2 t){ t=R(CR)*(t-vec2(540.,900.))+vec2(540.,900.); return vec2(t.x/540.-1.,1.-t.y/960.); }
// tronco: coluna flexível presa na bancada, peito que respira, ombros soltos, torção com volume
vec2 corpo(vec2 s){
  float h=clamp((508.-s.y)/190.,0.,1.25), hf=pow(h,1.25); vec2 o=s; float zx=1.-pow((s.x-225.)/128.,2.); zx=max(zx,-.25);
  o.x+=62.*zx*sin(BT)*hf+(s.x-225.)*(cos(BT)-1.)*hf;
  o.x+=(s.x-225.)*BS*exp(-pow((s.y-395.)/62.,2.)); o.y-=BL*hf;
  o.y-=SHL*exp(-dot(s-vec2(128.,368.),s-vec2(128.,368.))/4300.)+SHR*exp(-dot(s-vec2(326.,360.),s-vec2(326.,360.))/3300.);
  vec2 q=o-vec2(225.,508.); q=R(BR*hf)*q; o=q+vec2(225.,508.); o.x+=BX*hf; return o; }
// braço de cima que se afasta do tronco
float pesoBraco(vec2 s){ return smoothstep(309.,340.,s.x)*smoothstep(330.,392.,s.y); }
vec2 ombro(vec2 s, float w){ vec2 o=vec2(314.,348.); return R(-AB*w)*(s-o)+o; }
vec2 vcorpo(vec2 s){ return corpo(ombro(s,pesoBraco(s))); }
// antebraço, punho, dedos e polegar numa malha só, com pesos suaves
vec2 vbraco(vec2 s0){
  vec2 s=s0, ax=vec2(.37,-.93), el=vec2(349.,452.); float se=dot(s0-el,ax);
  vec2 v=(s0-vec2(290.,260.))*7.;                                              // medidas na ampliação 7x da mão
  float x1=v.x-.25*max(v.y-430.,0.);
  float w2=smoothstep(1130.,1290.,x1)*step(0.,1.), w1=smoothstep(985.,1120.,x1), wt=(1.-smoothstep(985.,1035.,v.x))*smoothstep(-40.,90.,dot(v-vec2(835.,335.),vec2(.42,-.91)));
  vec2 k2=vec2(1215.,375.)/7.+vec2(290.,260.), k1=vec2(1030.,440.)/7.+vec2(290.,260.), kt=vec2(850.,320.)/7.+vec2(290.,260.), kp=vec2(663.,690.)/7.+vec2(290.,260.);
  float leque=(v.y-330.)/220.*w1;                                              // dedo mínimo fecha um pouco antes do indicador
  s=R(-F2*(1.+.12*leque)*w2)*(s-k2)+k2; s=R(-(F1*(1.+.14*leque)+FL*leque)*w1)*(s-k1)+k1; s=R(TH*wt)*(s-kt)+kt;
  float wp=smoothstep(-2.,15.,dot(s0-kp,vec2(.45,-.89))); vec2 h=s-kp; h*=mix(1.,HS,wp); h=R(WR*wp)*h; s=h+kp;
  float wf=smoothstep(-2.,40.,se); s+=ax*(EX-1.)*max(dot(s-el,ax),0.)*wf; s=R(EL*wf)*(s-el)+el;
  // raiz: acompanha o braço de cima; a ponta segue rígida a partir do cotovelo
  vec2 e2=vec2(352.,440.); float wr=smoothstep(0.,60.,se); vec2 a=vcorpo(s0)+(s-s0), c=vcorpo(e2); vec2 gx=(vcorpo(e2+vec2(6.,0.))-vcorpo(e2-vec2(6.,0.)))/12.; float an=atan(gx.y,gx.x);
  vec2 b=c+R(an)*(ombro(s,1.)-ombro(e2,1.)); return mix(a,b,wr); }
// membro das outras poses: parte rígida gira no cotovelo (e) e a mão no punho (p); a raiz acompanha o tronco, sem emenda
vec2 membro(vec2 s0, vec2 e, vec2 ax, float r0, float r1, float ang, vec2 p, float wa, vec2 off){
  float w=smoothstep(r0,r1,dot(s0-e,ax)); float wh=smoothstep(-3.,9.,dot(s0-p,ax)); vec2 s=R(wa*wh)*(s0-p)+p; s=R(ang*w)*(s-e)+e+off*w;
  vec2 a=corpo(s0)+(s-s0), c=corpo(e); vec2 gx=(corpo(e+vec2(6.,0.))-corpo(e-vec2(6.,0.)))/12.; float an=atan(gx.y,gx.x); vec2 b=c+R(an)*(s-e); return mix(a,b,w); }
uniform vec4 MA_[2]; uniform vec4 MB_[2];      // raiz dos membros da pose: (e.x,e.y,ax.x,ax.y) (r0,r1,p.x,p.y)
// cabeça: rotação 3D de um volume (casco, aba e queixeira), raiz no pescoço
float zcab(vec2 s){ vec2 d=(s-vec2(212.,160.))/vec2(172.,172.); float r=1.-dot(d,d); return 128.*max(r,-.12)+16.*exp(-dot((s-vec2(262.,290.))/vec2(60.,26.),(s-vec2(262.,290.))/vec2(60.,26.)))+10.*exp(-dot((s-vec2(250.,100.))/70.,(s-vec2(250.,100.))/70.)); }
vec2 vcabeca(vec2 s){
  float z=zcab(s); vec2 c=vec2(218.,205.), d=s-c; float y=YAW, t=PIT; float zr=z-70.;
  float x1=d.x*cos(y)+zr*sin(y), z1=zr*cos(y)-d.x*sin(y); float y1=d.y*cos(t)-z1*sin(t), z2=z1*cos(t)+d.y*sin(t); float persp=1.+z2/2600.;
  vec2 o=c+vec2(x1,y1)*persp; vec2 n=vec2(222.,318.); o=R(ROL)*(o-n)+n; vec2 nk=vcorpo(vec2(222.,322.))-vec2(222.,322.); float an=BR*.9; o=R(an)*(o-n)+n; return o+nk+vec2(HX,HY); }
//@fundo_vs
in vec2 a; in float z; out vec2 uv; uniform vec2 tam;
void main(){ uv=a/tam; float k0=1900./(4.-z), k=1900./(CD-z); vec2 w=(a-vec2(600.,880.))/k0; gl_Position=vec4(clip(vec2(540.,800.)+(w-vec2(CX,-CY))*k)+J,0.,1.); }
//@fundo_fs
in vec2 uv; out vec4 o; uniform sampler2D l0,l1,l2,tin,bri; uniform float frente;
float luma(vec3 c){ return dot(c,vec3(.3,.6,.1)); }
void main(){ float d=sin(LA)*1.64/.10; vec4 a=texture(l0,uv); vec3 c=a.rgb+d*.5*(texture(l2,uv).rgb-texture(l1,uv).rgb)+d*d*.5*(texture(l2,uv).rgb+texture(l1,uv).rgb-2.*a.rgb); c=max(c,0.);
  vec2 px=uv*vec2(1200.,2080.), piv=vec2(868.,-506.); vec2 g=R(LA)*(px-piv)+piv; c=c*LI+texture(bri,g/vec2(1200.,2080.)).rgb*LI;
  vec3 y=clamp((c*1.12*(2.51*c*1.12+.03))/(c*1.12*(2.43*c*1.12+.59)+.14),0.,1.); y=pow(y,vec3(1./2.2)); vec4 t=texture(tin,uv); y=mix(y,t.rgb,t.a*.42*(1.-frente)); float al=frente>.5?a.a:1.; o=vec4(y*al,al); }
//@lamp_vs
in vec2 a; out vec2 uv;
void main(){ uv=a; vec2 piv=vec2(868.,-506.), s=R(-LA)*(a*vec2(1200.,620.)-piv)+piv; float k0=1900./4.25,k=1900./(CD+.25); vec2 w=(s-vec2(600.,880.))/k0; gl_Position=vec4(clip(vec2(540.,800.)+(w-vec2(CX,-CY))*k)+J,0.,1.); }
//@lamp_fs
in vec2 uv; out vec4 o; uniform sampler2D tex; uniform sampler2D bri; void main(){ vec4 c=texture(tex,uv); vec3 l=pow(c.rgb,vec3(2.2))+texture(bri,vec2(uv.x,uv.y*620./2080.)).rgb*.75*LI; o=vec4(min(pow(l,vec3(1./2.2)),vec3(1.))*c.a,c.a); }
//@peca_vs
in vec2 a; out vec2 s; out vec2 tela; uniform int peca; uniform float sombra; uniform vec4 CEA;
void main(){ s=a; vec2 q; if(peca==0) q=vcorpo(a); else if(peca==1) q=vbraco(a); else if(peca==2) q=vcabeca(a); else if(peca==5) q=corpo(a);
  else if(peca==6) q=membro(a,MA_[0].xy,MA_[0].zw,MA_[1].x,MA_[1].y,EL,MA_[1].zw,WR,vec2(0.));
  else if(peca==7) q=membro(a,MB_[0].xy,MB_[0].zw,MB_[1].x,MB_[1].y,A2,MB_[1].zw,0.,vec2(A2X,A2Y));
  else if(peca==8){ vec2 c0=cena(CEA.xy)*.5+cena(CEA.zw)*.5, d0=cena(CEA.zw)-cena(CEA.xy); float k=CEL; vec2 c=mix(c0,vec2(CEX,CEY),k), d=mix(d0,vec2(CEW,CEW*CEQ),k); tela=c+R(CER*(1.-k)+CEG)*((a-.5)*d); if(sombra>.5) tela+=vec2(-14.,34.)*k; gl_Position=vec4(clip(tela)+J,0.,1.); return; }
  else { vec2 c=vec2(453.,162.); vec2 m=vbraco(vec2(440.,318.))-vec2(440.,318.); q=R(QR)*((a-c)*max(QS,1e-4)*vec2(1.-QK,1.+QK))+c+mix(vec2(-8.,128.),vec2(0.),QP)+m*.62+vec2(QX,QY); }
  if(sombra>.5) q+=vec2(-3.,5.5);
  tela=cena(q); gl_Position=vec4(clip(tela)+J,0.,1.); }
//@peca_fs
in vec2 s; in vec2 tela; out vec4 o; uniform int peca; uniform sampler2D tex,furo,rosto,sobr,olhos,oculos,tex2; uniform float solto; uniform vec3 org;
#define T(t,p) texture(t,(p)/560.)
#define TP(t,p) texture(t,((p)-org.xy)/org.z)
float lin(float a,float b,float x){ return clamp((x-a)/(b-a),0.,1.); }
float pol(vec4 c,float u){ return c.x+u*(c.y+u*(c.z+u*c.w)); }
float M0(float u){ return 236.872+u*(42.252+u*(-67.78+u*(45.922-u*16.088))); }
// ---- olho ----
void olho(inout vec3 c, vec2 q, float x0, float x1, vec4 cl, vec4 cf, float lid, float low, vec2 pu, vec2 rp, vec2 gz, vec2 br, float aa){
  float w=x1-x0, u=clamp((q.x-x0)/w,0.,1.); float ya=pol(cl,u), yf=pol(cf,u);
  float k=clamp(lid,0.,1.); float yt=mix(ya,mix(yf,pol(cf,.5)*.35+yf*.65,.35),k*.93)-max(-lid,0.)*(5.2*pow(4.*u*(1.-u)+.02,.55)+.6);
  float e=.02, u2=min(u+e,1.), u1=max(u-e,0.); float sl=((mix(pol(cl,u2),pol(cf,u2),k)-mix(pol(cl,u1),pol(cf,u1),k)))/((u2-u1)*w); float cs=inversesqrt(1.+sl*sl); yt+=clamp(sl,-1.,1.)*max(q.x-x1,0.);
  vec4 E=texture(olhos,q/560.); float sd=(E.a-.5)*20.; float dl=(q.y-yt)*cs; float fe=smoothstep(.45,1.,k); float yb=mix(mix(pol(cf,u)+6.,mix(yt,pol(cf,u),.46),low),yt,fe); float dbx=(yb-q.y)*cs;
  float m=lin(-aa,aa,min(sd,dl))*step(x0-5.,q.x)*step(q.x,x1+6.); m*=max(low,fe)>.01?lin(-aa,aa,dbx):1.;
  if(m>0.){ vec3 e1=E.rgb*(1.-.16*exp(-max(dl,0.)/1.5)); e1*=1.-.10*exp(-max(min(sd,dbx),0.)/1.1);
    vec2 d=(q-pu-gz)/rp; float r=length(d); vec3 ir=mix(vec3(.020,.020,.022),vec3(.115,.115,.125),smoothstep(.55,1.,r)*(.55-.45*d.y)); ir+=vec3(.10,.085,.03)*smoothstep(.15,.95,d.y)*smoothstep(1.,.6,r)*.6;
    e1=mix(e1,ir,lin(1.+aa/13.,1.-aa/13.,r)); float b=length(q-pu-gz*.82-br); e1=mix(e1,vec3(1.),lin(3.3+aa,3.3-aa*.8,b)); c=mix(c,e1,m); }
  // linha da pálpebra
  float ex=max(x0-q.x,q.x-x1-mix(0.,3.4,smoothstep(.08,.5,k))); float esp=mix(.75,1.42,pow(4.*u*(1.-u),.35))*(1.+.12*k); float dd=ex>0.?length(vec2(ex,q.y-yt)):abs(dl); c=mix(c,vec3(.045,.06,.02),lin(esp+aa,esp-aa,dd));
  c*=1.-.13*k*exp(-pow((yt-q.y-5.)/4.,2.))*smoothstep(0.,.15,u)*smoothstep(1.,.85,u); }
// ---- rosto inteiro no espaço da cabeça ----
vec3 face(vec2 p, float aa){
  float dist=T(rosto,p).a*40.; float tap=smoothstep(0.,15.,dist); vec2 q=p-vec2(FX,FY)*tap; q-=vec2(FX,FY)*.42*exp(-dot((q-vec2(271.,212.))/vec2(21.,13.),(q-vec2(271.,212.))/vec2(21.,13.)));
  // boca
  vec2 L=vec2(223.,M0(0.))+vec2(MLX,MLY), Rr=vec2(281.,M0(1.))+vec2(MRX,MRY); float w=Rr.x-L.x, u=(q.x-L.x)/w, uc=clamp(u,0.,1.); float ox=max(max(L.x-q.x,q.x-Rr.x),0.);
  float reta0=mix(M0(0.),M0(1.),uc), reta=mix(L.y,Rr.y,uc), b0=M0(uc)-reta0; float f=pow(max(4.*uc*(1.-uc),0.),MSH);
  float up=reta+b0*MSU-MA*f, lo=reta+b0*MSL+MB*f; lo=max(lo,up); float xs=mix(223.,281.,uc), dxm=mix(MLX,MRX,uc); float fx=exp(-ox*ox/360.); vec2 src=q; float meio=(up+lo)*.5, dd;
  if(q.y<meio){ dd=max(up-q.y,0.); float fl=exp(-dd*dd/210.); src-=vec2(dxm,up-M0(uc))*fl*fx; } else { dd=max(q.y-lo,0.); float fl=exp(-dd*dd/5200.), fh=exp(-dd*dd/700.); float xc=mix(L.x,Rr.x,.5), larg=w*.62+6., sm=smoothstep(0.,15.,dd); float fun=MB*.96*exp(-pow((q.x-xc)/larg,2.)); src-=vec2(dxm*fh*fx,mix((lo-M0(uc))*fx,fun,sm)*fl); }
  vec3 c=T(rosto,src).rgb; float ab=lo-up;
  // bochecha sobe no riso
  c*=1.+.05*CHK*exp(-dot((q-vec2(196.,226.))/vec2(17.,11.),(q-vec2(196.,226.))/vec2(17.,11.)));
  if(ab>.25&&u>0.&&u<1.&&q.y>up-2.&&q.y<lo+2.){ float t=(q.y-up)/ab; float md=min(q.y-up,lo-q.y); 
    vec3 cav=mix(vec3(.235,.030,.032),vec3(.085,.004,.006),smoothstep(.25,.0,uc)+smoothstep(.75,1.,uc)+.35*t);
    float lc=mix(L.x,Rr.x,.53); float lt=clamp(ab*.46,0.,19.)*MTG; vec2 tg=vec2((q.x-lc)/(w*.36+1.),(q.y-(lo+lt*.55))/(lt*1.55+.01)); tg.y+=.10*exp(-tg.x*tg.x*22.); float tr=length(tg); vec3 lin_=mix(vec3(.93,.39,.42),vec3(.70,.17,.21),smoothstep(.25,1.,tr)); lin_*=1.-.22*exp(-tg.x*tg.x*60.); lin_+=.10*exp(-dot(vec2(tg.x+.28,tg.y+.45)*vec2(5.,6.),vec2(tg.x+.28,tg.y+.45)*vec2(5.,6.))); cav=mix(cav,lin_,lin(1.+.12,1.-.06,tr)*step(.4,lt));
    float ht=10.2*(1.-exp(-ab/11.))*MTE*pow(clamp(4.*(uc-.015)*(.985-uc),0.,1.),.30); float dt=max(q.y-up,0.); vec3 den=vec3(.935,.905,.875)*(1.-.34*exp(-dt/1.0))*(1.-.16*smoothstep(ht*.55,ht,dt))*(1.-.30*pow(abs(uc*2.-1.),5.)); cav=mix(cav,den,lin(ht+aa,ht-aa,dt)*step(.5,ht)); cav*=1.-.45*exp(-max(lo-q.y,0.)/.9);
    float sua=min(min(uc,1.-uc)*w*1.2,md); c=mix(c,cav,lin(-aa*.3,aa*1.6,sua)); }
  // olhos
  olho(c,q,179.5,237.5,vec4(201.467,-35.185,14.032,5.964),vec4(201.978,60.921,-54.885,-9.446),LIL,LOL,vec2(216.1,199.3),vec2(13.1,13.6),vec2(GX,GY),vec2(3.3,-5.8),aa);
  olho(c,q,268.0,303.0,vec4(178.912,-45.825,43.181,-14.285),vec4(181.36,67.58,-83.134,14.429),LIR,LOR,vec2(280.2,182.2),vec2(12.1,12.9),vec2(GX*.9,GY),vec2(-.3,-5.4),aa);
  // sobrancelhas: peça própria, com a sombra leve que faz na pele
  for(int i=0;i<2;i++){ vec2 ct=i==0?vec2(203.,177.):vec2(277.,147.); vec2 mv=i==0?vec2(BLX,-BLY):vec2(BRX,-BRY); float an=i==0?BLR:BRR; float cv=i==0?BLC:BRC; vec2 d=q-ct-mv; d=R(-an)*d; vec2 ei=i==0?vec2(.955,-.296):vec2(.90,-.436); float s_=dot(d,ei)/(i==0?36.:20.); d.y+=cv*(1.-s_*s_); vec2 b=ct+d; float lado=i==0?step(b.x,246.):step(246.,b.x); 
    float so=textureLod(sobr,(b-vec2(0.,1.6))/560.,2.5).a*lado; c*=1.-.16*so; vec4 k=T(sobr,b); c=mix(c,k.rgb,k.a*lado); }
  return c; }
void main(){
  float aa=max(length(dFdx(s)),length(dFdy(s)))*.62;
  if(peca==8){ vec4 a=texture(tex,s), b=texture(tex2,s); vec4 c8=mix(b,a,CO); o=c8*CEL8; return; }
  vec4 c=TP(tex,s);
  if(peca==2){ float h=texture(furo,s/560.).r; if(h>.002) c.rgb=mix(c.rgb,face(s,aa),h);
    // reflexo da luminária correndo na viseira quando a cabeça vira
    vec2 d=(s-vec2(262.,74.)); float faixa=dot(d,vec2(.80,.60))-VG; float dentro=smoothstep(40.,52.,s.y)*smoothstep(0.,16.,mix(150.,86.,lin(110.,350.,s.x))-s.y)*smoothstep(150.,190.,s.x)*smoothstep(352.,325.,s.x); c.rgb+=vec3(.75,.86,1.)*(.17*exp(-faixa*faixa/90.)+.08*exp(-pow(faixa-26.,2.)/18.))*dentro;
    if(OC>.01){ float dist=T(rosto,s).a*40.; vec2 qg=s-vec2(FX,FY)*smoothstep(0.,15.,dist)*.9; vec4 g=T(oculos,qg); c.rgb=mix(c.rgb,g.rgb,g.a*OC*c.a); } }
  float al=c.a; if(al<.002) discard; vec3 rgb=c.rgb;
  // fio de luz da cena (azul à direita, branco em cima), igual ao quadro aprovado
  if(solto<.5){ float l=1.2; float az=clamp(al-textureLod(tex,(s+vec2(2.8,.7)-org.xy)/org.z,l).a,0.,1.)*al, br=clamp(al-textureLod(tex,(s+vec2(0.,-2.8)-org.xy)/org.z,l).a,0.,1.)*al; if(peca==1){ float cot=smoothstep(455.,425.,s.y); az*=mix(step(350.,s.x),1.,cot); br*=cot; } if(peca==2) az*=1.-.7*smoothstep(290.,315.,s.y);
    rgb+=az*vec3(.10,.42,1.)*.35+br*vec3(.8,.9,1.)*.30*LI;
    float k=pow(clamp((ORI.y+s.y*ESC-1029.)/130.,0.,1.),1.6); if(peca!=3) rgb*=1.-.42*k;
    // a luminária balança: o lado iluminado acompanha
    vec2 n=peca==2?(s-vec2(212.,160.))/172.:(peca==0||peca==5)?(s-vec2(225.,400.))/vec2(130.,160.):vec2(.4,0.); rgb*=LI*(1.+sin(LA)*4.2*n.x); }
  rgb=clamp(rgb,0.,1.); float ap=al*(peca==3?clamp(QS*6.,0.,1.):1.); o=vec4(rgb*ap,ap); }
//@sombra_fs
in vec2 s; in vec2 tela; out vec4 o; uniform sampler2D tex; uniform vec3 org; uniform float forca; void main(){ float a=textureLod(tex,(s-org.xy)/org.z,4.2).a; o=vec4(vec3(a*.085*forca),0.); }
//@quad_vs
in vec2 a; out vec2 uv; void main(){ uv=a*.5+.5; gl_Position=vec4(a,0.,1.); }
//@soma_fs
in vec2 uv; out vec4 o; uniform sampler2D tex; uniform float peso; void main(){ o=vec4(pow(max(texture(tex,uv).rgb,0.),vec3(2.2))*peso,peso); }
//@fim_fs
in vec2 uv; out vec4 o; uniform sampler2D tex; uniform float semente, solto; float h(vec2 p){ p=fract(p*vec2(123.34,456.21)+semente); p+=dot(p,p+45.32); return fract(p.x*p.y); }
void main(){ vec3 c=pow(max(texture(tex,uv).rgb,0.),vec3(1./2.2)); if(solto<.5){ vec2 x=vec2(uv.x*1080.,(1.-uv.y)*1920.); c*=1.-.34*clamp(length((x-vec2(540.,860.))/vec2(760.,1180.))-.55,0.,1.); c+=(h(uv*vec2(1080.,1920.))-.5)*.010; } o=vec4(c,1.); }
