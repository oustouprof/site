/* Photo vivante : la photo d'exemple respire, penche la tête, secoue les oreilles, cligne des yeux, halète. Une seule image, déformée par la carte graphique.
   new Vivant(canvas, 'chien'|'chat') puis .dessine({tete, oreilles, clin, souffle, langue, loupe, lx, ly}) */
class Vivant{
 constructor(c,nom){this.c=c;const g=this.g=c.getContext('webgl',{preserveDrawingBuffer:true,antialias:false});
  const V='attribute vec2 a;varying vec2 v;void main(){v=vec2(a.x*.5+.5,.5-a.y*.5);gl_Position=vec4(a,0.,1.);}';
  const F=`precision highp float;varying vec2 v;uniform sampler2D s;uniform float te,orr,cl,so,la,lo,ty;uniform vec2 lp;
  vec2 rot(vec2 p,vec2 c,float a){p-=c;float k=cos(a),q=sin(a);return vec2(k*p.x+q*p.y,-q*p.x+k*p.y)+c;}
  float g(vec2 p,vec2 c,vec2 r){vec2 d=(p-c)/r;return exp(-dot(d,d));}
  void main(){vec2 p=v;
   {vec2 d=p-lp;float r=length(d)/.42;if(r<1.){float w=1.-r*r;p=lp+d*(1.-lo*w*w);}}
   if(ty<.5){
    p.y+=so*.010*g(p,vec2(.49,.80),vec2(.30,.18));p.x-=so*.016*(p.x-.49)/.3*g(p,vec2(.49,.80),vec2(.34,.18));
    float w=1.-smoothstep(.50,.70,p.y);p=rot(p,vec2(.49,.62),te*w);
    p=rot(p,vec2(.315,.13),orr*smoothstep(.12,.40,p.y)*(1.-smoothstep(.26,.36,p.x))*(1.-smoothstep(.54,.62,p.y)));
    p=rot(p,vec2(.685,.12),-orr*smoothstep(.12,.40,p.y)*smoothstep(.65,.75,p.x)*(1.-smoothstep(.54,.62,p.y)));
    p.y-=la*.020*g(p,vec2(.497,.545),vec2(.10,.055));
    vec4 col=texture2D(s,p);
    for(int i=0;i<2;i++){vec2 e=i==0?vec2(.384,.196):vec2(.609,.193);vec2 d=(p-e)/vec2(.043,.034);float m=1.-smoothstep(.80,1.15,length(d));
     float bas=-1.05+2.1*cl;float lid=m*(1.-smoothstep(bas-.12,bas,d.y+.18*d.x*d.x))*step(.01,cl);
     vec3 poil=texture2D(s,vec2(p.x,e.y-.062+(d.y)*.010)).rgb*(.90-.10*d.y);col.rgb=mix(col.rgb,poil,lid);
     float trait=m*exp(-pow((d.y+.18*d.x*d.x-bas)/.13,2.))*smoothstep(.02,.2,cl);col.rgb=mix(col.rgb,vec3(.16,.09,.06),trait*.85);}
    gl_FragColor=vec4(col.rgb,1.);
   }else{
    p.y+=so*.012*g(p,vec2(.42,.45),vec2(.40,.25));p.x+=so*.007*g(p,vec2(.75,.35),vec2(.3,.3));
    p=rot(p,vec2(.60,.36),orr*(1.-smoothstep(.20,.38,p.y))*g(p,vec2(.60,.22),vec2(.13,.18)));
    p=rot(p,vec2(.17,.56),-orr*.7*g(p,vec2(.09,.49),vec2(.12,.12)));
    gl_FragColor=texture2D(s,p);}
  }`;
  const sh=(t,x)=>{const o=g.createShader(t);g.shaderSource(o,x);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))throw new Error(g.getShaderInfoLog(o));return o},P=g.createProgram();
  g.attachShader(P,sh(g.VERTEX_SHADER,V));g.attachShader(P,sh(g.FRAGMENT_SHADER,F));g.linkProgram(P);g.useProgram(P);
  g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),g.STATIC_DRAW);const a=g.getAttribLocation(P,'a');g.enableVertexAttribArray(a);g.vertexAttribPointer(a,2,g.FLOAT,false,0,0);
  this.u=n=>g.getUniformLocation(P,n);g.uniform1f(this.u('ty'),nom==='chien'?0:1);
  const im=window.TEXIMG[nom];g.bindTexture(g.TEXTURE_2D,g.createTexture());g.texImage2D(g.TEXTURE_2D,0,g.RGB,g.RGB,g.UNSIGNED_BYTE,im);
  for(const [k,x] of [[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR],[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE]])g.texParameteri(g.TEXTURE_2D,k,x);}
 dessine(o={}){const g=this.g,f=(n,x)=>g.uniform1f(this.u(n),x||0);f('te',o.tete);f('orr',o.oreilles);f('cl',o.clin);f('so',o.souffle);f('la',o.langue);f('lo',o.loupe);g.uniform2f(this.u('lp'),o.lx||.496,o.ly||.36);g.drawArrays(g.TRIANGLE_STRIP,0,4);}
}
