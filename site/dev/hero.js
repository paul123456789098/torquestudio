(() => {
  // src/gl.js
  var gl;
  var caps = {};
  function initGL(cv) {
    gl = cv.getContext("webgl2", { antialias: false, depth: false, stencil: false, alpha: false, powerPreference: "high-performance", preserveDrawingBuffer: !!window.__keep });
    if (!gl) return null;
    caps.cbf = !!gl.getExtension("EXT_color_buffer_float");
    caps.hf = !!gl.getExtension("EXT_color_buffer_half_float");
    gl.getExtension("OES_texture_float_linear");
    const a = gl.getExtension("EXT_texture_filter_anisotropic");
    caps.aniso = a ? Math.min(8, gl.getParameter(a.MAX_TEXTURE_MAX_ANISOTROPY_EXT)) : 0;
    caps.anisoE = a && a.TEXTURE_MAX_ANISOTROPY_EXT;
    caps.par = gl.getExtension("KHR_parallel_shader_compile");
    gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1);
    return gl;
  }
  var HEAD = "#version 300 es\nprecision highp float;precision highp int;precision highp sampler2DArray;precision highp sampler2DArrayShadow;precision highp sampler2D;\n";
  var Prog = class {
    constructor(vs, fs, defs = {}) {
      const d = Object.entries(defs).map(([k, v]) => `#define ${k} ${v}
`).join("");
      this.vs = HEAD + d + vs;
      this.fs = HEAD + d + fs;
      this.p = gl.createProgram();
      this.u = {};
      this.ready = false;
      this.sh = [[gl.VERTEX_SHADER, this.vs], [gl.FRAGMENT_SHADER, this.fs]].map(([t, s]) => {
        const o = gl.createShader(t);
        gl.shaderSource(o, s);
        gl.compileShader(o);
        gl.attachShader(this.p, o);
        return o;
      });
      gl.linkProgram(this.p);
    }
    done() {
      return this.ready || !caps.par || gl.getProgramParameter(this.p, caps.par.COMPLETION_STATUS_KHR);
    }
    fin() {
      if (this.ready) return;
      if (!gl.getProgramParameter(this.p, gl.LINK_STATUS)) {
        for (const s of this.sh) {
          const l = gl.getShaderInfoLog(s);
          if (l) console.error("SHADER", l.slice(0, 1800));
        }
        console.error("LINK", gl.getProgramInfoLog(this.p));
      }
      const n = gl.getProgramParameter(this.p, gl.ACTIVE_UNIFORMS);
      let unit = 0;
      gl.useProgram(this.p);
      for (let i = 0; i < n; i++) {
        const a = gl.getActiveUniform(this.p, i), nm = a.name.replace(/\[0\]$/, ""), loc = gl.getUniformLocation(this.p, a.name), tex = [gl.SAMPLER_2D, gl.SAMPLER_2D_ARRAY, gl.SAMPLER_2D_ARRAY_SHADOW, gl.SAMPLER_CUBE, gl.SAMPLER_3D].includes(a.type);
        const e = { loc, type: a.type, size: a.size };
        if (tex) {
          e.unit = unit++;
          gl.uniform1i(loc, e.unit);
        }
        this.u[nm] = e;
      }
      this.ready = true;
    }
    use() {
      this.fin();
      gl.useProgram(this.p);
      return this;
    }
    set(o) {
      for (const k in o) {
        const e = this.u[k];
        if (!e) continue;
        const v = o[k];
        switch (e.type) {
          case gl.FLOAT:
            e.size > 1 ? gl.uniform1fv(e.loc, v) : gl.uniform1f(e.loc, v);
            break;
          case gl.INT:
          case gl.BOOL:
            e.size > 1 ? gl.uniform1iv(e.loc, v) : gl.uniform1i(e.loc, v);
            break;
          case gl.FLOAT_VEC2:
            gl.uniform2fv(e.loc, v);
            break;
          case gl.FLOAT_VEC3:
            gl.uniform3fv(e.loc, v);
            break;
          case gl.FLOAT_VEC4:
            gl.uniform4fv(e.loc, v);
            break;
          case gl.FLOAT_MAT4:
            gl.uniformMatrix4fv(e.loc, false, v);
            break;
          case gl.FLOAT_MAT3:
            gl.uniformMatrix3fv(e.loc, false, v);
            break;
          case gl.SAMPLER_2D:
            gl.activeTexture(gl.TEXTURE0 + e.unit);
            gl.bindTexture(gl.TEXTURE_2D, v);
            break;
          case gl.SAMPLER_CUBE:
            gl.activeTexture(gl.TEXTURE0 + e.unit);
            gl.bindTexture(gl.TEXTURE_CUBE_MAP, v);
            break;
          case gl.SAMPLER_2D_ARRAY:
          case gl.SAMPLER_2D_ARRAY_SHADOW:
            gl.activeTexture(gl.TEXTURE0 + e.unit);
            gl.bindTexture(gl.TEXTURE_2D_ARRAY, v);
            break;
        }
      }
      return this;
    }
  };
  function fmt(k) {
    return { rgba8: [gl.RGBA8, gl.RGBA, gl.UNSIGNED_BYTE], srgb8: [gl.SRGB8_ALPHA8, gl.RGBA, gl.UNSIGNED_BYTE], r8: [gl.R8, gl.RED, gl.UNSIGNED_BYTE], rg8: [gl.RG8, gl.RG, gl.UNSIGNED_BYTE], rgba16f: [gl.RGBA16F, gl.RGBA, gl.HALF_FLOAT], r11: [gl.R11F_G11F_B10F, gl.RGB, gl.UNSIGNED_INT_10F_11F_11F_REV], rgba32f: [gl.RGBA32F, gl.RGBA, gl.FLOAT] }[k];
  }
  function tex2D(k, w, h, data, o = {}) {
    const [i, f, t] = fmt(k), x = gl.createTexture();
    gl.activeTexture(gl.TEXTURE15);
    gl.bindTexture(gl.TEXTURE_2D, x);
    const lv = o.mip ? Math.floor(Math.log2(Math.max(w, h))) + 1 : 1;
    gl.texStorage2D(gl.TEXTURE_2D, lv, i, w, h);
    if (data) up2D(x, k, w, h, data, o);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, o.mip ? gl.LINEAR_MIPMAP_LINEAR : o.near ? gl.NEAREST : gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, o.near ? gl.NEAREST : gl.LINEAR);
    const wr = o.rep ? gl.REPEAT : gl.CLAMP_TO_EDGE;
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, o.repS ? gl.REPEAT : wr);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, wr);
    if (o.aniso && caps.aniso) gl.texParameterf(gl.TEXTURE_2D, caps.anisoE, caps.aniso);
    return x;
  }
  function up2D(x, k, w, h, data, o = {}) {
    const [, f, t] = fmt(k);
    gl.activeTexture(gl.TEXTURE15);
    gl.bindTexture(gl.TEXTURE_2D, x);
    gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, !!o.flip);
    if (ArrayBuffer.isView(data)) gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, 0, w, h, f, t, data);
    else gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, 0, f, t, data);
    gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false);
    if (o.mip) gl.generateMipmap(gl.TEXTURE_2D);
  }
  function texArray(k, w, h, d, o = {}) {
    const [i] = fmt(k), x = gl.createTexture(), T = gl.TEXTURE_2D_ARRAY;
    gl.activeTexture(gl.TEXTURE15);
    gl.bindTexture(T, x);
    gl.texStorage3D(T, o.mip ? Math.floor(Math.log2(Math.max(w, h))) + 1 : 1, i, w, h, d);
    gl.texParameteri(T, gl.TEXTURE_MIN_FILTER, o.mip ? gl.LINEAR_MIPMAP_LINEAR : gl.LINEAR);
    gl.texParameteri(T, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    const wr = o.rep ? gl.REPEAT : gl.CLAMP_TO_EDGE;
    gl.texParameteri(T, gl.TEXTURE_WRAP_S, wr);
    gl.texParameteri(T, gl.TEXTURE_WRAP_T, wr);
    if (o.aniso && caps.aniso) gl.texParameterf(T, caps.anisoE, caps.aniso);
    return x;
  }
  function upLayer(x, k, layer, img, flip = true) {
    const [, f, t] = fmt(k), T = gl.TEXTURE_2D_ARRAY;
    gl.activeTexture(gl.TEXTURE15);
    gl.bindTexture(T, x);
    gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, flip);
    gl.texSubImage3D(T, 0, 0, 0, layer, img.width, img.height, 1, f, t, img);
    gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false);
  }
  function genMips(x) {
    gl.activeTexture(gl.TEXTURE15);
    gl.bindTexture(gl.TEXTURE_2D_ARRAY, x);
    gl.generateMipmap(gl.TEXTURE_2D_ARRAY);
  }
  var RT = class {
    // colour target, optional multisampling and depth
    constructor(w, h, k, o = {}) {
      this.o = o;
      this.k = k;
      this.resize(w, h);
    }
    free() {
      if (!this.fb) return;
      gl.deleteFramebuffer(this.fb);
      gl.deleteTexture(this.t);
      if (this.ms) gl.deleteFramebuffer(this.ms);
      for (const r of this.rb || []) gl.deleteRenderbuffer(r);
      this.ms = null;
    }
    resize(w, h) {
      if (w === this.w && h === this.h) return;
      this.free();
      this.w = w;
      this.h = h;
      const [i] = fmt(this.k);
      this.rb = [];
      this.t = tex2D(this.k, w, h, null, { near: this.o.near });
      this.fb = gl.createFramebuffer();
      gl.bindFramebuffer(gl.FRAMEBUFFER, this.fb);
      gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, this.t, 0);
      if (this.o.samples > 1) {
        this.ms = gl.createFramebuffer();
        gl.bindFramebuffer(gl.FRAMEBUFFER, this.ms);
        const c = gl.createRenderbuffer();
        gl.bindRenderbuffer(gl.RENDERBUFFER, c);
        gl.renderbufferStorageMultisample(gl.RENDERBUFFER, this.o.samples, i, w, h);
        gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.RENDERBUFFER, c);
        this.rb.push(c);
      }
      if (this.o.depth) {
        const d = gl.createRenderbuffer();
        gl.bindRenderbuffer(gl.RENDERBUFFER, d);
        if (this.o.samples > 1) gl.renderbufferStorageMultisample(gl.RENDERBUFFER, this.o.samples, gl.DEPTH_COMPONENT24, w, h);
        else gl.renderbufferStorage(gl.RENDERBUFFER, gl.DEPTH_COMPONENT24, w, h);
        gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.RENDERBUFFER, d);
        this.rb.push(d);
      }
    }
    bind() {
      gl.bindFramebuffer(gl.FRAMEBUFFER, this.ms || this.fb);
      gl.viewport(0, 0, this.w, this.h);
    }
    resolve() {
      if (!this.ms) return;
      gl.bindFramebuffer(gl.READ_FRAMEBUFFER, this.ms);
      gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER, this.fb);
      gl.blitFramebuffer(0, 0, this.w, this.h, 0, 0, this.w, this.h, gl.COLOR_BUFFER_BIT, gl.NEAREST);
      if (this.o.depth) gl.invalidateFramebuffer(gl.READ_FRAMEBUFFER, [gl.DEPTH_ATTACHMENT, gl.COLOR_ATTACHMENT0]);
    }
  };
  var tri;
  function quad() {
    if (!tri) tri = gl.createVertexArray();
    gl.bindVertexArray(tri);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  }
  var QVS = "out vec2 uv;void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);uv=p;gl_Position=vec4(p*2.-1.,1.,1.);}";
  var V = { sub: (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], add: (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]], mul: (a, s) => [a[0] * s, a[1] * s, a[2] * s], dot: (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], cross: (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], norm: (a) => {
    const l = Math.hypot(...a) || 1;
    return [a[0] / l, a[1] / l, a[2] / l];
  }, mix: (a, b, t) => a.map((x, i) => x + (b[i] - x) * t) };
  function mul4(a, b) {
    const o = new Float32Array(16);
    for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) o[c * 4 + r] = a[r] * b[c * 4] + a[4 + r] * b[c * 4 + 1] + a[8 + r] * b[c * 4 + 2] + a[12 + r] * b[c * 4 + 3];
    return o;
  }
  function frustum(l, r, b, t, n, f) {
    return new Float32Array([2 * n / (r - l), 0, 0, 0, 0, 2 * n / (t - b), 0, 0, (r + l) / (r - l), (t + b) / (t - b), -(f + n) / (f - n), -1, 0, 0, -2 * f * n / (f - n), 0]);
  }
  function view(e, d, up = [0, 1, 0]) {
    const z = V.mul(V.norm(d), -1), x = V.norm(V.cross(up, z)), y = V.cross(z, x);
    return new Float32Array([x[0], y[0], z[0], 0, x[1], y[1], z[1], 0, x[2], y[2], z[2], 0, -V.dot(x, e), -V.dot(y, e), -V.dot(z, e), 1]);
  }

  // src/shaders.js
  var COMMON = `
const float PI=3.14159265; const vec3 RB0=vec3(-.40824829,.70710678,.57735027),RB1=vec3(-.40824829,-.70710678,.57735027),RB2=vec3(.81649658,0.,.57735027);
uniform vec3 uEye,uSun,uSunC; uniform vec4 uAmb;            // direction to the sun, its colour x strength; uAmb: sky gain, bounce gain, spare, spare
uniform highp sampler3D uSky; uniform sampler2D uNoise;
float sat(float x){return clamp(x,0.,1.);}
uint ih(uint x){x=(x^(x>>16))*0x45d9f3bu;x=(x^(x>>16))*0x45d9f3bu;return x^(x>>16);}
float hf(ivec2 c,int s){return float(ih(uint(c.x)*374761393u+uint(c.y)*668265263u+uint(s)*2246822519u)>>8)/16777216.;}
vec3 skyC(vec3 d){ vec2 h=normalize(d.xz+1e-5), s=normalize(uSun.xz+1e-5); float c=clamp(dot(h,s),-1.,1.); float u=acos(c)/PI; float v=sqrt(max(d.y,0.)); float e=asin(clamp(uSun.y,-1.,1.))/(PI*.5);
  return textureLod(uSky,vec3(u*(63./64.)+.5/64.,v*(63./64.)+.5/64.,sqrt(max(e,0.))*(7./8.)+.5/8.),0.).rgb; }`;
  var SUNLIB = `
#ifndef NL
#define NL 16
#endif
uniform sampler2DArrayShadow uSh; uniform vec3 uSX,uSY,uShC; uniform vec4 uShS; uniform vec4 uOff[NL];
#define NP 6
uniform int uPn; uniform sampler2D uSdf; uniform vec3 uPo[NP],uPu[NP],uPv[NP],uPw[NP]; uniform vec4 uPr[NP],uPt[NP]; uniform vec4 uPk[NP];   // plate: point, text axes, normal, rect in metres, rect in atlas, (range, thickness, on, soft)
float geoVis(vec3 P,vec3 N){ vec3 q=P-uShC+N*uShS.w; vec3 s=vec3(dot(q,uSX),dot(q,uSY),dot(q,uSun)); float z=.5-s.z*uShS.z; if(z<0.||z>1.) return 1.; vec2 b=s.xy*uShS.xy; if(max(abs(b.x),abs(b.y))>.495) return 1.;
  float a=0.; for(int i=0;i<4;i++){ vec4 o=uOff[i]; a+=texture(uSh,vec4((s.xy-s.z*o.xy)*uShS.xy+.5+o.zw,float(i),z)); }
  if(a<.004||a>3.996) return a*.25; for(int i=4;i<NL;i++){ vec4 o=uOff[i]; a+=texture(uSh,vec4((s.xy-s.z*o.xy)*uShS.xy+.5+o.zw,float(i),z)); } return a/float(NL); }
float plateVis(vec3 P,vec3 L,vec3 px,vec3 py,float blur){ float vis=1.; for(int k=0;k<uPn;k++){ if(uPk[k].z<.001) continue; float dn=dot(L,uPw[k]); if(abs(dn)<1e-3) continue; float t=dot(uPo[k]-P,uPw[k])/dn; if(t<0.) continue; vec3 X=P+L*t-uPo[k]; vec2 p=vec2(dot(X,uPu[k]),dot(X,uPv[k])); vec4 r=uPr[k]; if(p.x<r.x-.12||p.y<r.y-.12||p.x>r.z+.12||p.y>r.w+.12) continue;
    vec3 dX=px-L*(dot(px,uPw[k])/dn), dY=py-L*(dot(py,uPw[k])/dn); float aa=.5*max(length(vec2(dot(dX,uPu[k]),dot(dX,uPv[k]))),length(vec2(dot(dY,uPu[k]),dot(dY,uPv[k]))));
    float w=.5*(t*.0093*uPk[k].w+blur)+aa; vec2 q=clamp((p-r.xy)/(r.zw-r.xy),0.,1.); float d=(textureLod(uSdf,uPt[k].xy+q*uPt[k].zw,0.).r-.5)*2.*uPk[k].x; float v=smoothstep(-w,w,d);
    if(uPk[k].y>0.){ vec3 X2=X+L*(uPk[k].y/dn); vec2 p2=vec2(dot(X2,uPu[k]),dot(X2,uPv[k])); vec2 q2=clamp((p2-r.xy)/(r.zw-r.xy),0.,1.); float d2=(textureLod(uSdf,uPt[k].xy+q2*uPt[k].zw,0.).r-.5)*2.*uPk[k].x; v=min(v,smoothstep(-w,w,d2)); }
    vis*=mix(1.,v,uPk[k].z); } return vis; }`;
  var GILIB = `
uniform sampler2D uLS,uLB0,uLB1,uLC0,uLC1,uLC2; uniform vec4 uLK;      // sky set, two bounce sets, their colours; uLK: scaleS, scaleB0, scaleB1, blend
vec3 giAt(vec2 uv,vec3 n,vec3 T,vec3 B,vec3 N){ vec3 t=vec3(dot(n,T),dot(n,B),dot(n,N)); vec3 w=max(vec3(dot(t,RB0),dot(t,RB1),dot(t,RB2)),0.); w*=w; w/=w.x+w.y+w.z+1e-4;
  vec3 s=texture(uLS,uv).rgb; s*=s; float a=dot(s,w)*uLK.x; vec3 cS=texture(uLC0,uv).rgb*1.6;
  vec3 b0=texture(uLB0,uv).rgb; b0*=b0; vec3 b1=texture(uLB1,uv).rgb; b1*=b1; vec3 c0=texture(uLC1,uv).rgb*1.6,c1=texture(uLC2,uv).rgb*1.6;
  return (cS*a*uAmb.x+mix(c0*dot(b0,w)*uLK.y,c1*dot(b1,w)*uLK.z,uLK.w)*uAmb.y)*1.27; }`;
  var BRDF = `
float D_(float a2,float h){float d=(h*a2-h)*h+1.;return a2/(PI*d*d);} float G_(float a2,float v,float l){return .5/(l*sqrt(v*v*(1.-a2)+a2)+v*sqrt(l*l*(1.-a2)+a2)+1e-5);}
vec3 specSun(vec3 n,vec3 v,vec3 l,float r,vec3 f0){ vec3 h=normalize(v+l); float a=max(r*r,.0025),a2=a*a; float nl=sat(dot(n,l)),nv=max(dot(n,v),1e-3),nh=sat(dot(n,h)),lh=sat(dot(l,h)); vec3 F=f0+(1.-f0)*pow(1.-lh,5.); return F*(D_(a2,nh)*G_(a2,nv,nl)*nl); }
vec3 envF(vec3 f0,float r,float nv){ vec4 c0=vec4(-1.,-.0275,-.572,.022),c1=vec4(1.,.0425,1.04,-.04); vec4 q=r*c0+c1; float a=min(q.x*q.x,exp2(-9.28*nv))*q.x+q.y; vec2 ab=vec2(-1.04,1.04)*a+q.zw; return f0*ab.x+ab.y; }`;
  var ARCH_VS = `
layout(location=0) in vec3 aP; layout(location=1) in vec3 aN; layout(location=2) in vec2 aUV; layout(location=3) in uvec2 aM;
uniform vec3 uB0,uB1; uniform mat4 uVP; out vec3 vP; flat out vec3 vN; out vec2 vUV; flat out uvec2 vM;
void main(){ vec3 p=uB0+aP*uB1; vP=p; vN=normalize(aN); vUV=aUV; vM=aM; gl_Position=uVP*vec4(p,1.); }`;
  var ARCH_FS = `
in vec3 vP; flat in vec3 vN; in vec2 vUV; flat in uvec2 vM; out vec4 o;
uniform sampler2DArray uTA,uTN; uniform vec4 uJoin; uniform float uSlab; uniform vec4 uRefl; uniform vec3 uReflC;
` + COMMON + SUNLIB + GILIB + BRDF + `
struct Mt{ vec3 a; vec3 n; float r; float m; float ao; };
vec4 g_a,g_n; vec2 g_dx,g_dy;
void smp(vec2 st,float layer,vec2 dx,vec2 dy){ g_a=textureGrad(uTA,vec3(st,layer),dx,dy); g_n=textureGrad(uTN,vec3(st,layer),dx,dy); }
vec3 nmap(vec3 t,float k){ vec2 xy=(t.xy*2.-1.)*k; return vec3(xy,sqrt(max(1.-dot(xy,xy),.04))); }
// a drilled hole or a groove seen from the eye and lit by the sun: exact, no texture
vec4 hole(vec2 q,float R,float D,vec3 v,vec3 l,out float in_){ in_=0.; float r2=dot(q,q); if(r2>R*R||v.z<.02) return vec4(0.); in_=1.; vec2 e=-v.xy/v.z; vec2 b=q+e*D; if(dot(b,b)<R*R){ vec2 s=b+l.xy/max(l.z,.05)*D; float lit=l.z>.05&&dot(s,s)<R*R?1.:0.; return vec4(0.,0.,1.,lit*.9+.001); }
  float A=dot(e,e),B=dot(q,e),C=r2-R*R; float t=(-B+sqrt(max(B*B-A*C,0.)))/max(A,1e-6); vec2 p=q+e*t; vec3 n=vec3(-p/R,0.); vec2 s=p+l.xy/max(l.z,.05)*t; float lit=l.z>.05&&dot(s,s)<R*R*.995&&dot(n,l)>0.?1.:0.; return vec4(n,lit*.9+.001-.0005*t/D); }
void main(){ vec3 N=normalize(vN); uint m=vM.x; float ob=float(vM.y); vec3 V=normalize(uEye-vP); bool flat_=abs(N.y)>.707;
  vec3 T=flat_?vec3(1.,0.,0.):cross(vec3(0.,1.,0.),N); T=normalize(T-N*dot(T,N)); vec3 B=cross(N,T);
  vec3 U; vec2 uv; if(flat_){ U=vec3(1.,0.,0.); uv=vP.xz; } else if(abs(N.x)>abs(N.z)){ U=vec3(0.,0.,1.); uv=vP.zy; } else { U=vec3(1.,0.,0.); uv=vP.xy; }
  vec3 Wv=flat_?vec3(0.,0.,1.):vec3(0.,1.,0.); vec2 dx=dFdx(uv),dy=dFdy(uv); float px=max(length(dx),length(dy)); vec3 dPx=dFdx(vP),dPy=dFdy(vP);
  vec3 vt=vec3(dot(V,U),dot(V,Wv),dot(V,N)), lt=vec3(dot(uSun,U),dot(uSun,Wv),dot(uSun,N));
  vec4 big=textureLod(uNoise,uv*.071+ob*.137,0.), med=texture(uNoise,uv*.31+ob*.071);
  vec3 alb=vec3(.4); vec3 nt=vec3(0.,0.,1.); float rough=.8,metal=0.,ao=1.,sunK=1.; vec3 addN=vec3(0.); float hl=0.; vec4 hh=vec4(0.);
  if(m==0u){ const float BW=.128; float c=floor(uv.x/BW),f=uv.x/BW-c; float L=3.6; float yy=uv.y/L+hf(ivec2(c,ob),3); float r=floor(yy); ivec2 id=ivec2(int(c)+int(ob)*57,int(r)); float src=floor(hf(id,1)*16.);
      smp(vec2((src+f)/16.,uv.y/2.048+hf(id,2)),0.,dx/2.048,dy/2.048); alb=g_a.rgb*(1.+(hf(id,4)-.5)*.16); float j=abs(fract(yy)-.5)*L; j=L*.5-j; alb*=1.-.45*exp(-pow(j/max(.0022,px),2.))*min(1.,.0044/px); nt=nmap(g_n.rgb,1.15); rough=g_n.b;
      float lift=uv.y-uJoin.z; float lj=abs(fract(lift/2.72+.5)-.5)*2.72; alb*=1.-.30*exp(-pow(lj/max(.003,px),2.))*min(1.,.006/px); alb*=1.+(hf(ivec2(floor(lift/2.72),int(ob)),9)-.5)*.10; }
  else if(m==1u||m==13u){ vec2 g=m==13u?vec2(1.2,2.4):vec2(2.4,1.2); vec2 w=uv-uJoin.xy; ivec2 id=ivec2(floor(w/g)); vec2 f=w-vec2(id)*g; id+=int(ob)*31; vec2 of=vec2(hf(id,1),hf(id,2)); smp(uv/2.4+of,1.,dx/2.4,dy/2.4); alb=g_a.rgb*(1.+(hf(id,4)-.5)*.13); alb*=mix(vec3(1.),vec3(1.012,1.,.978),hf(id,5)*2.-1.); nt=nmap(g_n.rgb,1.); rough=g_n.b;
      vec2 e=min(f,g-f); float jd=min(e.x,e.y); bool vx=e.x<e.y; const float JW=.0045,JD=.006; float cov=min(1.,JW*2./px);
      if(px<.004&&jd<JW){ float q=vx?(f.x<g.x*.5?f.x:f.x-g.x):(f.y<g.y*.5?f.y:f.y-g.y); float ev=vx?vt.x:vt.y, lv=vx?lt.x:lt.y; float b=q-ev/max(vt.z,.05)*JD; if(abs(b)<JW){ sunK=abs(b+lv/max(lt.z,.05)*JD)<JW?1.:0.; ao=.45; } else { float sd=sign(-b); nt=vx?vec3(sd,0.,.05):vec3(0.,sd,.05); ao=.55; sunK=sd*lv>0.?.6:0.; } alb*=.86; }
      else { alb*=1.-.62*exp(-pow(jd/max(JW,px*.8),2.))*cov; alb*=1.-.10*exp(-jd/.02); }
      if(!flat_){ vec2 tg=m==13u?vec2(.6,.8):vec2(.8,.6); vec2 tf=(fract(w/tg)-.5)*tg; const float R=.0135,D=.017; float d=length(tf); alb*=1.-.16*exp(-pow(max(d-R,0.)/.012,2.)); if(px<.006){ hh=hole(tf,R,D,vt,lt,hl); if(hl>0.){ nt=hh.xyz; sunK=hh.w>.5?1.:0.; ao=nt.z>.5?.34:.42; alb*=.92; rough=.9; } } else alb*=1.-.75*smoothstep(R+px,R-px*.5,d)*min(1.,pow(R*2./px,2.)); } }
  else if(m==2u){ vec2 g=vec2(3.6,3.6); vec2 w=uv-uJoin.xy; ivec2 id=ivec2(floor(w/g)); vec2 f=w-vec2(id)*g; vec2 of=vec2(hf(id,1),hf(id,2)); smp(uv/3.2+of,2.,dx/3.2,dy/3.2); alb=g_a.rgb*(1.+(hf(id,4)-.5)*.10); nt=nmap(g_n.rgb,.9); rough=g_n.b; vec2 e=min(f,g-f); float jd=min(e.x,e.y); alb*=1.-.70*exp(-pow(jd/max(.0022,px*.7),2.))*min(1.,.0044/px); }
  else if(m==3u){ smp(uv/.8,3.,dx/.8,dy/.8); alb=g_a.rgb; nt=nmap(g_n.rgb,.8); rough=g_n.b; float yy=vP.y-uSlab; float ro=yy>-.225?-.052:-.398; vec2 q=vec2(mod(uv.x+(ro<-.2?.075:0.),.15)-.075,yy-ro); float d=length(q); const float R=.0095; float s=smoothstep(R+px*.6,R-px*.6,d); vec3 st=vec3(.44,.42,.40)*(1.+.35*sin(q.y*2600.)*step(px,.0006)); alb=mix(alb*(1.-.34*exp(-pow(max(d-R,0.)/.010,2.))*vec3(.7,.9,1.1)),st,s); metal=s*.9; rough=mix(rough,.34,s); }
  else if(m==4u){ alb=vec3(.42,.425,.43)*(.9+.2*med.b); metal=1.; rough=.34+.18*med.r; }
  else if(m==5u){ alb=vec3(.80,.43,.025)*(.86+.24*med.g); rough=.46+.2*med.r; }
  alb*=1.+(big.r-.5)*.20+(med.r-.5)*.08; alb*=1.-.13*smoothstep(.60,.86,big.g)*(flat_?.5:1.);
  float cav=1.; vec3 n=normalize(U*nt.x+Wv*nt.y+N*nt.z); if(dot(n,V)<.02) n=normalize(n+V*(.04-dot(n,V)));
  vec3 G=giAt(vUV,n,T,B,N)*ao; float nl=dot(N,uSun); float vis=0.; if(nl>.001){ vis=geoVis(vP,N); if(vis>0.) vis*=plateVis(vP,uSun,dPx,dPy,0.); vis*=smoothstep(.0,.06,nl)*sunK; }
  vec3 dif=alb*(1.-metal); vec3 f0=mix(vec3(.04),alb,metal); float nv=max(dot(n,V),.02);
  vec3 col=dif*(G+uSunC*vis*max(dot(n,uSun),0.)/PI); col+=uSunC*vis*specSun(n,V,uSun,rough,f0);
  vec3 R=reflect(-V,n); vec3 rc=R.y>0.?skyC(normalize(R+vec3(0.,.05,0.)))*uAmb.x:G*.35; float occ=sat(dot(G,vec3(.33))*3.2/(dot(rc,vec3(.33))+.02)); rc=mix(rc*occ,G,rough*rough);
  if(uRefl.w>0.&&m==2u){ float tt=(uRefl.x-vP.z)/min(R.z,-1e-3); vec3 Q=vP+R*tt; if(R.z<0.&&Q.y>0.&&Q.y<uRefl.y&&Q.x<uRefl.z){ float bl=tt*rough*.55; float lv=dot(vec3(0.,0.,1.),uSun)>0.?plateVis(Q,uSun,dPx,dPy,bl):0.; rc=uReflC*(vec3(.13,.17,.23)+uSunC*lv*max(uSun.z,0.)/PI); } }
  col+=rc*envF(f0,rough,nv)*ao; o=vec4(col,1.); }`;
  var SH_VS = `layout(location=0) in vec3 aP; uniform vec3 uB0,uB1,uSX,uSY,uSun,uShC; uniform vec4 uShS,uO; void main(){ vec3 q=uB0+aP*uB1-uShC; vec3 s=vec3(dot(q,uSX),dot(q,uSY),dot(q,uSun)); gl_Position=vec4(((s.xy-s.z*uO.xy)*uShS.xy+uO.zw)*2.,(.5-s.z*uShS.z)*2.-1.,1.); }`;
  var SH_FS = `void main(){}`;
  var WIND = `uniform float uT,uWind; vec3 sway(vec3 p,float w,float ph){ float a=sin(uT*.9+p.x*.6)+.5*sin(uT*1.7+p.z*1.1+1.3); vec3 d=vec3(a*.05+.02*sin(uT*3.1+ph),.012*sin(uT*2.3+ph*2.),.03*sin(uT*1.3+p.y)); return p+d*w*w*3.2*uWind; }`;
  var TRUNK_VS = `layout(location=0) in vec3 aP; layout(location=1) in vec3 aN; layout(location=2) in vec3 aU; uniform mat4 uVP; out vec3 vP,vN; out vec2 vU; ` + WIND + ` void main(){ vec3 p=sway(aP,aU.z,0.); vP=p; vN=aN; vU=aU.xy; gl_Position=uVP*vec4(p,1.); }`;
  var TRUNK_SH = `layout(location=0) in vec3 aP; layout(location=2) in vec3 aU; uniform vec3 uSX,uSY,uSun,uShC; uniform vec4 uShS,uO; ` + WIND + ` void main(){ vec3 q=sway(aP,aU.z,0.)-uShC; vec3 s=vec3(dot(q,uSX),dot(q,uSY),dot(q,uSun)); gl_Position=vec4(((s.xy-s.z*uO.xy)*uShS.xy+uO.zw)*2.,(.5-s.z*uShS.z)*2.-1.,1.); }`;
  var TRUNK_FS = `in vec3 vP,vN; in vec2 vU; out vec4 o; uniform vec3 uGnd;
` + COMMON + SUNLIB + BRDF + `
void main(){ vec3 N=normalize(vN),V=normalize(uEye-vP); vec4 a=texture(uNoise,vec2(vU.x*2.,vU.y*.55)), b=texture(uNoise,vec2(vU.x*6.,vU.y*1.7)); float cr=smoothstep(.38,.62,a.g*.6+b.g*.5); vec3 T=normalize(cross(vec3(0.,1.,0.),N)); vec3 n=normalize(N+T*(dFdx(cr)+dFdy(cr))*1.2+(vec3(a.r,b.r,b.b)-.5)*.7);
  vec3 alb=mix(vec3(.085,.070,.055),vec3(.30,.275,.235),cr)*(.8+.5*b.r); float vis=geoVis(vP,N); vec3 am=mix(uGnd,skyC(vec3(n.x*.3,.75,n.z*.3))*uAmb.x*1.6,n.y*.5+.5)*(.35+.4*cr); vec3 c=alb*(am+uSunC*vis*max(dot(n,uSun),0.)/PI); o=vec4(c,1.); }`;
  var LEAF_VS = `layout(location=0) in vec4 aA; layout(location=1) in vec4 aD; layout(location=2) in vec4 aE; uniform mat4 uVP; out vec3 vP,vN; flat out float vR; out float vS;
` + WIND + ` void main(){ int i=gl_VertexID%6; int k=i<3?i:(i==3?0:i==4?2:3); vec3 d=aD.xyz,n=aE.xyz; float L=aA.w,w=aD.w,ph=aE.w*40.; d=normalize(d+vec3(.10*sin(uT*2.7+ph),.14*sin(uT*3.3+ph*1.7),.10*cos(uT*2.9+ph))*uWind); vec3 b=cross(d,n)*L*.155; vec3 p=aA.xyz; vec3 m=p+d*L*.45; vec3 q=k==0?p:k==1?m+b+n*L*.035:k==2?p+d*L:m-b+n*L*.035; vS=k==1?1.:k==3?-1.:0.; q=sway(q,w,ph); vP=q; vN=n; vR=aE.w; gl_Position=uVP*vec4(q,1.); }`;
  var LEAF_SH = `layout(location=0) in vec4 aA; layout(location=1) in vec4 aD; layout(location=2) in vec4 aE; uniform vec3 uSX,uSY,uSun,uShC; uniform vec4 uShS,uO;
` + WIND + ` void main(){ int i=gl_VertexID%6; int k=i<3?i:(i==3?0:i==4?2:3); vec3 d=aD.xyz,n=aE.xyz; float L=aA.w,w=aD.w,ph=aE.w*40.; d=normalize(d+vec3(.10*sin(uT*2.7+ph),.14*sin(uT*3.3+ph*1.7),.10*cos(uT*2.9+ph))*uWind); vec3 b=cross(d,n)*L*.155; vec3 p=aA.xyz; vec3 m=p+d*L*.45; vec3 q0=k==0?p:k==1?m+b:k==2?p+d*L:m-b; vec3 q=sway(q0,w,ph)-uShC; vec3 s=vec3(dot(q,uSX),dot(q,uSY),dot(q,uSun)); gl_Position=vec4(((s.xy-s.z*uO.xy)*uShS.xy+uO.zw)*2.,(.5-s.z*uShS.z)*2.-1.,1.); }`;
  var LEAF_FS = `in vec3 vP,vN; flat in float vR; in float vS; out vec4 o; uniform vec3 uGnd,uTreeC;
` + COMMON + SUNLIB + BRDF + `
void main(){ vec3 V=normalize(uEye-vP),N=normalize(vN); float bk=dot(N,V)<0.?1.:0.; if(bk>.5) N=-N; vec3 top=mix(vec3(.060,.082,.034),vec3(.105,.128,.060),vR), und=vec3(.235,.26,.205); vec3 alb=mix(top,und,bk); alb*=1.-.18*smoothstep(.12,.0,abs(vS));
  float vis=geoVis(vP,N*.0+uSun*.02); float nl=dot(N,uSun); float ins=sat(length((vP-uTreeC)*vec3(1.,1.15,1.))/1.9); vec3 am=mix(uGnd,skyC(vec3(N.x*.3,.7,N.z*.3))*uAmb.x*1.5,N.y*.5+.5)*mix(.28,1.,ins*ins);
  vec3 c=alb*(am+uSunC*vis*max(nl,0.)/PI)+vec3(.20,.24,.05)*uSunC*vis*max(-nl,0.)/PI*.55; c+=uSunC*vis*specSun(N,V,uSun,.42,vec3(.045))*(1.-bk*.7); o=vec4(c,1.); }`;
  var SKY_FS = `in vec2 uv; out vec4 o; uniform vec3 uRx,uRy,uRz; uniform vec4 uFr; uniform float uSea,uT;
` + COMMON + `
vec3 seaC(vec3 d){ float t=(uSea-uEye.y)/min(d.y,-1e-5); vec3 P=uEye+d*t; vec2 p=P.xz; float lod=log2(max(t*.0011/max(-d.y,.004),1e-3)); vec2 w=vec2(0.); w+=(textureLod(uNoise,p*.006+vec2(uT*.0016,uT*.0007),max(0.,lod+1.6)).rg-.5)*.10; w+=(textureLod(uNoise,p*.031+vec2(-uT*.004,uT*.006),max(0.,lod+4.)).gb-.5)*.10; w+=(textureLod(uNoise,p*.17+vec2(uT*.012,-uT*.009),max(0.,lod+6.4)).br-.5)*.09;
  vec3 n=normalize(vec3(w.x,1.,w.y)); vec3 r=reflect(d,n); r.y=abs(r.y)+.045; r=normalize(r); float f=.02+.98*pow(1.-max(dot(-d,n),0.),5.); f*=.62; vec3 c=mix(vec3(.0035,.020,.036)*(uSunC.g*.55+.6),skyC(r)*uAmb.x,f); vec3 h=normalize(uSun-d); float s=pow(max(dot(n,h),0.),420.); c+=uSunC*s*.6*f; float hz=1.-exp(-t*.000075); vec3 fog=skyC(normalize(vec3(d.x,.012,d.z)))*uAmb.x*.93; return mix(c,fog,hz); }
void main(){ vec2 p=mix(uFr.xy,uFr.zw,uv); vec3 d=normalize(uRx*p.x+uRy*p.y-uRz); vec3 c; if(d.y<0.&&uSea>-900.) c=seaC(d); else { c=skyC(d)*uAmb.x; } o=vec4(c,1.); }`;
  var POST_FS = `in vec2 uv; out vec4 o; uniform sampler2D uC,uBl; uniform vec4 uG; uniform vec4 uCdl; uniform float uDi;
vec3 agxC(vec3 x){ vec3 x2=x*x,x4=x2*x2; return 15.5*x4*x2-40.14*x4*x+31.96*x4-6.868*x2*x+.4298*x2+.1191*x-.00232; }
vec3 agx(vec3 c){ const mat3 A=mat3(.856627153315983,.137318972929847,.11189821299995,.0951212405381588,.761241990602591,.0767994186031903,.0482516061458583,.101439036467562,.811302368396859); const mat3 B=mat3(1.1271005818144368,-.1413297634984383,-.14132976349843826,-.11060664309660323,1.157823702216272,-.11060664309660294,-.016493938717834573,-.016493938717834257,1.2519364065950405);
  const mat3 S=mat3(.6274,.0691,.0164,.3293,.9195,.0880,.0433,.0113,.8956), I=mat3(1.6605,-.1246,-.0182,-.5876,1.1329,-.1006,-.0728,-.0083,1.1187); c=A*(S*c); c=clamp((log2(max(c,1e-10))+12.47393)/(4.026069+12.47393),0.,1.); c=agxC(c); float l=dot(c,vec3(.2126,.7152,.0722)); c=pow(max(c*uCdl.x+uCdl.y,0.),vec3(uCdl.z)); c=l+(c-l)*uCdl.w; c=B*c; c=pow(max(c,0.),vec3(2.2)); return clamp(I*c,0.,1.); }
void main(){ vec3 c=textureLod(uC,uv,0.).rgb; c+=textureLod(uBl,uv,0.).rgb*uG.y; c*=uG.x; c=agx(c); c=mix(c*12.92,1.055*pow(max(c,0.),vec3(1./2.4))-.055,step(.0031308,c)); float n=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))); o=vec4(c+(n-.5)/255.*uDi,1.); }`;
  var DOWN_FS = `in vec2 uv; out vec4 o; uniform sampler2D uC; uniform vec4 uP; void main(){ vec2 e=uP.xy; vec3 c=textureLod(uC,uv,0.).rgb*4.; c+=textureLod(uC,uv+e*vec2(-1,-1),0.).rgb+textureLod(uC,uv+e*vec2(1,-1),0.).rgb+textureLod(uC,uv+e*vec2(-1,1),0.).rgb+textureLod(uC,uv+e*vec2(1,1),0.).rgb; c/=8.; if(uP.z>0.) c=min(c,vec3(uP.w)); o=vec4(c,1.); }`;
  var COPY_FS = `in vec2 uv; out vec4 o; uniform sampler2D uC; uniform float uK; void main(){ o=vec4(textureLod(uC,uv,0.).rgb,uK); }`;

  // src/engine.js
  var NL = 16;
  var rad = Math.PI / 180;
  var sunDir = (az, el) => {
    const a = az * rad, e = el * rad;
    return [-Math.sin(a) * Math.cos(e), Math.sin(e), Math.cos(a) * Math.cos(e)];
  };
  var inflate = async (b) => new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream("deflate"))).arrayBuffer());
  var Assets = class {
    constructor(buf) {
      const n = new DataView(buf).getUint32(0, true);
      this.ix = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, n)));
      this.buf = buf;
      this.base = 4 + n;
    }
    raw(k) {
      const e = this.ix[k];
      if (!e) throw new Error("asset " + k);
      return new Uint8Array(this.buf, this.base + e.o, e.n);
    }
    img(k, o = {}) {
      return createImageBitmap(new Blob([this.raw(k)], { type: "image/webp" }), { premultiplyAlpha: "none", colorSpaceConversion: "none", ...o });
    }
    zip(k) {
      return inflate(this.raw(k));
    }
  };
  var Engine = class {
    constructor(cv) {
      this.cv = cv;
      this.ok = !!initGL(cv);
      if (!this.ok) return;
      this.zones = {};
      this.sun = { az: 5, el: 60, col: [1, 0.87, 0.7], pow: 7 };
      this.q = { scale: 1, ms: 4 };
      this.time = 0;
      this.wind = 1;
      this.acc = 0;
      this.stats = {};
      this.programs();
    }
    programs() {
      const D = { NL };
      this.P = { arch: new Prog(ARCH_VS, ARCH_FS, D), sh: new Prog(SH_VS, SH_FS), trunk: new Prog(TRUNK_VS, TRUNK_FS, D), trunkSh: new Prog(TRUNK_SH, SH_FS), leaf: new Prog(LEAF_VS, LEAF_FS, D), leafSh: new Prog(LEAF_SH, SH_FS), sky: new Prog(QVS, SKY_FS), post: new Prog(QVS, POST_FS), down: new Prog(QVS, DOWN_FS), copy: new Prog(QVS, COPY_FS) };
    }
    noise() {
      const N = 256, d = new Uint8Array(N * N * 4);
      let s = 1;
      const r = () => (s = Math.imul(s ^ s >>> 15, 2246822519) + 2654435769 | 0, (s >>> 8 & 65535) / 65535);
      for (let c = 0; c < 4; c++) {
        const a = new Float32Array(N * N);
        let amp = 1, tot = 0;
        for (let o = 0; o < 6; o++) {
          const G = 4 << o;
          if (G > N) break;
          const g = new Float32Array(G * G);
          for (let i = 0; i < G * G; i++) g[i] = r();
          const k = G / N;
          for (let y = 0; y < N; y++) {
            const fy = y * k, y0 = fy | 0, ty = fy - y0, sy = ty * ty * (3 - 2 * ty), y1 = (y0 + 1) % G;
            for (let x = 0; x < N; x++) {
              const fx = x * k, x0 = fx | 0, tx = fx - x0, sx = tx * tx * (3 - 2 * tx), x1 = (x0 + 1) % G;
              a[y * N + x] += amp * ((g[y0 * G + x0] * (1 - sx) + g[y0 * G + x1] * sx) * (1 - sy) + (g[y1 * G + x0] * (1 - sx) + g[y1 * G + x1] * sx) * sy);
            }
          }
          tot += amp;
          amp *= 0.56;
        }
        let lo = 1e9, hi = -1e9;
        for (const v of a) {
          if (v < lo) lo = v;
          if (v > hi) hi = v;
        }
        for (let i = 0; i < N * N; i++) d[i * 4 + c] = 255 * (a[i] - lo) / (hi - lo);
      }
      this.tNoise = tex2D("rgba8", N, N, d, { mip: 1, rep: 1 });
    }
    async base(A) {
      this.A = A;
      this.noise();
      const lut = new Uint16Array((await A.zip("sky")).buffer);
      const t = gl.createTexture();
      gl.activeTexture(gl.TEXTURE15);
      gl.bindTexture(gl.TEXTURE_3D, t);
      gl.texStorage3D(gl.TEXTURE_3D, 1, gl.RGBA16F, 64, 64, 8);
      gl.texSubImage3D(gl.TEXTURE_3D, 0, 0, 0, 0, 64, 64, 8, gl.RGBA, gl.HALF_FLOAT, lut);
      for (const [a, b] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_R, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_3D, a, b);
      this.tSky = t;
      const at = A.ix.atlas, im = await A.img("atlas");
      this.tSdf = tex2D("rgba8", at.w, at.H, null);
      gl.activeTexture(gl.TEXTURE15);
      gl.bindTexture(gl.TEXTURE_2D, this.tSdf);
      gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, 0, gl.RGBA, gl.UNSIGNED_BYTE, im);
      const N = ["board", "panel", "floor", "cut"];
      this.tA = texArray("srgb8", 2048, 2048, N.length, { mip: 1, rep: 1, aniso: 1 });
      this.tN = texArray("rgba8", 2048, 2048, N.length, { mip: 1, rep: 1, aniso: 1 });
      for (let i = 0; i < N.length; i++) {
        const [a, n] = await Promise.all([A.img(`t:${N[i]}:a`, { imageOrientation: "flipY" }), A.img(`t:${N[i]}:n`, { imageOrientation: "flipY" })]);
        upLayer(this.tA, "srgb8", i, a, false);
        upLayer(this.tN, "rgba8", i, n, false);
        a.close();
        n.close();
      }
      genMips(this.tA);
      genMips(this.tN);
      this.off = [];
      const R = Math.tan(0.265 * rad);
      for (let i = 0; i < NL; i++) {
        let r, a;
        if (i < 4) {
          r = 0.98;
          a = i * Math.PI / 2 + 0.4;
        } else {
          r = Math.sqrt((i - 4 + 0.5) / (NL - 4)) * 0.96;
          a = (i - 4) * 2.39996;
        }
        this.off.push([Math.cos(a) * r * R, Math.sin(a) * r * R, i * 0.618 % 1 - 0.5, i * 0.382 % 1 - 0.5]);
      }
      const SZ = this.shSize = window.__shsize || 2048;
      this.tSh = gl.createTexture();
      const T = gl.TEXTURE_2D_ARRAY;
      gl.activeTexture(gl.TEXTURE15);
      gl.bindTexture(T, this.tSh);
      gl.texStorage3D(T, 1, gl.DEPTH_COMPONENT16, SZ, SZ, NL);
      for (const [a, b] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], [gl.TEXTURE_COMPARE_MODE, gl.COMPARE_REF_TO_TEXTURE], [gl.TEXTURE_COMPARE_FUNC, gl.LEQUAL]]) gl.texParameteri(T, a, b);
      this.shFb = [];
      for (let i = 0; i < NL; i++) {
        const f = gl.createFramebuffer();
        gl.bindFramebuffer(gl.FRAMEBUFFER, f);
        gl.framebufferTextureLayer(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, this.tSh, 0, i);
        gl.drawBuffers([gl.NONE]);
        this.shFb.push(f);
      }
      this.black = tex2D("rgba8", 1, 1, new Uint8Array([0, 0, 0, 255]));
    }
    async mesh(k) {
      const e = this.A.ix["g:" + k], b = await this.A.zip("g:" + k), vao = gl.createVertexArray();
      gl.bindVertexArray(vao);
      const vb = gl.createBuffer();
      gl.bindBuffer(gl.ARRAY_BUFFER, vb);
      gl.bufferData(gl.ARRAY_BUFFER, b.subarray(0, e.nv * 20), gl.STATIC_DRAW);
      gl.enableVertexAttribArray(0);
      gl.vertexAttribPointer(0, 3, gl.UNSIGNED_SHORT, true, 20, 0);
      gl.enableVertexAttribArray(1);
      gl.vertexAttribPointer(1, 3, gl.BYTE, true, 20, 8);
      gl.enableVertexAttribArray(2);
      gl.vertexAttribPointer(2, 2, gl.UNSIGNED_SHORT, true, 20, 12);
      gl.enableVertexAttribArray(3);
      gl.vertexAttribIPointer(3, 2, gl.UNSIGNED_BYTE, 20, 16);
      const ib = gl.createBuffer();
      gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, ib);
      gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, b.subarray(e.nv * 20), gl.STATIC_DRAW);
      gl.bindVertexArray(null);
      return { vao, n: e.ni, t: e.i32 ? gl.UNSIGNED_INT : gl.UNSIGNED_SHORT, lo: e.lo, sz: e.sz };
    }
    async lights(k, keys) {
      const get = async (t) => {
        const im = await this.A.img(t);
        const x = tex2D("rgba8", im.width, im.height, im);
        return x;
      };
      const L = { S: await get(`l:${k}:S`), cS: await get(`c:${k}:S`), mS: this.A.ix[`l:${k}:S`].M, B: [] };
      for (let i = 0; i < keys.length; i++) L.B.push({ t: await get(`l:${k}:B${i}`), c: await get(`c:${k}:B${i}`), M: this.A.ix[`l:${k}:B${i}`].M, el: keys[i][1], az: keys[i][0] });
      return L;
    }
    async tree() {
      const e = this.A.ix.trunk, b = await this.A.zip("trunk");
      const t = {};
      t.vao = gl.createVertexArray();
      gl.bindVertexArray(t.vao);
      let vb = gl.createBuffer();
      gl.bindBuffer(gl.ARRAY_BUFFER, vb);
      gl.bufferData(gl.ARRAY_BUFFER, b.subarray(0, e.nv * 36), gl.STATIC_DRAW);
      for (let i = 0; i < 3; i++) {
        gl.enableVertexAttribArray(i);
        gl.vertexAttribPointer(i, 3, gl.FLOAT, false, 36, i * 12);
      }
      const ib = gl.createBuffer();
      gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, ib);
      gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, b.subarray(e.nv * 36), gl.STATIC_DRAW);
      t.n = e.ni;
      const l = await this.A.zip("leaves");
      t.lv = gl.createVertexArray();
      gl.bindVertexArray(t.lv);
      vb = gl.createBuffer();
      gl.bindBuffer(gl.ARRAY_BUFFER, vb);
      gl.bufferData(gl.ARRAY_BUFFER, l, gl.STATIC_DRAW);
      for (let i = 0; i < 3; i++) {
        gl.enableVertexAttribArray(i);
        gl.vertexAttribPointer(i, 4, gl.HALF_FLOAT, false, 24, i * 8);
        gl.vertexAttribDivisor(i, 1);
      }
      t.ln = this.A.ix.leaves.n_;
      gl.bindVertexArray(null);
      return t;
    }
    resize(w, h) {
      this.W = w;
      this.H = h;
      const s = this.q.scale, rw = Math.round(w * s), rh = Math.round(h * s);
      if (this.cv.width !== w || this.cv.height !== h) {
        this.cv.width = w;
        this.cv.height = h;
      }
      if (!this.rt) this.rt = new RT(rw, rh, "rgba16f", { samples: this.q.ms, depth: 1 });
      else this.rt.resize(rw, rh);
      if (!this.ac) this.ac = new RT(rw, rh, "rgba16f");
      else this.ac.resize(rw, rh);
      this.bl = this.bl || [];
      for (let i = 0; i < 4; i++) {
        const a = Math.max(2, rw >> i + 2), b = Math.max(2, rh >> i + 2);
        if (!this.bl[i]) this.bl[i] = new RT(a, b, "rgba16f");
        else this.bl[i].resize(a, b);
      }
      this.acc = 0;
    }
    setSun(az, el) {
      this.sun.az = az;
      this.sun.el = el;
      this.L = sunDir(az, el);
      const up = Math.abs(this.L[1]) > 0.99 ? [0, 0, 1] : [0, 1, 0];
      this.SX = V.norm(V.cross(up, this.L));
      this.SY = V.cross(this.L, this.SX);
    }
    shUni(z) {
      const s = z.shadow, sz = this.shSize;
      return { uSun: this.L, uSX: this.SX, uSY: this.SY, uShC: s.c, uShS: [0.5 / s.h[0], 0.5 / s.h[1], 0.5 / s.h[2], Math.max(s.h[0], s.h[1]) * 2 / sz * 1.4] };
    }
    shadows(z, layers) {
      gl.enable(gl.DEPTH_TEST);
      gl.depthFunc(gl.LEQUAL);
      gl.disable(gl.CULL_FACE);
      gl.viewport(0, 0, this.shSize, this.shSize);
      gl.enable(gl.POLYGON_OFFSET_FILL);
      gl.polygonOffset(1.5, 3);
      const U = this.shUni(z), tx = 1 / this.shSize;
      for (const i of layers) {
        gl.bindFramebuffer(gl.FRAMEBUFFER, this.shFb[i]);
        gl.clear(gl.DEPTH_BUFFER_BIT);
        const o = this.off[i], uO = [o[0], o[1], o[2] * tx, o[3] * tx];
        const p = this.P.sh.use().set({ ...U, uO });
        for (const m of z.cast) {
          p.set({ uB0: m.lo, uB1: m.sz });
          gl.bindVertexArray(m.vao);
          gl.drawElements(gl.TRIANGLES, m.n, m.t, 0);
        }
        if (z.tree) {
          const T = this.trees;
          this.P.trunkSh.use().set({ ...U, uO, uT: this.time, uWind: this.wind });
          gl.bindVertexArray(T.vao);
          gl.drawElements(gl.TRIANGLES, T.n, gl.UNSIGNED_SHORT, 0);
          this.P.leafSh.use().set({ ...U, uO, uT: this.time, uWind: this.wind });
          gl.bindVertexArray(T.lv);
          gl.drawArraysInstanced(gl.TRIANGLES, 0, 6, T.ln);
        }
      }
      gl.disable(gl.POLYGON_OFFSET_FILL);
    }
    cam(c, jx = 0, jy = 0) {
      const t = Math.tan(c.fov * rad / 2), a = this.W / this.H, n = c.near || 0.05, f = 9e3, s = c.shift || 0;
      const T = t * (1 + 2 * s), B = -t * (1 - 2 * s), r = t * a;
      const ox = jx * 2 * r / this.rt.w, oy = jy * (T - B) / this.rt.h;
      const fr = [-r + ox, B + oy, r + ox, T + oy];
      const v = view(c.eye, c.dir, c.up || [0, 1, 0]);
      return { vp: mul4(frustum(fr[0] * n, fr[2] * n, fr[1] * n, fr[3] * n, n, f), v), fr, rx: [v[0], v[4], v[8]], ry: [v[1], v[5], v[9]], rz: [v[2], v[6], v[10]] };
    }
    common(c) {
      const s = this.sun;
      return { uEye: c.eye, uSun: this.L, uSunC: V.mul(s.col, s.pow), uSky: 0, uNoise: this.tNoise, uAmb: [this.amb || 1, this.bnc || 1, 0, 0] };
    }
    scene(c, C, list) {
      const cm = this.common(c);
      for (const z of list) {
        const g = z.gi, L = z.lm;
        let k = 0, i0 = 0, i1 = 0;
        if (L.B.length > 1) {
          const e = this.sun.el;
          while (i1 < L.B.length - 1 && L.B[i1].el < e) i1++;
          i0 = Math.max(0, i1 - 1);
          k = i0 === i1 ? 0 : Math.min(1, Math.max(0, (e - L.B[i0].el) / (L.B[i1].el - L.B[i0].el)));
        }
        const p = this.P.arch.use().set({ ...cm, ...this.shUni(z), uVP: C.vp, uSh: this.tSh, uOff: this.offU, uSdf: this.tSdf, uTA: this.tA, uTN: this.tN, uJoin: z.join || [0, 0, 0, 0], uSlab: z.slab || 0, uRefl: z.refl || [0, 0, 0, 0], uReflC: z.reflC || [0.4, 0.39, 0.37], uPn: z.plates.length, ...z.pu });
        for (const m of z.draw) {
          const l = m.lm || L;
          p.set({ uB0: m.lo, uB1: m.sz, uLS: l.S, uLC0: l.cS, uLB0: l.B[i0].t, uLB1: l.B[i1].t, uLC1: l.B[i0].c, uLC2: l.B[i1].c, uLK: [l.mS, l.B[i0].M, l.B[i1].M, k] });
          gl.bindVertexArray(m.vao);
          gl.drawElements(gl.TRIANGLES, m.n, m.t, 0);
        }
        if (z.tree) {
          const T = this.trees, u = { ...cm, ...this.shUni(z), uVP: C.vp, uSh: this.tSh, uOff: this.offU, uSdf: this.tSdf, uPn: 0, uT: this.time, uWind: this.wind, uGnd: z.gnd, uTreeC: z.treeC };
          this.P.trunk.use().set(u);
          gl.bindVertexArray(T.vao);
          gl.drawElements(gl.TRIANGLES, T.n, gl.UNSIGNED_SHORT, 0);
          this.P.leaf.use().set(u);
          gl.bindVertexArray(T.lv);
          gl.drawArraysInstanced(gl.TRIANGLES, 0, 6, T.ln);
        }
      }
      this.sky3d();
      gl.depthFunc(gl.LEQUAL);
      this.P.sky.use().set({ ...cm, uRx: C.rx, uRy: C.ry, uRz: C.rz, uFr: C.fr, uSea: c.sea ?? -42, uT: this.time });
      this.sky3d(this.P.sky);
      quad();
    }
    sky3d(p) {
      for (const q2 of p ? [p] : [this.P.arch, this.P.trunk, this.P.leaf]) if (q2.ready && q2.u.uSky) {
        gl.activeTexture(gl.TEXTURE0 + q2.u.uSky.unit);
        gl.bindTexture(gl.TEXTURE_3D, this.tSky);
      }
    }
    bindSky(p) {
      p.fin();
      const e = p.u.uSky;
      if (e) {
        gl.useProgram(p.p);
        gl.uniform1i(e.loc, 14);
      }
    }
    frame(c, list, o = {}) {
      if (!this.offU) {
        this.offU = new Float32Array(NL * 4);
      }
      const tx = 1 / this.shSize;
      this.off.forEach((q2, i) => this.offU.set([q2[0], q2[1], q2[2] * tx, q2[3] * tx], i * 4));
      gl.activeTexture(gl.TEXTURE14);
      gl.bindTexture(gl.TEXTURE_3D, this.tSky);
      const jx = o.jx || 0, jy = o.jy || 0, C = this.cam(c, jx, jy);
      this.rt.bind();
      gl.enable(gl.DEPTH_TEST);
      gl.depthMask(true);
      gl.depthFunc(gl.LEQUAL);
      gl.clearColor(0, 0, 0, 1);
      gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
      this.scene(c, C, list);
      this.rt.resolve();
      gl.disable(gl.DEPTH_TEST);
      let src = this.rt.t;
      if (o.acc) {
        const n = this.acc;
        gl.bindFramebuffer(gl.FRAMEBUFFER, this.ac.fb);
        gl.viewport(0, 0, this.ac.w, this.ac.h);
        if (n > 0) {
          gl.enable(gl.BLEND);
          gl.blendFuncSeparate(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA, gl.ONE, gl.ZERO);
        }
        this.P.copy.use().set({ uC: src, uK: 1 / (n + 1) });
        quad();
        gl.disable(gl.BLEND);
        this.acc++;
        src = this.ac.t;
      }
      this.post(src, c);
    }
    post(src, c) {
      let s = src, w = this.rt.w, h = this.rt.h;
      for (let i = 0; i < 4; i++) {
        const b = this.bl[i];
        b.bind();
        this.P.down.use().set({ uC: s, uP: [1 / w, 1 / h, i ? 0 : 1, 30] });
        quad();
        s = b.t;
        w = b.w;
        h = b.h;
      }
      gl.bindFramebuffer(gl.FRAMEBUFFER, null);
      gl.viewport(0, 0, this.W, this.H);
      this.P.post.use().set({ uC: src, uBl: this.bl[3].t, uG: [Math.pow(2, c.ev ?? 0.8), c.bloom ?? 0.025, 0, 0], uCdl: c.cdl || [1, 0, 1.12, 1.12], uDi: 1 });
      quad();
    }
  };
  function plateUni(ix, plates) {
    const n = 6, f = (k, d) => {
      const a = new Float32Array(n * k);
      plates.forEach((p, i) => a.set(d(p), i * k));
      return a;
    };
    return { uPo: f(3, (p) => p.o), uPu: f(3, (p) => p.u), uPv: f(3, (p) => p.v), uPw: f(3, (p) => p.w), uPr: f(4, (p) => ix["s:" + p.s].rect), uPt: f(4, (p) => {
      const e = ix["s:" + p.s].at;
      return e;
    }), uPk: f(4, (p) => [ix["s:" + p.s].rng, p.th || 0, p.on ?? 1, p.soft ?? 1]) };
  }

  // src/dev_hero.js
  var q = new URLSearchParams(location.search);
  window.__keep = 1;
  window.__shsize = +(q.get("sh") || 1024);
  (async () => {
    const A = new Assets(await (await fetch("assets.bin")).arrayBuffer());
    const cv = document.querySelector("canvas");
    const E = new Engine(cv);
    await E.base(A);
    for (const k in E.P) E.P[k].fin();
    for (const k of ["arch", "trunk", "leaf", "sky"]) E.bindSky(E.P[k]);
    E.trees = await E.tree();
    const K = [[-14, 38], [5, 60], [14, 72]];
    const lm = await E.lights("a1", K);
    const g = await E.mesh("a1"), pl = await E.mesh("a1_plate");
    pl.lm = { ...lm, S: lm.S };
    const H = 6.3, ZW = -5, D0 = 1.05, CAPD = 2.15;
    const plates = [{ s: "hero", o: [0, H, ZW + D0 + CAPD], u: [1, 0, 0], v: [0, 0, -1], w: [0, 1, 0], th: 0.06 }];
    const z = { name: "a1", lm, draw: [g], cast: [g], tree: 1, plates, pu: plateUni(A.ix, plates), shadow: { c: [1, 2.6, -4], h: [17, 9.5, 16] }, join: [0.4, 0, 0, 0], slab: 0, gnd: [0.55, 0.5, 0.43], treeC: [10.2, 3.1, -7.2], refl: [ZW, 6.3, 7.2, 1] };
    window.Z = z;
    window.E = E;
    const W = +(q.get("w") || 756), HH = +(q.get("h") || 414);
    E.q.scale = 1;
    E.q.ms = +(q.get("ms") || 1);
    E.resize(W, HH);
    const cam = { eye: [0, 1.84, 7.6], dir: [0, 0, -1], fov: 53.13, shift: 0.18, ev: +(q.get("ev") || 0.8) };
    window.shot = (az, el, n = 1, t = 0) => {
      E.time = t;
      E.setSun(az, el);
      E.shadows(z, [...Array(16).keys()]);
      E.acc = 0;
      let j = 0;
      for (let i = 0; i < n; i++) {
        const h = (k, b) => {
          let f = 1, r = 0;
          while (k > 0) {
            f /= b;
            r += f * (k % b);
            k = Math.floor(k / b);
          }
          return r;
        };
        E.frame(cam, [z], { acc: n > 1, jx: n > 1 ? h(i + 1, 2) - 0.5 : 0, jy: n > 1 ? h(i + 1, 3) - 0.5 : 0 });
      }
      gl.finish();
      return gl.getError();
    };
    window.cam = cam;
    const s = (q.get("sun") || "5,60").split(",").map(Number);
    const e = shot(s[0], s[1], +(q.get("n") || 1));
    document.title = "ready " + e;
  })().catch((e) => {
    console.error("FAIL", e.message, e.stack);
    document.title = "fail";
  });
})();
