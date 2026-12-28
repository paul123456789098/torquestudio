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
  var HEAD = "#version 300 es\nprecision highp float;precision highp int;precision highp sampler2DArray;precision highp sampler2DArrayShadow;precision highp sampler2D;precision highp samplerCube;precision highp sampler3D;\n";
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
          case gl.SAMPLER_3D:
            gl.activeTexture(gl.TEXTURE0 + e.unit);
            gl.bindTexture(gl.TEXTURE_3D, v);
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
const float PI=3.14159265; const vec3 RB0=vec3(-.40824829,.70710678,.57735027),RB1=vec3(-.40824829,-.70710678,.57735027),RB2=vec3(.81649658,0.,.57735027); const vec3 LUM=vec3(.2126,.7152,.0722);
uniform vec3 uEye,uSun,uSunC; uniform vec4 uAmb;            // direction to the sun, its colour x strength; uAmb: sky gain, bounce gain, env on, spare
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
uniform sampler2DArrayShadow uSh; uniform vec3 uSX,uSY,uShC; uniform vec4 uShS; uniform vec4 uOff[NL]; uniform int uNL;
#ifdef TWOSH
uniform sampler2DArrayShadow uSh2; uniform vec3 uShC2; uniform vec4 uShS2;
#endif
#define NP 8
uniform int uPn; uniform sampler2D uSdf; uniform vec3 uPo[NP],uPu[NP],uPv[NP],uPw[NP]; uniform vec4 uPr[NP],uPt[NP],uPk[NP]; uniform vec2 uPf[NP];   // plate: point, dual text axes, normal, rect in metres, rect in atlas, (range, thickness, on, soft), (solid margin, 1 = the margin ends in free air)
float shBox(sampler2DArrayShadow T,vec3 P,vec3 N,vec3 C,vec4 S,out float in_){ vec3 q=P-C+N*S.w; vec3 s=vec3(dot(q,uSX),dot(q,uSY),dot(q,uSun)); float z=.5-s.z*S.z; vec2 b=s.xy*S.xy; in_=0.; if(max(abs(b.x),abs(b.y))>.496||z>1.) return 1.; in_=1.; z=max(z,0.);
  float a=0.; for(int i=0;i<4;i++){ vec4 o=uOff[i]; a+=texture(T,vec4((s.xy-s.z*o.xy)*S.xy+.5+o.zw,float(i),z)); }
  if(a<.004||a>3.996) return a*.25; for(int i=4;i<NL;i++){ if(i>=uNL) break; vec4 o=uOff[i]; a+=texture(T,vec4((s.xy-s.z*o.xy)*S.xy+.5+o.zw,float(i),z)); } return a/float(uNL); }
float geoVis(vec3 P,vec3 N){ float in_; float v=shBox(uSh,P,N,uShC,uShS,in_);
#ifdef TWOSH
  if(in_<.5) v=shBox(uSh2,P,N,uShC2,uShS2,in_);
#endif
  return v; }
float sdf(vec2 q,int k){ return (textureLod(uSdf,uPt[k].xy+q*uPt[k].zw,0.).r-.5)*2.*uPk[k].x; }
float plateVis(vec3 P,vec3 L,vec3 px,vec3 py,float blur){ float vis=1.; for(int k=0;k<uPn;k++){ if(uPk[k].z<.001) continue; float dn=dot(L,uPw[k]); if(abs(dn)<1e-3) continue; float t=dot(uPo[k]-P,uPw[k])/dn; if(t<0.) continue; vec3 X=P+L*t-uPo[k]; vec2 p=vec2(dot(X,uPu[k]),dot(X,uPv[k])); vec4 r=uPr[k]; float mg=uPf[k].x; float w0=.5*(t*.0093*uPk[k].w+blur); float ex=mg+(uPf[k].y>.5?w0*2.+.02:0.); if(p.x<r.x-ex||p.y<r.y-ex||p.x>r.z+ex||p.y>r.w+ex) continue;
    vec3 dX=px-L*(dot(px,uPw[k])/dn), dY=py-L*(dot(py,uPw[k])/dn); float aa=.5*max(length(vec2(dot(dX,uPu[k]),dot(dX,uPv[k]))),length(vec2(dot(dY,uPu[k]),dot(dY,uPv[k]))));
    float w=w0+aa; vec2 q=clamp((p-r.xy)/(r.zw-r.xy),0.,1.); float v=smoothstep(-w,w,sdf(q,k));
    if(uPk[k].y>0.){ vec3 X2=X+L*(uPk[k].y/dn); vec2 p2=vec2(dot(X2,uPu[k]),dot(X2,uPv[k])); vec2 q2=clamp((p2-r.xy)/(r.zw-r.xy),0.,1.); v=min(v,smoothstep(-w,w,sdf(q2,k))); }
    if(uPf[k].y>.5){ vec2 c=abs(p-(r.xy+r.zw)*.5)-(r.zw-r.xy)*.5-mg; float d=length(max(c,0.))+min(max(c.x,c.y),0.); v=max(v,smoothstep(-w,w,d)); }
    vis*=mix(1.,v,uPk[k].z); } return vis; }`;
  var GILIB = `
#ifdef LM
uniform sampler2DArray uL,uLC; uniform vec4 uLK; uniform vec3 uLI;      // light sets x 3 directions, their colours; uLK: scale of the sky set, of two bounce sets, blend; uLI: layers of the two bounce sets
vec3 giAt(vec2 uv,vec3 n,vec3 T,vec3 B,vec3 N){ vec3 t=vec3(dot(n,T),dot(n,B),dot(n,N)); vec3 w=max(vec3(dot(t,RB0),dot(t,RB1),dot(t,RB2)),0.); w*=w; w/=w.x+w.y+w.z+1e-4;
  vec3 s=texture(uL,vec3(uv,0.)).rgb; s*=s; vec3 cS=texture(uLC,vec3(uv,0.)).rgb*1.6; vec3 b0=texture(uL,vec3(uv,uLI.x)).rgb; b0*=b0; vec3 b1=texture(uL,vec3(uv,uLI.y)).rgb; b1*=b1; vec3 c0=texture(uLC,vec3(uv,uLI.x)).rgb*1.6,c1=texture(uLC,vec3(uv,uLI.y)).rgb*1.6;
  return (cS*dot(s,w)*uLK.x*uAmb.x+mix(c0*dot(b0,w)*uLK.y,c1*dot(b1,w)*uLK.z,uLK.w)*uAmb.y)*1.27; }
#endif
#ifdef PROBE
uniform highp sampler3D uPb; uniform vec3 uPA,uPB,uPN; uniform vec3 uPI;       // grid box, counts, (set0,set1,blend)
vec3 pbS(vec3 c,float set,float dir){ return textureLod(uPb,vec3((clamp(c.x,.5,uPN.x-.5)+set*uPN.x)/(uPN.x*4.),clamp(c.y,.5,uPN.y-.5)/uPN.y,(clamp(c.z,.5,uPN.z-.5)+dir*uPN.z)/(uPN.z*6.)),0.).rgb; }
vec3 probe(vec3 P,vec3 n){ vec3 c=(P-uPA)/(uPB-uPA)*(uPN-1.)+.5; vec3 w=n*n; vec3 d=vec3(n.x>0.?0.:1.,n.y>0.?2.:3.,n.z>0.?4.:5.); vec3 r=vec3(0.);
  r+=(pbS(c,0.,d.x)*uAmb.x+mix(pbS(c,uPI.x,d.x),pbS(c,uPI.y,d.x),uPI.z)*uAmb.y)*w.x; r+=(pbS(c,0.,d.y)*uAmb.x+mix(pbS(c,uPI.x,d.y),pbS(c,uPI.y,d.y),uPI.z)*uAmb.y)*w.y; r+=(pbS(c,0.,d.z)*uAmb.x+mix(pbS(c,uPI.x,d.z),pbS(c,uPI.y,d.z),uPI.z)*uAmb.y)*w.z; return r*1.27; }
#endif
#ifdef AMB6
uniform vec3 uA6[6]; vec3 amb6(vec3 n){ vec3 w=n*n; return (uA6[n.x>0.?0:1]*w.x+uA6[n.y>0.?2:3]*w.y+uA6[n.z>0.?4:5]*w.z)*1.27; }
#endif
`;
  var BRDF = `
float D_(float a2,float h){float d=(h*a2-h)*h+1.;return a2/(PI*d*d);} float G_(float a2,float v,float l){return .5/(l*sqrt(v*v*(1.-a2)+a2)+v*sqrt(l*l*(1.-a2)+a2)+1e-5);}
vec3 specSun(vec3 n,vec3 v,vec3 l,float r,vec3 f0){ vec3 h=normalize(v+l); float a=max(r*r,.0025),a2=a*a; float nl=sat(dot(n,l)),nv=max(dot(n,v),1e-3),nh=sat(dot(n,h)),lh=sat(dot(l,h)); vec3 F=f0+(1.-f0)*pow(1.-lh,5.); return F*(D_(a2,nh)*G_(a2,nv,nl)*nl); }
vec3 envF(vec3 f0,float r,float nv){ vec4 c0=vec4(-1.,-.0275,-.572,.022),c1=vec4(1.,.0425,1.04,-.04); vec4 q=r*c0+c1; float a=min(q.x*q.x,exp2(-9.28*nv))*q.x+q.y; vec2 ab=vec2(-1.04,1.04)*a+q.zw; return f0*ab.x+ab.y; }
uniform samplerCube uEnv; uniform vec3 uEP,uEA,uEB; uniform float uEL;       // captured surroundings, box corrected
vec3 envC(vec3 P,vec3 R,float r){ vec3 a=(uEA-P)/R,b=(uEB-P)/R,m=max(a,b); float f=max(min(min(m.x,m.y),m.z),0.); vec3 d=P+R*f-uEP; return textureLod(uEnv,d,uEL*sqrt(r)*.92).rgb; }`;
  var ARCH_VS = `
layout(location=0) in vec3 aP; layout(location=1) in vec3 aN; layout(location=2) in vec2 aUV; layout(location=3) in uvec2 aM;
uniform vec3 uB0,uB1; uniform mat4 uVP; out vec3 vP; out vec3 vN; out vec2 vUV; flat out uvec2 vM;
#ifdef MODEL
uniform mat3 uR; uniform vec4 uT; out vec3 vO; out vec3 vON;
#endif
void main(){ vec3 p=uB0+aP*uB1; vec3 n=aN;
#ifdef MODEL
  vO=p; vON=n; p=uR*p*uT.w+uT.xyz; n=uR*n;
#endif
  vP=p; vN=n; vUV=aUV; vM=aM; gl_Position=uVP*vec4(p,1.); }`;
  var ARCH_FS = `
in vec3 vP; in vec3 vN; in vec2 vUV; flat in uvec2 vM; out vec4 o;
#ifdef MODEL
in vec3 vO; in vec3 vON; uniform mat3 uR;
#define AMB6
#endif
uniform sampler2DArray uTA,uTN,uTa,uTn; uniform vec4 uJoin; uniform float uSlab; uniform vec4 uRefl; uniform vec3 uReflC;
` + COMMON + SUNLIB + GILIB + BRDF + `
#ifdef PAINT
uniform sampler2D uPaint; uniform int uQn; uniform vec3 uQo[3],uQu[3],uQv[3],uQc[3]; uniform vec4 uQt[3];       // painted text: corner, axes / size, colour, (atlas u0,v0,du,dv)
#endif
#ifdef AGE
uniform float uAge; uniform vec4 uAx;         // years; wall: right edge x, top y, centre x, floor y
#endif
#ifdef HOLE
uniform vec4 uHo;                           // plate index, wall front z, thickness, on
#endif
vec4 g_a,g_n; vec2 g_dx,g_dy;
void smpA(vec2 st,float L,vec2 dx,vec2 dy){ g_a=textureGrad(uTA,vec3(st,L),dx,dy); g_n=textureGrad(uTN,vec3(st,L),dx,dy); }
void smpB(vec2 st,float L,vec2 dx,vec2 dy){ g_a=textureGrad(uTa,vec3(st,L),dx,dy); g_n=textureGrad(uTn,vec3(st,L),dx,dy); }
vec3 nmap(vec3 t,float k){ vec2 xy=(t.xy*2.-1.)*k; return vec3(xy,sqrt(max(1.-dot(xy,xy),.04))); }
// a drilled hole seen from the eye and lit by the sun: exact, no texture
vec4 hole(vec2 q,float R,float D,vec3 v,vec3 l,out float in_){ in_=0.; float r2=dot(q,q); if(r2>R*R||v.z<.02) return vec4(0.); in_=1.; vec2 e=-v.xy/v.z; vec2 b=q+e*D; if(dot(b,b)<R*R){ vec2 s=b+l.xy/max(l.z,.05)*D; float lit=l.z>.05&&dot(s,s)<R*R?1.:0.; return vec4(0.,0.,1.,lit*.9+.001); }
  float A=dot(e,e),B=dot(q,e),C=r2-R*R; float t=(-B+sqrt(max(B*B-A*C,0.)))/max(A,1e-6); vec2 p=q+e*t; vec3 n=vec3(-p/R,0.); vec2 s=p+l.xy/max(l.z,.05)*t; float lit=l.z>.05&&dot(s,s)<R*R*.995&&dot(n,l)>0.?1.:0.; return vec4(n,lit*.9+.001-.0005*t/D); }
float line_(float x,float w,float px){ return exp(-pow(x/max(w,px*.75),2.))*min(1.,2.*w/px); }
void main(){ vec3 N=normalize(vN); uint m=vM.x; float ob=float(vM.y); vec3 V=normalize(uEye-vP); vec3 P=vP,Nt=N; mat3 Q=mat3(1.); float K=1.;
#ifdef MODEL
  P=vO; Nt=normalize(vON); Q=uR; K=3.2;
#endif
  bool flat_=abs(Nt.y)>.707; vec3 T=flat_?vec3(1.,0.,0.):cross(vec3(0.,1.,0.),Nt); T=normalize(T-Nt*dot(T,Nt)); vec3 B=cross(Nt,T); vec3 Tw=Q*T,Bw=Q*B;
  vec3 U,Wv; vec2 uv; int ax=-1; if(m==18u||m==21u) ax=0; else if(m==17u||m==23u) ax=1; else if(m==19u||m==22u) ax=2; else if(m==33u) ax=flat_?0:1; vec3 aN=abs(Nt);
  if(ax==0){ Wv=vec3(1.,0.,0.); if(aN.y>=aN.z||aN.x>.8){ U=vec3(0.,0.,1.); uv=P.zx; } else { U=vec3(0.,1.,0.); uv=P.yx; } } else if(ax==2){ Wv=vec3(0.,0.,1.); if(aN.y>=aN.x||aN.z>.8){ U=vec3(1.,0.,0.); uv=P.xz; } else { U=vec3(0.,1.,0.); uv=P.yz; } } else if(ax==1){ Wv=vec3(0.,1.,0.); if(aN.x>aN.z){ U=vec3(0.,0.,1.); uv=P.zy; } else { U=vec3(1.,0.,0.); uv=P.xy; } }
  else if(flat_){ U=vec3(1.,0.,0.); Wv=vec3(0.,0.,1.); uv=P.xz; } else if(aN.x>aN.z){ U=vec3(0.,0.,1.); Wv=vec3(0.,1.,0.); uv=P.zy; } else { U=vec3(1.,0.,0.); Wv=vec3(0.,1.,0.); uv=P.xy; }
  vec2 dx=dFdx(uv),dy=dFdy(uv); float px=max(length(dx),length(dy)); vec3 dPx=dFdx(vP),dPy=dFdy(vP); vec3 Uw=Q*U,Ww=Q*Wv;
  vec3 vt=vec3(dot(V,Uw),dot(V,Ww),dot(V,N)), lt=vec3(dot(uSun,Uw),dot(uSun,Ww),dot(uSun,N));
  vec4 big=textureLod(uNoise,uv*.071*K+ob*.137,0.), med=texture(uNoise,uv*.31*K+ob*.071);
  vec3 alb=vec3(.4); vec3 nt=vec3(0.,0.,1.); float rough=.8,metal=0.,ao=1.,sunK=1.,wet=0.; float hl=0.; vec4 hh=vec4(0.); float bigK=1.; vec3 Pw=vP; bool inHole=false;
#ifdef HOLE
  if(m==0u&&uHo.w>.5&&abs(vP.z-uHo.y)<.012&&N.z<-.5){ int k=int(uHo.x); vec3 X=vP-uPo[k]; vec2 p=vec2(dot(X,uPu[k]),dot(X,uPv[k])); vec4 r=uPr[k]; if(p.x>r.x&&p.y>r.y&&p.x<r.z&&p.y<r.w){ float d=sdf((p-r.xy)/(r.zw-r.xy),k); if(d>0.){ vec3 rd=-V; float rz=dot(rd,uPw[k]); vec2 s=vec2(dot(rd,uPu[k]),dot(rd,uPv[k]))/rz; float z=0.,sl=max(length(s),1e-3); bool hit=false; for(int i=0;i<14;i++){ z+=max(d,.0006)/sl; if(z>uHo.z) break; d=sdf((p+s*z-r.xy)/(r.zw-r.xy),k); if(d<.0008){ hit=true; break; } } if(!hit) discard; inHole=true; vec2 pp=p+s*z; vec2 e=vec2(.004,0.); vec2 g=vec2(sdf((pp+e.xy-r.xy)/(r.zw-r.xy),k)-sdf((pp-e.xy-r.xy)/(r.zw-r.xy),k),sdf((pp+e.yx-r.xy)/(r.zw-r.xy),k)-sdf((pp-e.yx-r.xy)/(r.zw-r.xy),k)); N=normalize(uPu[k]*g.x+uPv[k]*g.y+1e-5); Pw=vP+rd*(z/rz); } } }
#endif
  if(inHole){ alb=vec3(.42,.40,.365)*(.92+.16*med.r); rough=.8; nt=vec3(0.,0.,1.); U=vec3(1.,0.,0.); Wv=vec3(0.,1.,0.); Uw=U; Ww=Wv; }
  else if(m==0u||m==38u){ float BW=m==38u?.0068:.128; float sc=m==38u?.052:1.; float c=floor(uv.x/BW),f=uv.x/BW-c; float L=3.6*sc; float yy=uv.y/L+hf(ivec2(c,ob),3); float r=floor(yy); ivec2 id=ivec2(int(c)+int(ob)*57,int(r)); float src=floor(hf(id,1)*16.);
      smpA(vec2((src+f)/16.,uv.y/(2.048*sc)+hf(id,2)),0.,dx/(2.048*sc),dy/(2.048*sc)); alb=g_a.rgb*(1.+(hf(id,4)-.5)*.16); float j=abs(fract(yy)-.5)*L; j=L*.5-j; alb*=1.-.45*line_(j,.0022*sc,px); nt=nmap(g_n.rgb,1.15); rough=g_n.b;
      if(m==0u){ float lift=uv.y-uJoin.z; float lj=abs(fract(lift/2.72+.5)-.5)*2.72; alb*=1.-.30*line_(lj,.003,px); alb*=1.+(hf(ivec2(floor(lift/2.72),int(ob)),9)-.5)*.10; } }
  else if(m==1u||m==13u||m==14u){ vec2 g=m==13u?vec2(1.2,2.4):vec2(2.4,1.2); if(m==14u) g=vec2(2.4,40.); vec2 w=uv-uJoin.xy; if(m==14u) w.y+=20.; ivec2 id=ivec2(floor(w/g)); vec2 f=w-vec2(id)*g; id+=int(ob)*31; vec2 of=vec2(hf(id,1),hf(id,2)); smpA(uv/2.4+of,1.,dx/2.4,dy/2.4); alb=g_a.rgb*(1.+(hf(id,4)-.5)*.13); alb*=mix(vec3(1.),vec3(1.012,1.,.978),hf(id,5)*2.-1.); nt=nmap(g_n.rgb,1.); rough=g_n.b;
      vec2 e=min(f,g-f); float jd=min(e.x,e.y); bool vx=e.x<e.y; const float JW=.0045,JD=.006; float cov=min(1.,JW*2./px);
      if(px<.004&&jd<JW){ float q=vx?(f.x<g.x*.5?f.x:f.x-g.x):(f.y<g.y*.5?f.y:f.y-g.y); float ev=vx?vt.x:vt.y, lv=vx?lt.x:lt.y; float b=q-ev/max(vt.z,.05)*JD; if(abs(b)<JW){ sunK=abs(b+lv/max(lt.z,.05)*JD)<JW?1.:0.; ao=.45; } else { float sd=sign(-b); nt=vx?vec3(sd,0.,.05):vec3(0.,sd,.05); ao=.55; sunK=sd*lv>0.?.6:0.; } alb*=.86; }
      else { alb*=1.-.62*exp(-pow(jd/max(JW,px*.8),2.))*cov; alb*=1.-.10*exp(-jd/.02); }
      if(!flat_&&m!=14u){ vec2 tg=m==13u?vec2(.6,.8):vec2(.8,.6); vec2 tf=(fract(w/tg)-.5)*tg; const float R=.0135,D=.017; float d=length(tf); alb*=1.-.16*exp(-pow(max(d-R,0.)/.012,2.)); if(px<.006){ hh=hole(tf,R,D,vt,lt,hl); if(hl>0.){ nt=hh.xyz; sunK=hh.w>.5?1.:0.; ao=nt.z>.5?.34:.42; alb*=.92; rough=.9; } } else alb*=1.-.75*smoothstep(R+px,R-px*.5,d)*min(1.,pow(R*2./px,2.)); } }
  else if(m==2u||m==16u){ vec2 g=vec2(3.6,3.6); vec2 w=uv-uJoin.xy; ivec2 id=ivec2(floor(w/g)); vec2 f=w-vec2(id)*g; vec2 of=vec2(hf(id,1),hf(id,2)); smpA(uv/3.2+of,2.,dx/3.2,dy/3.2); alb=g_a.rgb*(1.+(hf(id,4)-.5)*.10); nt=nmap(g_n.rgb,.9); rough=g_n.b; if(m==2u){ vec2 e=min(f,g-f); float jd=min(e.x,e.y); alb*=1.-.70*exp(-pow(jd/max(.0022,px*.7),2.))*min(1.,.0044/px); } else { alb*=vec3(1.10,1.09,1.06); rough=.92; } }
  else if(m==3u||m==15u){ smpA(uv/.8,3.,dx/.8,dy/.8); alb=g_a.rgb; nt=nmap(g_n.rgb,.8); rough=g_n.b; if(m==15u){ nt=vec3(0.,0.,1.); rough=.13+.05*med.g; alb*=.80; bigK=.4; } else { float yy=P.y-uSlab; float ro=yy>-.225?-.052:-.398; vec2 q=vec2(mod(uv.x+(ro<-.2?.075:0.),.15)-.075,yy-ro); float d=length(q); const float R=.0095; float s=smoothstep(R+px*.6,R-px*.6,d); vec3 st=vec3(.44,.42,.40); alb=mix(alb*(1.-.34*exp(-pow(max(d-R,0.)/.010,2.))*vec3(.7,.9,1.1)),st,s); metal=s*.9; rough=mix(rough,.34,s); } }
  else if(m==9u||m==8u||m==36u){ vec2 s1=uv; float tl=m==9u?2.4:m==36u?.5:1.2; vec2 s2=m==9u?vec2(-uv.x*.83+.37,uv.y*.91+.41):vec2(uv.x*.80-uv.y*.55,uv.x*.55+uv.y*.80)*.93+.31; vec2 c=m==9u?vec2(-.83,.91):vec2(1.); float L=m==9u?4.:2.; vec4 a1,n1; float bl=smoothstep(.40,.60,textureLod(uNoise,uv*(m==9u?.19:.33)*K,0.).a*.8+.2*med.b);
      if(m==9u){ smpA(s1/tl,L,dx/tl,dy/tl); a1=g_a; n1=g_n; smpA(s2/tl,L,dx*c/tl,dy*c/tl); g_n.x=1.-g_n.x; } else { smpB(s1/tl,L,dx/tl,dy/tl); a1=g_a; n1=g_n; smpB(s2/tl,L,dx/tl,dy/tl); vec2 q=g_n.xy*2.-1.; g_n.xy=vec2(q.x*.80+q.y*.55,-q.x*.55+q.y*.80)*.5+.5; }
      float hb=smoothstep(.35,.65,bl+(dot(a1.rgb-g_a.rgb,vec3(1.)))*.35); alb=mix(g_a.rgb,a1.rgb,hb); nt=nmap(mix(g_n.rgb,n1.rgb,hb),m==9u?1.:1.15); rough=.92; if(m==36u) alb=mix(alb,vec3(.42,.35,.24),.55); }
  else if(m==10u){ float tl=1.6/K; vec2 g=vec2(1.5,.75); vec2 w=uv; if(flat_) g=vec2(1.2,1.2); w.x+=mod(floor(w.y/g.y),2.)*g.x*.5*(flat_?0.:1.); ivec2 id=ivec2(floor(w/g)); vec2 f=w-vec2(id)*g; smpB(uv/tl+vec2(hf(id,1),hf(id,2)),3.,dx/tl,dy/tl); alb=g_a.rgb*(1.+(hf(id,4)-.5)*.10); nt=nmap(g_n.rgb,.8); rough=g_n.b;
#ifndef MODEL
      vec2 e=min(f,g-f); float jd=min(e.x,e.y); alb*=1.-.55*exp(-pow(jd/max(.0016,px*.7),2.))*min(1.,.0032/px);
#endif
      if(flat_) rough=.34+.1*med.g; }
  else if(m==5u){ smpB(uv/1.2+vec2(hf(ivec2(ob,1),1),hf(ivec2(ob,1),2)),0.,dx/1.2,dy/1.2); alb=g_a.rgb; nt=nmap(g_n.rgb,.8); rough=g_n.b;
#ifdef LM
      vec2 g=vec2(1.2,2.4); vec2 w=uv; vec2 f=mod(w,g); vec2 e=min(f,g-f); float jd=min(e.x,e.y); alb*=1.-.7*exp(-pow(jd/max(.0018,px*.7),2.))*min(1.,.0036/px); vec2 sc=vec2(mod(w.x,.6)-.3,mod(w.y,.3)-.15); alb*=1.-.5*smoothstep(.0045+px,.0045-px,length(sc))*min(1.,pow(.009/px,2.));
#endif
      }
  else if(m==11u||m==28u||m==12u||m==39u||m==40u){ float tl=.4; smpB(uv/tl+hf(ivec2(ob,3),1),4.,dx/tl,dy/tl); alb=g_a.rgb; nt=nmap(g_n.rgb,m==11u?.7:.35); rough=.82; if(m==28u) alb=mix(alb,vec3(.66,.65,.625),.72); else if(m==12u) alb=vec3(.70,.69,.66); else if(m==39u) alb=vec3(.58,.36,.10); else if(m==40u) alb=vec3(.42,.17,.10); alb*=1.+(hf(ivec2(ob,7),2)-.5)*.06; }
  else if(m>=17u&&m<=23u||m==33u){ bool pine=m<20u; bool wall=m==20u; float tl=wall?1.2:(pine?.5:1.2)/K*(K>1.?1.6:1.); vec2 of=wall?vec2(0.):vec2(hf(ivec2(ob,11),1),hf(ivec2(ob,11),2)); vec2 st=uv/tl+of; if(!pine){ if(!wall){ st.x=(floor(of.x*6.)+.10+.8*fract(uv.x/.2*(K>1.?4.:1.)+of.y))/6.; } smpA(st,5.,dx/tl,dy/tl); } else { st.x=(floor(of.x*4.)+.10+.8*fract(uv.x/.125+of.y))/4.; smpB(st,1.,dx/tl,dy/tl); }
      alb=g_a.rgb*(1.+(hf(ivec2(ob,13),3)-.5)*.22); nt=nmap(g_n.rgb,.8); rough=g_n.b; if(m==33u) alb*=vec3(.86,.72,.60); if(aN[ax<0?0:ax]>.9&&!wall) alb*=.72; }
  else if(m==4u){ alb=vec3(.40,.405,.41)*(.86+.28*med.b); metal=1.; rough=.36+.22*med.r; }
  else if(m==6u){ vec4 sp=texture(uNoise,uv*9.); alb=vec3(.56,.57,.58)*(.80+.4*sp.r); metal=1.; rough=.34+.22*sp.g; }
  else if(m==7u){ smpB(uv/.5,5.,dx/.5,dy/.5); alb=g_a.rgb*1.05; nt=nmap(g_n.rgb,.6); rough=.8; }
  else if(m==24u){ alb=vec3(.78,.56,.27)*(.9+.2*med.g); metal=1.; rough=.22+.16*med.r; }
  else if(m==25u){ vec4 sp=texture(uNoise,uv*3.1); float wr=smoothstep(.66,.74,sp.r*.7+sp.g*.4); alb=mix(vec3(.43,.055,.022)*(.86+.28*med.b),vec3(.30,.27,.24),wr*.7); rough=.42+.25*sp.b; }
  else if(m==26u){ alb=vec3(.022); rough=.5; }
  else if(m==27u){ alb=vec3(.80,.62,.06); rough=.7; }
  else if(m==29u){ alb=vec3(.012,.015,.016); rough=.05; }
  else if(m==30u){ vec2 w=uv*900.; float t=sin(w.x)*sin(w.y)*sat(1.-px*500.); alb=vec3(.60,.47,.32)*(1.+(hf(ivec2(ob,5),1)-.5)*.3)*(1.+.12*t); rough=.95; }
  else if(m==31u){ vec2 g=vec2(.0118,.0036); vec2 w=uv; w.x+=mod(floor(w.y/g.y),2.)*g.x*.5; ivec2 id=ivec2(floor(w/g)); vec2 f=w-vec2(id)*g; vec2 e=min(f,g-f); float jt=smoothstep(.0003+px*.5,.0003-px*.5,min(e.x,e.y)); alb=vec3(.47,.255,.12)*(.80+.40*hf(id,1)); alb=mix(alb,vec3(.46,.40,.32),jt*sat(1.4-px/.0009)); nt=vec3((hf(id,2)-.5)*.12,(hf(id,3)-.5)*.12,1.); rough=.9; }
  else if(m==32u){ vec2 w=uv/.0155; vec2 iw=floor(w); float d1=9.,d2=9.; ivec2 bi=ivec2(0); for(int j=-1;j<=1;j++) for(int i=-1;i<=1;i++){ ivec2 c=ivec2(iw)+ivec2(i,j); vec2 q=vec2(c)+vec2(hf(c,1),hf(c,2))*.8+.1-w; q.y*=1.5; float d=dot(q,q); if(d<d1){ d2=d1; d1=d; bi=c; } else if(d<d2) d2=d; } float ed=sqrt(d2)-sqrt(d1); float jt=1.-smoothstep(.04,.20,ed); alb=mix(vec3(.44,.385,.30)*(.72+.56*hf(bi,3)),vec3(.40,.36,.295),jt*.75); nt=vec3((hf(bi,4)-.5)*.35,(hf(bi,5)-.5)*.35,1.); ao=1.-.35*jt; rough=.95; }
  else if(m==34u){ alb=vec3(.46,.185,.080)*(.78+.44*hf(ivec2(ob,floor(uv.y*40.)),2)); rough=.8; }
  else if(m==35u){ alb=vec3(.10,.155,.11)*(.85+.3*med.b); rough=.55; }
  else if(m==37u){ alb=vec3(.03,.15,.17); rough=.06; }
  alb*=1.+((big.r-.5)*.20+(med.r-.5)*.08)*bigK; if(m<3u||m==13u||m==14u) alb*=1.-.13*smoothstep(.60,.86,big.g)*(flat_?.5:1.);
#ifdef AGE
  if(m==1u&&N.z<-.5){ float A=uAge; vec2 w=vec2(uAx.x-vP.x,uAx.y-vP.y); vec4 n1=textureLod(uNoise,w*vec2(.23,.05),0.),n2=texture(uNoise,w*vec2(1.7,.22)),n3=texture(uNoise,w*.55),n4=texture(uNoise,w*2.3);
    float top=exp(-w.y*(2.6-1.7*n1.r)); float run=smoothstep(.42,.86,n2.r*.62+n2.g*.30+top*.42); float d1=run*top*smoothstep(.2,9.,A+n1.g*2.); float gen=smoothstep(.50,.92,n3.r*.6+n3.b*.5)*smoothstep(1.,11.,A)*.55;
    float s=0.; vec2 q; float sx,len; q=w-vec2(uAx.w,1.655); sx=.020+.045*n2.b; len=.16*A*(.7+.5*n1.b); s+=exp(-pow((q.x+(n4.r-.5)*.05*sat(q.y*3.))/(.035+q.y*.03),2.))*smoothstep(0.,.01,q.y)*smoothstep(len,len*.25,q.y); q=w-vec2(uAx.w+1.28,1.655); s+=exp(-pow((q.x+(n4.g-.5)*.05*sat(q.y*3.))/(.030+q.y*.03),2.))*smoothstep(0.,.01,q.y)*smoothstep(len,len*.25,q.y);
    q=w-vec2(uAx.z,.64); float gl=exp(-pow((q.x+(n4.b-.5)*.09*sat(q.y*2.)+(n2.a-.5)*.10*sat(q.y))/(.055+q.y*.09),2.))*smoothstep(-.005,.02,q.y); float scu=gl*smoothstep(.22*A+.05,.05*A,q.y)*smoothstep(.1,1.6,A);
    float splash=exp(-max(2.34-w.y,0.)*(5.5-2.*n3.g))*smoothstep(.3,8.,A)*(.55+.6*n4.r); float dk=sat(d1*.85+gen*.5+s*.62+scu*.75+splash*.7);
    alb*=mix(1.,1.10,smoothstep(0.,6.,A)); alb=mix(alb,alb*vec3(.46,.45,.43),dk); float moss=smoothstep(4.,10.,A)*(scu*smoothstep(.38,.75,n4.g+.25*n3.r)+splash*.8*smoothstep(.45,.8,n4.g+.2*n2.r)); alb=mix(alb,vec3(.115,.135,.045)*(.7+.7*n4.a),sat(moss)*.85); rough=mix(rough,.95,dk*.5);
    float li=smoothstep(2.5,9.,A)*exp(-pow((w.x-uAx.z-.09+(n2.g-.5)*.12)/.014,2.))*smoothstep(.7,1.0,w.y)*smoothstep(2.0,1.4,w.y)*(.5+n4.r*.7); alb=mix(alb,vec3(.66,.645,.60),sat(li)*.8);
    // the crack: starts at the corner of the window in year two and walks
    float cy=w.y-1.66, cx=w.x-uAx.w; float wob=(textureLod(uNoise,vec2(.13,w.y*.9),0.).r-.5)*.34+(textureLod(uNoise,vec2(.57,w.y*4.7),0.).g-.5)*.055+(textureLod(uNoise,vec2(.77,w.y*19.),0.).b-.5)*.012; float reach=smoothstep(1.6,9.5,A)*.74; float cd=abs(cx+.02+cy*.42+wob*sat(cy*4.)); float cw=.0011*smoothstep(1.5,8.,A)*(1.15-cy/max(reach,.01)); if(cy>0.&&cy<reach){ float c=smoothstep(cw+px*.7,cw-px*.7,cd)*min(1.,cw*2.6/px); alb*=1.-.86*c; alb*=1.-.20*exp(-cd/.02)*smoothstep(3.,10.,A); ao*=1.-.5*c; } }
#endif
#ifdef PAINT
  for(int k=0;k<uQn;k++){ vec3 X=vP-uQo[k]; vec3 nn=cross(uQu[k],uQv[k]); if(abs(dot(X,nn))/length(nn)>.03||abs(dot(N,normalize(nn)))<.9) continue; vec2 q=vec2(dot(X,uQu[k])/dot(uQu[k],uQu[k]),dot(X,uQv[k])/dot(uQv[k],uQv[k])); if(q.x<0.||q.y<0.||q.x>1.||q.y>1.) continue; vec2 qx=vec2(dot(dPx,uQu[k])/dot(uQu[k],uQu[k]),dot(dPx,uQv[k])/dot(uQv[k],uQv[k])),qy=vec2(dot(dPy,uQu[k])/dot(uQu[k],uQu[k]),dot(dPy,uQv[k])/dot(uQv[k],uQv[k])); float a=textureGrad(uPaint,uQt[k].xy+q*uQt[k].zw,qx*uQt[k].zw,qy*uQt[k].zw).r; a=sat(a*1.15-.04); a*=.93-.25*smoothstep(.60,.85,med.g); alb=mix(alb,uQc[k],a); rough=mix(rough,.62,a); nt=normalize(mix(nt,vec3(0.,0.,1.),a*.6)); }
#endif
  vec3 n=normalize(Uw*nt.x+Ww*nt.y+N*nt.z); if(inHole) n=N; if(dot(n,V)<.02) n=normalize(n+V*(.04-dot(n,V)));
#ifdef LM
  vec3 G=giAt(vUV,inHole?normalize(vN):n,Tw,Bw,normalize(vN))*ao; if(inHole) G*=vec3(.8,.85,.95)+max(N.y,0.)*.8;
#endif
#ifdef PROBE
  vec3 G=probe(vP,n)*ao;
#endif
#ifdef MODEL
  vec3 t3=vec3(dot(n,Tw),dot(n,Bw),dot(n,N)); vec3 w3=max(vec3(dot(t3,RB0),dot(t3,RB1),dot(t3,RB2)),0.); w3*=w3; w3/=w3.x+w3.y+w3.z+1e-4; vec3 A3=textureLod(uL,vec3(vUV,0.),0.).rgb; A3*=A3*uLK.x; vec3 G=(amb6(mat3(Tw,Bw,N)*RB0)*A3.x*w3.x+amb6(mat3(Tw,Bw,N)*RB1)*A3.y*w3.y+amb6(mat3(Tw,Bw,N)*RB2)*A3.z*w3.z)*textureLod(uLC,vec3(vUV,0.),0.).rgb*1.6*ao;
#endif
  float nl=dot(N,uSun); float vis=0.; if(nl>.001){ vis=geoVis(Pw,N); if(vis>0.) vis*=plateVis(Pw,uSun,dPx,dPy,0.); vis*=smoothstep(.0,.06,nl)*sunK; }
  vec3 dif=alb*(1.-metal); vec3 f0=mix(vec3(.04),alb,metal); float nv=max(dot(n,V),.02);
  vec3 col=dif*(G+uSunC*vis*max(dot(n,uSun),0.)/PI); col+=uSunC*vis*specSun(n,V,uSun,rough,f0);
  vec3 R=reflect(-V,n); vec3 rc=R.y>0.?skyC(normalize(R+vec3(0.,.05,0.)))*uAmb.x:G*.35; float occ=sat(dot(G,vec3(.33))*3.2/(dot(rc,vec3(.33))+.02)); rc=mix(rc*occ,G,rough*rough);
  if(uAmb.z>.5) rc=mix(envC(vP,R,rough),G,rough*rough*.85);
  if(uRefl.w>0.&&m==2u){ float tt=(uRefl.x-vP.z)/min(R.z,-1e-3); vec3 Q2=vP+R*tt; if(R.z<0.&&Q2.y>0.&&Q2.y<uRefl.y&&Q2.x<uRefl.z){ float bl=tt*rough*.55; float lv=dot(vec3(0.,0.,1.),uSun)>0.?plateVis(Q2,uSun,dPx,dPy,bl):0.; rc=uReflC*(vec3(.13,.17,.23)+uSunC*lv*max(uSun.z,0.)/PI); } }
  col+=rc*envF(f0,rough,nv)*ao; o=vec4(col,1.); }`;
  var LSP = `uniform vec3 uSX,uSY,uSun,uShC; uniform vec4 uShS,uO; vec4 lsp(vec3 w){ vec3 q=w-uShC; vec3 s=vec3(dot(q,uSX),dot(q,uSY),dot(q,uSun)); return vec4(((s.xy-s.z*uO.xy)*uShS.xy+uO.zw)*2.,max((.5-s.z*uShS.z)*2.-1.,-1.),1.); }`;
  var SH_VS = `layout(location=0) in vec3 aP; uniform vec3 uB0,uB1; uniform mat3 uR; uniform vec4 uT; ` + LSP + ` void main(){ gl_Position=lsp(uR*(uB0+aP*uB1)*uT.w+uT.xyz); }`;
  var SH_FS = `void main(){}`;
  var WIND = `uniform float uTm,uWind,uGrow; uniform vec4 uT; uniform vec2 uC; vec3 sway(vec3 p,float w,float ph){ float a=sin(uTm*.9+p.x*.6)+.5*sin(uTm*1.7+p.z*1.1+1.3); vec3 d=vec3(a*.05+.02*sin(uTm*3.1+ph),.012*sin(uTm*2.3+ph*2.),.03*sin(uTm*1.3+p.y)); return p+d*w*w*3.2*uWind; } vec3 plc(vec3 p){ return vec3(p.x*uC.x+p.z*uC.y,p.y,-p.x*uC.y+p.z*uC.x)*uT.w+uT.xyz; } vec3 rt(vec3 p){ return vec3(p.x*uC.x+p.z*uC.y,p.y,-p.x*uC.y+p.z*uC.x); }`;
  var TRUNK_VS = `layout(location=0) in vec3 aP; layout(location=1) in vec3 aN; layout(location=2) in vec3 aU; uniform mat4 uVP; out vec3 vP,vN; out vec2 vU; ` + WIND + ` void main(){ vec3 p=plc(sway(aP,aU.z,0.)); vP=p; vN=rt(aN); vU=aU.xy; gl_Position=uVP*vec4(p,1.); }`;
  var TRUNK_SH = `layout(location=0) in vec3 aP; layout(location=2) in vec3 aU; ` + LSP + WIND + ` void main(){ gl_Position=lsp(plc(sway(aP,aU.z,0.))); }`;
  var TRUNK_FS = `in vec3 vP,vN; in vec2 vU; out vec4 o; uniform vec3 uGnd;
` + COMMON + SUNLIB + `
void main(){ vec3 N=normalize(vN),V=normalize(uEye-vP); vec4 a=texture(uNoise,vec2(vU.x*2.,vU.y*.55)), b=texture(uNoise,vec2(vU.x*6.,vU.y*1.7)); float cr=smoothstep(.38,.62,a.g*.6+b.g*.5); vec3 T=normalize(cross(vec3(0.,1.,0.),N)); vec3 n=normalize(N+T*(dFdx(cr)+dFdy(cr))*1.2+(vec3(a.r,b.r,b.b)-.5)*.7);
  vec3 alb=mix(vec3(.085,.070,.055),vec3(.30,.275,.235),cr)*(.8+.5*b.r); float vis=geoVis(vP,N); vec3 am=mix(uGnd,skyC(vec3(n.x*.3,.75,n.z*.3))*uAmb.x*1.6,n.y*.5+.5)*(.35+.4*cr); vec3 c=alb*(am+uSunC*vis*max(dot(n,uSun),0.)/PI); o=vec4(c,1.); }`;
  var LEAFV = `layout(location=0) in vec4 aA; layout(location=1) in vec4 aD; layout(location=2) in vec4 aE; uniform float uLw; void leaf(out vec3 q,out vec3 n,out float sd){ int i=gl_VertexID%6; int k=i<3?i:(i==3?0:i==4?2:3); vec3 d=aD.xyz; n=aE.xyz; float gk=sat_((uGrow*1.25-aE.w)*4.); float L=aA.w*gk,w=aD.w,ph=aE.w*40.; d=normalize(d+vec3(.10*sin(uTm*2.7+ph),.14*sin(uTm*3.3+ph*1.7),.10*cos(uTm*2.9+ph))*uWind); vec3 b=cross(d,n)*L*uLw; vec3 p=aA.xyz; vec3 m=p+d*L*.45; q=k==0?p:k==1?m+b+n*L*.035:k==2?p+d*L:m-b+n*L*.035; sd=k==1?1.:k==3?-1.:0.; q=plc(sway(q,w,ph)); n=rt(n); }`;
  var LEAF_VS = `float sat_(float x){return clamp(x,0.,1.);} ` + WIND + LEAFV + ` uniform mat4 uVP; out vec3 vP,vN; flat out float vR; out float vS; void main(){ vec3 q,n; leaf(q,n,vS); vP=q; vN=n; vR=aE.w; gl_Position=uVP*vec4(q,1.); }`;
  var LEAF_SH = `float sat_(float x){return clamp(x,0.,1.);} ` + LSP + WIND + LEAFV + ` void main(){ vec3 q,n; float s; leaf(q,n,s); gl_Position=lsp(q); }`;
  var LEAF_FS = `in vec3 vP,vN; flat in float vR; in float vS; out vec4 o; uniform vec3 uGnd,uTreeC,uLc0,uLc1,uLu,uLt; uniform float uTreeR;
` + COMMON + SUNLIB + BRDF + `
void main(){ vec3 V=normalize(uEye-vP),N=normalize(vN); float bk=dot(N,V)<0.?1.:0.; if(bk>.5) N=-N; vec3 top=mix(uLc0,uLc1,vR); vec3 alb=mix(top,uLu,bk); alb*=1.-.18*smoothstep(.12,.0,abs(vS));
  float vis=geoVis(vP,uSun*.6); float nl=dot(N,uSun); float ins=sat(length((vP-uTreeC)*vec3(1.,1.15,1.))/uTreeR); vec3 am=mix(uGnd,skyC(vec3(N.x*.3,.7,N.z*.3))*uAmb.x*1.5,N.y*.5+.5)*mix(.28,1.,ins*ins);
  vec3 c=alb*(am+uSunC*vis*max(nl,0.)/PI)+uLt*uSunC*vis*max(-nl,0.)/PI; c+=uSunC*vis*specSun(N,V,uSun,.42,vec3(.045))*(1.-bk*.7); o=vec4(c,1.); }`;
  var SKY_FS = `in vec2 uv; out vec4 o; uniform vec3 uRx,uRy,uRz; uniform vec4 uFr; uniform float uSea,uTm;
` + COMMON + `
vec3 seaC(vec3 d){ float t=(uSea-uEye.y)/min(d.y,-1e-5); vec3 P=uEye+d*t; vec2 p=P.xz; float lod=log2(max(t*.0011/max(-d.y,.004),1e-3)); vec2 w=vec2(0.); w+=(textureLod(uNoise,p*.006+vec2(uTm*.0016,uTm*.0007),max(0.,lod+1.6)).rg-.5)*.10; w+=(textureLod(uNoise,p*.031+vec2(-uTm*.004,uTm*.006),max(0.,lod+4.)).gb-.5)*.10; w+=(textureLod(uNoise,p*.17+vec2(uTm*.012,-uTm*.009),max(0.,lod+6.4)).br-.5)*.09;
  vec3 n=normalize(vec3(w.x,1.,w.y)); vec3 r=reflect(d,n); r.y=abs(r.y)+.045; r=normalize(r); float f=.02+.98*pow(1.-max(dot(-d,n),0.),5.); f*=.62; vec3 c=mix(vec3(.0035,.020,.036)*(uSunC.g*.55+.6),skyC(r)*uAmb.x,f);
  vec3 h=normalize(uSun-d); float sp=.010+.0009*min(t,900.)*.02; vec2 sl=h.xz/h.y; vec2 dv=sl-w; float s2=.0060; float g=exp(-dot(dv,dv)/s2)/(PI*s2); float fh=.02+.98*pow(1.-max(dot(h,uSun),0.),5.); c+=uSunC*g*fh*.030/max(-d.y,.03)*(.4+1.2*textureLod(uNoise,p*.11+vec2(uTm*.02,uTm*.013),max(0.,lod+5.)).a);
  float hz=1.-exp(-t*.000075); vec3 fog=skyC(normalize(vec3(d.x,.012,d.z)))*uAmb.x*.93; return mix(c,fog,hz); }
void main(){ vec2 p=mix(uFr.xy,uFr.zw,uv); vec3 d=normalize(uRx*p.x+uRy*p.y-uRz); vec3 c; if(d.y<0.&&uSea>-900.) c=seaC(d); else { c=skyC(d)*uAmb.x; float a=atan(d.x,-d.z); float h=(textureLod(uNoise,vec2(a*.35+.13,.31),0.).r*.7+textureLod(uNoise,vec2(a*1.9,.77),0.).g*.3); float r=smoothstep(.50,.62,textureLod(uNoise,vec2(a*.11+.45,.1),0.).b)*(.012+.030*h); if(d.y<r) c=mix(c,vec3(.10,.155,.24)*dot(skyC(vec3(d.x,.05,d.z)),vec3(.6))*uAmb.x*1.6,.42*smoothstep(0.,.0012,r-d.y)); }
  float sd=dot(d,uSun); c+=uSunC*(smoothstep(.99998,.999994,sd)*18.+pow(max(sd,0.),900.)*.12+pow(max(sd,0.),60.)*.012); o=vec4(c,1.); }`;
  var POST_FS = `in vec2 uv; out vec4 o; uniform sampler2D uC,uBl; uniform vec4 uG; uniform vec4 uCdl; uniform float uDi;
vec3 agxC(vec3 x){ vec3 x2=x*x,x4=x2*x2; return 15.5*x4*x2-40.14*x4*x+31.96*x4-6.868*x2*x+.4298*x2+.1191*x-.00232; }
vec3 agx(vec3 c){ const mat3 A=mat3(.856627153315983,.137318972929847,.11189821299995,.0951212405381588,.761241990602591,.0767994186031903,.0482516061458583,.101439036467562,.811302368396859); const mat3 B=mat3(1.1271005818144368,-.1413297634984383,-.14132976349843826,-.11060664309660323,1.157823702216272,-.11060664309660294,-.016493938717834573,-.016493938717834257,1.2519364065950405);
  const mat3 S=mat3(.6274,.0691,.0164,.3293,.9195,.0880,.0433,.0113,.8956), I=mat3(1.6605,-.1246,-.0182,-.5876,1.1329,-.1006,-.0728,-.0083,1.1187); c=A*(S*c); c=clamp((log2(max(c,1e-10))+12.47393)/(4.026069+12.47393),0.,1.); c=agxC(c); c=pow(max(c*uCdl.x+uCdl.y,0.),vec3(uCdl.z)); float l=dot(c,vec3(.2126,.7152,.0722)); c=l+(c-l)*uCdl.w; c=B*c; c=pow(max(c,0.),vec3(2.2)); return clamp(I*c,0.,1.); }
void main(){ vec3 c=textureLod(uC,uv,0.).rgb; c+=textureLod(uBl,uv,0.).rgb*uG.y; c*=uG.x; c=agx(c); c=mix(c*12.92,1.055*pow(max(c,0.),vec3(1./2.4))-.055,step(.0031308,c)); float n=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))); o=vec4(c+(n-.5)/255.*uDi,1.); }`;
  var DOWN_FS = `in vec2 uv; out vec4 o; uniform sampler2D uC; uniform vec4 uP; void main(){ vec2 e=uP.xy; vec3 c=textureLod(uC,uv,0.).rgb*4.; c+=textureLod(uC,uv+e*vec2(-1,-1),0.).rgb+textureLod(uC,uv+e*vec2(1,-1),0.).rgb+textureLod(uC,uv+e*vec2(-1,1),0.).rgb+textureLod(uC,uv+e*vec2(1,1),0.).rgb; c/=8.; if(uP.z>0.) c=min(c,vec3(uP.w)); o=vec4(c,1.); }`;
  var COPY_FS = `in vec2 uv; out vec4 o; uniform sampler2D uC; uniform float uK; void main(){ o=vec4(textureLod(uC,uv,0.).rgb,uK); }`;

  // src/engine.js
  var rad = Math.PI / 180;
  var cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  var sunDir = (az, el) => {
    const a = az * rad, e = el * rad;
    return [-Math.sin(a) * Math.cos(e), Math.sin(e), Math.cos(a) * Math.cos(e)];
  };
  var inflate = async (b) => new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream("deflate"))).arrayBuffer());
  var h2f = (h) => {
    const s = h & 32768 ? -1 : 1, e = h >> 10 & 31, f = h & 1023;
    return e ? s * 2 ** (e - 15) * (1 + f / 1024) : s * 2 ** -14 * (f / 1024);
  };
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
  function unpack(b, e) {
    const nv = e.nv, out = new ArrayBuffer(nv * 20), u8 = new Uint8Array(out), dv16 = new Uint16Array(out);
    let p = 0;
    for (let c = 0; c < 3; c++) {
      let v2 = 0;
      for (let i = 0; i < nv; i++) {
        v2 = v2 + (b[p + i] | b[p + nv + i] << 8) & 65535;
        dv16[i * 10 + c] = v2;
      }
      p += nv * 2;
    }
    for (let c = 0; c < 3; c++) {
      let v2 = 0;
      for (let i = 0; i < nv; i++) {
        v2 = v2 + b[p + i] & 255;
        u8[i * 20 + 8 + c] = v2;
      }
      p += nv;
    }
    if (e.uv) for (let c = 0; c < 2; c++) {
      let v2 = 0;
      for (let i = 0; i < nv; i++) {
        v2 = v2 + (b[p + i] | b[p + nv + i] << 8) & 65535;
        dv16[i * 10 + 6 + c] = v2;
      }
      p += nv * 2;
    }
    for (let c = 0; c < 2; c++) {
      let v2 = 0;
      for (let i = 0; i < nv; i++) {
        v2 = v2 + b[p + i] & 255;
        u8[i * 20 + 16 + c] = v2;
      }
      p += nv;
    }
    const ni = e.ni, big = nv > 65535, ix = big ? new Uint32Array(ni) : new Uint16Array(ni);
    let v = 0;
    for (let i = 0; i < ni; i++) {
      let z = b[p + i] | b[p + ni + i] << 8;
      if (e.iw > 2) z |= b[p + ni * 2 + i] << 16 | b[p + ni * 3 + i] << 24;
      v += z & 1 ? -(z + 1 >>> 1) : z >>> 1;
      ix[i] = v;
    }
    return { vb: u8, ix, big };
  }
  function plateUni(ix, plates) {
    const n = 8, f = (k, d) => {
      const a = new Float32Array(n * k);
      plates.forEach((p, i) => a.set(d(p), i * k));
      return a;
    };
    const du = (p) => {
      const c = V.cross(p.v, p.w), k = 1 / V.dot(p.u, c);
      return [V.mul(c, k), V.mul(V.cross(p.w, p.u), k)];
    };
    return { uPn: plates.length, uPo: f(3, (p) => p.o), uPu: f(3, (p) => du(p)[0]), uPv: f(3, (p) => du(p)[1]), uPw: f(3, (p) => p.w), uPr: f(4, (p) => ix["s:" + p.s].rect), uPt: f(4, (p) => ix["s:" + p.s].at), uPk: f(4, (p) => [ix["s:" + p.s].rng, p.th || 0, p.on ?? 1, p.soft ?? 1]), uPf: f(2, (p) => [p.mg ?? 0.12, p.free || 0]) };
  }
  var I3 = new Float32Array([1, 0, 0, 0, 1, 0, 0, 0, 1]);
  var Engine = class {
    constructor(cv, o = {}) {
      this.cv = cv;
      this.ok = !!initGL(cv);
      if (!this.ok) return;
      this.q = { scale: 1, ms: 4, nl: 16, sh: 2048, ...o };
      this.Z = {};
      this.M = {};
      this.time = 0;
      this.wind = 1;
      this.acc = 0;
      this.fail = 0;
      this.programs();
    }
    programs() {
      const D = { NL: this.q.nl, TWOSH: 1 };
      const A = (d, e = {}) => new Prog(ARCH_VS, ARCH_FS, { ...D, ...d });
      this.P = { arch: A({ LM: 1, PAINT: 1 }), prop: A({ PROBE: 1 }), model: A({ LM: 1, MODEL: 1 }), aged: A({ LM: 1, PAINT: 1, AGE: 1 }), hole: A({ LM: 1, HOLE: 1 }), sh: new Prog(SH_VS, SH_FS), trunk: new Prog(TRUNK_VS, TRUNK_FS, D), trunkSh: new Prog(TRUNK_SH, SH_FS), leaf: new Prog(LEAF_VS, LEAF_FS, D), leafSh: new Prog(LEAF_SH, SH_FS), sky: new Prog(QVS, SKY_FS), post: new Prog(QVS, POST_FS), down: new Prog(QVS, DOWN_FS), copy: new Prog(QVS, COPY_FS) };
    }
    compiled() {
      return Object.values(this.P).every((p) => p.done());
    }
    noise() {
      const N = 256, d = new Uint8Array(N * N * 4);
      let s = 1;
      const r = () => (s = Math.imul(s ^ s >>> 15, 2246822519) + 2654435769 | 0, (s >>> 8 & 65535) / 65535);
      for (let c = 0; c < 4; c++) {
        const a = new Float32Array(N * N);
        let amp = 1;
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
          amp *= 0.56;
        }
        let lo2 = 1e9, hi = -1e9;
        for (const v of a) {
          if (v < lo2) lo2 = v;
          if (v > hi) hi = v;
        }
        for (let i = 0; i < N * N; i++) d[i * 4 + c] = 255 * (a[i] - lo2) / (hi - lo2);
      }
      this.tNoise = tex2D("rgba8", N, N, d, { mip: 1, rep: 1 });
    }
    tex3(w, h, d, data) {
      const t = gl.createTexture();
      gl.activeTexture(gl.TEXTURE15);
      gl.bindTexture(gl.TEXTURE_3D, t);
      gl.texStorage3D(gl.TEXTURE_3D, 1, gl.RGBA16F, w, h, d);
      gl.texSubImage3D(gl.TEXTURE_3D, 0, 0, 0, 0, w, h, d, gl.RGBA, gl.HALF_FLOAT, data);
      for (const [a, b] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_R, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_3D, a, b);
      return t;
    }
    mkSet() {
      const SZ = this.q.sh, N = this.q.nl, T = gl.TEXTURE_2D_ARRAY, t = gl.createTexture();
      gl.activeTexture(gl.TEXTURE15);
      gl.bindTexture(T, t);
      gl.texStorage3D(T, 1, gl.DEPTH_COMPONENT16, SZ, SZ, N);
      for (const [a, b] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], [gl.TEXTURE_COMPARE_MODE, gl.COMPARE_REF_TO_TEXTURE], [gl.TEXTURE_COMPARE_FUNC, gl.LEQUAL]]) gl.texParameteri(T, a, b);
      const fb = [];
      for (let i = 0; i < N; i++) {
        const f = gl.createFramebuffer();
        gl.bindFramebuffer(gl.FRAMEBUFFER, f);
        gl.framebufferTextureLayer(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, t, 0, i);
        gl.drawBuffers([gl.NONE]);
        fb.push(f);
      }
      return { t, fb, key: "", C: [0, 0, 0], S: [0, 0, 0, 0] };
    }
    async base(A) {
      this.A = A;
      this.noise();
      this.tSky = this.tex3(64, 64, 8, new Uint16Array((await A.zip("sky")).buffer));
      const N = this.q.nl;
      this.off = [];
      const R = Math.tan(0.265 * rad);
      for (let i = 0; i < N; i++) {
        let r, a;
        if (i < 4) {
          r = 0.98;
          a = i * Math.PI / 2 + 0.4;
        } else {
          r = Math.sqrt((i - 4 + 0.5) / (N - 4)) * 0.96;
          a = (i - 4) * 2.39996;
        }
        this.off.push([Math.cos(a) * r * R, Math.sin(a) * r * R, i * 0.618 % 1 - 0.5, i * 0.382 % 1 - 0.5]);
      }
      this.offU = new Float32Array(N * 4);
      this.off.forEach((q2, i) => this.offU.set([q2[0], q2[1], q2[2] / this.q.sh, q2[3] / this.q.sh], i * 4));
      this.sets = [this.mkSet(), this.mkSet()];
      this.blackCube = this.mkCube(4);
      const at = A.ix.atlas, im = await A.img("atlas");
      this.tSdf = tex2D("rgba8", at.w, at.H, null);
      gl.activeTexture(gl.TEXTURE15);
      gl.bindTexture(gl.TEXTURE_2D, this.tSdf);
      gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, 0, gl.RGBA, gl.UNSIGNED_BYTE, im);
      this.white = tex2D("rgba8", 1, 1, new Uint8Array([0, 0, 0, 255]));
      const L = [["board", "panel", "floor", "cut", "earth", "oak"], ["ply", "pine", "gravel", "lime", "plaster", "rust"]];
      this.tx = L.map((l, i) => {
        const s = (i ? 1024 : 2048) / (this.q.lowtex ? 2 : 1);
        return [texArray("srgb8", s, s, l.length, { mip: 1, rep: 1, aniso: 1 }), texArray("rgba8", s, s, l.length, { mip: 1, rep: 1, aniso: 1 }), s];
      });
      this.L = L;
      this.have = /* @__PURE__ */ new Set();
    }
    async textures(names) {
      for (let g = 0; g < 2; g++) {
        let any = 0;
        await Promise.all(this.L[g].map(async (k, i) => {
          if (!names.includes(k) || this.have.has(k)) return;
          this.have.add(k);
          any = 1;
          const s = this.tx[g][2], o = { imageOrientation: "flipY", ...this.q.lowtex ? { resizeWidth: s, resizeHeight: s, resizeQuality: "high" } : {} };
          const [a, n] = await Promise.all([this.A.img(`t:${k}:a`, o), this.A.img(`t:${k}:n`, o)]);
          upLayer(this.tx[g][0], "srgb8", i, a, false);
          upLayer(this.tx[g][1], "rgba8", i, n, false);
          a.close();
          n.close();
        }));
        if (any) {
          genMips(this.tx[g][0]);
          genMips(this.tx[g][1]);
        }
      }
    }
    async mesh(k) {
      const e = this.A.ix[k];
      if (!e) return null;
      const { vb, ix, big } = unpack(await this.A.zip(k), e), vao = gl.createVertexArray();
      gl.bindVertexArray(vao);
      gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
      gl.bufferData(gl.ARRAY_BUFFER, vb, gl.STATIC_DRAW);
      gl.enableVertexAttribArray(0);
      gl.vertexAttribPointer(0, 3, gl.UNSIGNED_SHORT, true, 20, 0);
      gl.enableVertexAttribArray(1);
      gl.vertexAttribPointer(1, 3, gl.BYTE, true, 20, 8);
      gl.enableVertexAttribArray(2);
      gl.vertexAttribPointer(2, 2, gl.UNSIGNED_SHORT, true, 20, 12);
      gl.enableVertexAttribArray(3);
      gl.vertexAttribIPointer(3, 2, gl.UNSIGNED_BYTE, 20, 16);
      gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer());
      gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, ix, gl.STATIC_DRAW);
      gl.bindVertexArray(null);
      return { vao, n: e.ni, cn: e.cn, t: big ? gl.UNSIGNED_INT : gl.UNSIGNED_SHORT, lo: e.lo, sz: e.sz };
    }
    async lights(k) {
      const e0 = this.A.ix[`l:${k}:0`], n = this.A.ix["c:" + k].k, cw = this.A.ix["c:" + k].w;
      const L = { n, M: [], t: texArray("rgba8", e0.w, e0.w, n), c: texArray("rgba8", cw, cw, n) };
      for (let i = 0; i < n; i++) {
        const im = await this.A.img(`l:${k}:${i}`);
        upLayer(L.t, "rgba8", i, im, false);
        im.close();
        L.M.push(this.A.ix[`l:${k}:${i}`].M);
      }
      const st = await this.A.img("c:" + k);
      for (let i = 0; i < n; i++) {
        const b = await createImageBitmap(st, i * cw, 0, cw, cw, { premultiplyAlpha: "none", colorSpaceConversion: "none" });
        upLayer(L.c, "rgba8", i, b, false);
        b.close();
      }
      st.close();
      return L;
    }
    async zone(k, o = {}) {
      const m = this.A.ix.zones[k], z = this.Z[k] = { name: k, m, prog: "arch", plates: m.plates.map((p) => ({ ...p })), keys: m.keys, trees: [], models: [], join: [0, 0, 0, 0], slab: 0, amb: 1, bnc: 1, paint: [], gnd: [0.42, 0.36, 0.28], ...o };
      [z.g, z.s, z.lt] = await Promise.all([this.mesh("g:" + k), this.mesh("p:" + k), this.lights(k)]);
      const q2 = this.A.ix["q:" + k], b = await this.A.zip("q:" + k);
      z.pb = { t: this.tex3(q2.n_[0] * 4, q2.n_[1], q2.n_[2] * 6, new Uint16Array(b.buffer)), box: q2.box, n: q2.n_, d: new Uint16Array(b.buffer) };
      z.trees = m.trees.map((t) => ({ p: t.p, s: t.s, c: [Math.cos(t.r), Math.sin(t.r)], only: t.o, grow: 1 }));
      z.pu = plateUni(this.A.ix, z.plates);
      const lo2 = z.g.lo, hi = V.add(z.g.lo, z.g.sz);
      z.box = o.box || [lo2, hi];
      return z;
    }
    async model(k) {
      const M = this.M[k] = {};
      [M.g, M.lt] = await Promise.all([this.mesh("g:" + k), this.lights(k)]);
      M.ang = 0;
      return M;
    }
    async tree() {
      const e = this.A.ix.trunk, b = await this.A.zip("trunk"), nv = e.nv, h = new Uint16Array(b.buffer, 0, nv * 9), a = new Uint16Array(nv * 9);
      for (let c = 0; c < 9; c++) for (let i = 0; i < nv; i++) a[i * 9 + c] = h[c * nv + i];
      const t = this.T = {};
      t.vao = gl.createVertexArray();
      gl.bindVertexArray(t.vao);
      gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
      gl.bufferData(gl.ARRAY_BUFFER, a, gl.STATIC_DRAW);
      for (let i = 0; i < 3; i++) {
        gl.enableVertexAttribArray(i);
        gl.vertexAttribPointer(i, 3, gl.HALF_FLOAT, false, 18, i * 6);
      }
      gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer());
      gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, b.slice(nv * 18), gl.STATIC_DRAW);
      t.n = e.ni;
      const l = await this.A.zip("leaves"), n = this.A.ix.leaves.n_, s = new Uint16Array(l.buffer), d = new Uint16Array(n * 12);
      for (let c = 0; c < 12; c++) for (let i = 0; i < n; i++) d[i * 12 + c] = s[c * n + i];
      t.leaf = this.leafBuf(d, n);
      return t;
    }
    leafBuf(d, n) {
      const v = gl.createVertexArray();
      gl.bindVertexArray(v);
      gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
      gl.bufferData(gl.ARRAY_BUFFER, d, gl.STATIC_DRAW);
      const f = d instanceof Float32Array, b = f ? 4 : 2;
      for (let i = 0; i < 3; i++) {
        gl.enableVertexAttribArray(i);
        gl.vertexAttribPointer(i, 4, f ? gl.FLOAT : gl.HALF_FLOAT, false, 12 * b, i * 4 * b);
        gl.vertexAttribDivisor(i, 1);
      }
      gl.bindVertexArray(null);
      return { vao: v, n };
    }
    grass(list) {
      const d = new Float32Array(list.length * 12);
      list.forEach((g, i) => d.set(g, i * 12));
      return this.leafBuf(d, list.length);
    }
    resize(w, h) {
      this.W = w;
      this.H = h;
      const s = this.q.scale, rw = Math.max(2, Math.round(w * s)), rh = Math.max(2, Math.round(h * s));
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
    sunOf(z) {
      const s = z.sun || this.sun, L = sunDir(s.az, s.el), up = Math.abs(L[1]) > 0.99 ? [0, 0, 1] : [0, 1, 0], X = V.norm(V.cross(up, L));
      return { L, X, Y: V.cross(L, X), C: V.mul(s.col, s.pow), el: s.el, az: s.az };
    }
    // ---- shadows: fit a box in light space, draw 16 thin suns
    fit(z, box, s) {
      const [a, b] = box, c = V.mul(V.add(a, b), 0.5), h = V.mul(V.sub(b, a), 0.5), p = (v) => Math.abs(v[0]) * h[0] + Math.abs(v[1]) * h[1] + Math.abs(v[2]) * h[2];
      const hx = p(s.X) + 0.05, hy = p(s.Y) + 0.05;
      const [A, B] = z.cast || z.box, H = V.mul(V.sub(B, A), 0.5), cc = V.mul(V.add(A, B), 0.5);
      const pr = (v) => Math.abs(v[0]) * H[0] + Math.abs(v[1]) * H[1] + Math.abs(v[2]) * H[2];
      const d = Math.abs(V.dot(V.sub(cc, c), s.L));
      const hz = pr(s.L) + d + 0.2;
      return { C: c, S: [0.5 / hx, 0.5 / hy, 0.5 / hz, Math.max(hx, hy) * 2 / this.q.sh * 1.5] };
    }
    shadow(z, si, box, s, extra = "") {
      const T = this.sets[si];
      const f = this.fit(z, box, s);
      const key = [z.name, s.az.toFixed(4), s.el.toFixed(4), f.C.map((x) => x.toFixed(3)), extra].join("|");
      T.C = f.C;
      T.S = f.S;
      T.L = s;
      if (T.key === key) return T;
      T.key = key;
      this.drawn = 1;
      gl.enable(gl.DEPTH_TEST);
      gl.depthMask(true);
      gl.depthFunc(gl.LEQUAL);
      gl.viewport(0, 0, this.q.sh, this.q.sh);
      gl.enable(gl.POLYGON_OFFSET_FILL);
      gl.polygonOffset(1.5, 3);
      const U = { uSun: s.L, uSX: s.X, uSY: s.Y, uShC: f.C, uShS: f.S };
      const P = this.P;
      for (let i = 0; i < this.q.nl; i++) {
        gl.bindFramebuffer(gl.FRAMEBUFFER, T.fb[i]);
        gl.clear(gl.DEPTH_BUFFER_BIT);
        const uO = this.offU.subarray(i * 4, i * 4 + 4);
        P.sh.use().set({ ...U, uO, uR: I3, uT: [0, 0, 0, 1] });
        for (const m of [z.g, z.s]) if (m) {
          P.sh.set({ uB0: m.lo, uB1: m.sz });
          gl.bindVertexArray(m.vao);
          gl.drawElements(gl.TRIANGLES, m.cn, m.t, 0);
        }
        for (const q2 of z.models) {
          if (q2.p[0] + q2.r < box[0][0] - 1 || q2.p[0] - q2.r > box[1][0] + 1) continue;
          const m = q2.M.g;
          P.sh.set({ uB0: m.lo, uB1: m.sz, uR: q2.R, uT: [...q2.p, q2.s] });
          gl.bindVertexArray(m.vao);
          gl.drawElements(gl.TRIANGLES, m.cn, m.t, 0);
        }
        for (const t of z.trees) {
          if (t.grow <= 0.01) continue;
          const u = { ...U, uO, uTm: this.time, uWind: this.wind, uGrow: t.grow, uT: [...t.p, t.s * t.grow], uC: t.c };
          if (!t.leaf) {
            P.trunkSh.use().set(u);
            gl.bindVertexArray(this.T.vao);
            gl.drawElements(gl.TRIANGLES, this.T.n, gl.UNSIGNED_SHORT, 0);
          }
          const l = t.leaf || this.T.leaf;
          P.leafSh.use().set({ ...u, uLw: t.lw || 0.155 });
          gl.bindVertexArray(l.vao);
          gl.drawArraysInstanced(gl.TRIANGLES, 0, 6, l.n);
        }
      }
      gl.disable(gl.POLYGON_OFFSET_FILL);
      return T;
    }
    cam(c, w, h, jx = 0, jy = 0) {
      const t = Math.tan(c.fov * rad / 2), a = w / h, n = c.near || 0.04, f = 9e3, s = c.shift || 0;
      const T = t * (1 + 2 * s), B = -t * (1 - 2 * s), r = t * a;
      const ox = jx * 2 * r / w, oy = jy * (T - B) / h;
      const fr = [-r + ox, B + oy, r + ox, T + oy];
      const v = view(c.eye, c.dir, c.up || [0, 1, 0]);
      return { vp: mul4(frustum(fr[0] * n, fr[2] * n, fr[1] * n, fr[3] * n, n, f), v), fr, rx: [v[0], v[4], v[8]], ry: [v[1], v[5], v[9]], rz: [v[2], v[6], v[10]] };
    }
    blend(z, el) {
      const K = z.keys, n = z.lt.n - 1;
      if (n < 2) return [1, 1, 0];
      let i = 1;
      while (i < n - 1 && (K[0][1] < K[1][1] ? K[i][1] < el : K[i][1] > el)) i++;
      const a = K[i - 1][1], b = K[i][1];
      return [i, i + 1, cl((el - a) / (b - a))];
    }
    amb6(z, p, el) {
      const q2 = z.pb, [nx, ny, nz] = q2.n, b = q2.box, c = [(p[0] - b[0]) / (b[3] - b[0]) * (nx - 1), (p[1] - b[1]) / (b[4] - b[1]) * (ny - 1), (p[2] - b[2]) / (b[5] - b[2]) * (nz - 1)].map((v, i) => cl(v, 0, q2.n[i] - 1.001)), i0 = c.map(Math.floor), f = c.map((v, i) => v - i0[i]), [k0, k1, k] = this.blend(z, el), o = new Float32Array(18);
      const at = (s, d, x, y, w, ch) => h2f(q2.d[(((d * nz + w) * ny + y) * nx * 4 + s * nx + x) * 4 + ch]);
      for (let d = 0; d < 6; d++) for (let ch = 0; ch < 3; ch++) {
        let v = 0;
        for (let m = 0; m < 8; m++) {
          const x = Math.min(nx - 1, i0[0] + (m & 1)), y = Math.min(ny - 1, i0[1] + (m >> 1 & 1)), w = Math.min(nz - 1, i0[2] + (m >> 2 & 1)), g = (m & 1 ? f[0] : 1 - f[0]) * (m >> 1 & 1 ? f[1] : 1 - f[1]) * (m >> 2 & 1 ? f[2] : 1 - f[2]);
          if (g) v += g * (at(0, d, x, y, w, ch) * z.amb + (at(k0, d, x, y, w, ch) * (1 - k) + at(k1, d, x, y, w, ch) * k) * z.bnc);
        }
        o[d * 3 + ch] = v;
      }
      return o;
    }
    common(c, z, s, T, T2) {
      const e = z.env && !this.capturing ? z.env : null;
      return { uEye: c.eye, uSun: s.L, uSunC: s.C, uNoise: this.tNoise, uAmb: [z.amb, z.bnc, e ? 1 : 0, 0], uSky: this.tSky, uSh: T.t, uShC: T.C, uShS: T.S, uSh2: (T2 || this.sets[1]).t, uShC2: T2 ? T2.C : [1e5, 0, 0], uShS2: T2 ? T2.S : [1, 1, 1, 0], uSX: s.X, uSY: s.Y, uOff: this.offU, uNL: this.q.nl, uSdf: this.tSdf, uTA: this.tx[0][0], uTN: this.tx[0][1], uTa: this.tx[1][0], uTn: this.tx[1][1], uEnv: e ? e.t : this.blackCube.t, uEP: e ? e.P : [0, 0, 0], uEA: e ? e.A : [-1, -1, -1], uEB: e ? e.B : [1, 1, 1], uEL: e ? e.lv : 0, ...z.pu };
    }
    drawZone(c, C, z, T, T2) {
      const s = T.L, u = this.common(c, z, s, T, T2), [k0, k1, k] = this.blend(z, s.el), lt = z.lt;
      const pr = this.P[z.prog].use().set({ ...u, uVP: C.vp, uB0: z.g.lo, uB1: z.g.sz, uL: lt.t, uLC: lt.c, uLK: [lt.M[0], lt.M[k0], lt.M[k1], k], uLI: [k0, k1, 0], uJoin: z.join, uSlab: z.slab, uRefl: z.refl || [0, 0, 0, 0], uReflC: z.reflC || [0.4, 0.39, 0.37], uPaint: z.paintT || this.white, uQn: z.paintT ? z.paint.length : 0, ...z.pq || {}, ...z.uni || {} });
      gl.bindVertexArray(z.g.vao);
      gl.drawElements(gl.TRIANGLES, z.g.n, z.g.t, 0);
      if (z.s) {
        const q2 = z.pb;
        this.P.prop.use().set({ ...u, uVP: C.vp, uB0: z.s.lo, uB1: z.s.sz, uPb: q2.t, uPA: q2.box.slice(0, 3), uPB: q2.box.slice(3), uPN: q2.n, uPI: [k0, k1, k] });
        gl.bindVertexArray(z.s.vao);
        gl.drawElements(gl.TRIANGLES, z.s.n, z.s.t, 0);
      }
      for (const q2 of z.models) {
        if (q2.hide) continue;
        const m = q2.M;
        q2.a6 = this.amb6(z, [q2.p[0], q2.p[1] + 0.35, q2.p[2]], s.el);
        this.P.model.use().set({ ...u, uVP: C.vp, uB0: m.g.lo, uB1: m.g.sz, uR: q2.R, uT: [...q2.p, q2.s], uL: m.lt.t, uLC: m.lt.c, uLK: [m.lt.M[0], 1, 1, 0], uLI: [0, 0, 0], uA6: q2.a6 });
        gl.bindVertexArray(m.g.vao);
        gl.drawElements(gl.TRIANGLES, m.g.n, m.g.t, 0);
      }
      for (const t of z.trees) {
        if (t.only === "sun" || t.grow <= 0.01) continue;
        const w = { ...u, uVP: C.vp, uTm: this.time, uWind: this.wind, uGrow: t.grow, uT: [...t.p, t.s * t.grow], uC: t.c, uGnd: t.gnd || z.gnd, uTreeC: [t.p[0], t.p[1] + 2.73 * t.s * t.grow, t.p[2]], uTreeR: 1.61 * t.s * t.grow };
        if (!t.leaf) {
          this.P.trunk.use().set(w);
          gl.bindVertexArray(this.T.vao);
          gl.drawElements(gl.TRIANGLES, this.T.n, gl.UNSIGNED_SHORT, 0);
        }
        const l = t.leaf || this.T.leaf, cc = t.col || [[0.05, 0.072, 0.03], [0.092, 0.115, 0.052], [0.185, 0.205, 0.16], [0.11, 0.132, 0.028]];
        this.P.leaf.use().set({ ...w, uLw: t.lw || 0.155, uLc0: cc[0], uLc1: cc[1], uLu: cc[2], uLt: cc[3], ...t.leaf ? { uTreeR: 1e-3 } : {} });
        gl.bindVertexArray(l.vao);
        gl.drawArraysInstanced(gl.TRIANGLES, 0, 6, l.n);
      }
    }
    drawSky(c, C, z, T) {
      gl.depthFunc(gl.LEQUAL);
      this.P.sky.use().set({ ...this.common(c, z, T.L, T), uRx: C.rx, uRy: C.ry, uRz: C.rz, uFr: C.fr, uSea: c.sea ?? -42, uTm: this.time });
      quad();
    }
    // list: [{z,box,box2,clip}] each with its shadow set ready
    frame(c, list, o = {}) {
      const jx = o.jx || 0, jy = o.jy || 0;
      const C = this.cam(c, this.rt.w, this.rt.h, jx, jy);
      this.rt.bind();
      gl.enable(gl.DEPTH_TEST);
      gl.depthMask(true);
      gl.depthFunc(gl.LEQUAL);
      gl.disable(gl.CULL_FACE);
      gl.clearColor(0, 0, 0, 1);
      gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
      for (const e of list) {
        if (e.sc) {
          gl.enable(gl.SCISSOR_TEST);
          gl.scissor(0, Math.round(e.sc[0] * this.rt.h), this.rt.w, Math.round((e.sc[1] - e.sc[0]) * this.rt.h));
        }
        this.drawZone(c, C, e.z, e.T, e.T2);
        if (e.sky !== false) this.drawSky(c, C, e.z, e.T);
        if (e.sc) gl.disable(gl.SCISSOR_TEST);
      }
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
      this.P.post.use().set({ uC: src, uBl: this.bl[3].t, uG: [Math.pow(2, c.ev ?? 0.8), c.bloom ?? 0.022, 0, 0], uCdl: c.cdl || [1, 0, 1.1, 1.12], uDi: 1 });
      quad();
    }
    // ---- surroundings for reflections
    mkCube(n) {
      const t = gl.createTexture();
      gl.activeTexture(gl.TEXTURE15);
      gl.bindTexture(gl.TEXTURE_CUBE_MAP, t);
      const lv = Math.floor(Math.log2(n)) + 1;
      gl.texStorage2D(gl.TEXTURE_CUBE_MAP, lv, gl.RGBA16F, n, n);
      gl.texParameteri(gl.TEXTURE_CUBE_MAP, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
      gl.texParameteri(gl.TEXTURE_CUBE_MAP, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
      return { t, n, lv: lv - 1 };
    }
    capture(z, list, P, A, B, n = 256, faces = [0, 1, 2, 3, 4, 5]) {
      if (!z.env) {
        z.env = { ...this.mkCube(n), P, A, B };
      }
      const e = z.env;
      e.P = P;
      e.A = A;
      e.B = B;
      if (!this.cfb) {
        this.cfb = gl.createFramebuffer();
        this.crb = gl.createRenderbuffer();
        this.cn = 0;
      }
      gl.bindFramebuffer(gl.FRAMEBUFFER, this.cfb);
      if (this.cn !== n) {
        gl.bindRenderbuffer(gl.RENDERBUFFER, this.crb);
        gl.renderbufferStorage(gl.RENDERBUFFER, gl.DEPTH_COMPONENT24, n, n);
        gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.RENDERBUFFER, this.crb);
        this.cn = n;
      }
      this.capturing = 1;
      const D = [[[1, 0, 0], [0, -1, 0]], [[-1, 0, 0], [0, -1, 0]], [[0, 1, 0], [0, 0, 1]], [[0, -1, 0], [0, 0, -1]], [[0, 0, 1], [0, -1, 0]], [[0, 0, -1], [0, -1, 0]]];
      gl.enable(gl.DEPTH_TEST);
      gl.depthMask(true);
      gl.clearColor(0, 0, 0, 1);
      for (const f of faces) {
        gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_CUBE_MAP_POSITIVE_X + f, e.t, 0);
        gl.viewport(0, 0, n, n);
        gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
        const c = { eye: P, dir: D[f][0], up: D[f][1], fov: 90 }, C = this.cam(c, n, n);
        for (const q2 of list) this.drawZone(c, C, q2.z, q2.T, q2.T2);
        this.drawSky(c, C, list[0].z, list[0].T);
        gl.bindFramebuffer(gl.FRAMEBUFFER, this.cfb);
      }
      this.capturing = 0;
      gl.activeTexture(gl.TEXTURE15);
      gl.bindTexture(gl.TEXTURE_CUBE_MAP, e.t);
      gl.generateMipmap(gl.TEXTURE_CUBE_MAP);
    }
  };

  // src/dev.js
  var q = new URLSearchParams(location.search);
  window.__keep = 1;
  var lo = +(q.get("sh") || 1024);
  var suncol = (el) => {
    const K = [[0, [1, 0.42, 0.16], 4.2], [7, [1, 0.62, 0.32], 5.2], [14, [1, 0.72, 0.45], 6], [22, [1, 0.78, 0.55], 6.45], [30, [1, 0.82, 0.62], 6.7], [45, [1, 0.87, 0.7], 7], [90, [1, 0.87, 0.7], 7]];
    let i = 1;
    while (K[i][0] < el) i++;
    const a = K[i - 1], b = K[i], k = (el - a[0]) / (b[0] - a[0]);
    return { col: V.mix(a[1], b[1], k), pow: a[2] + (b[2] - a[2]) * k };
  };
  (async () => {
    const A = new Assets(await (await fetch("assets.bin")).arrayBuffer());
    window.E = new Engine(document.querySelector("canvas"), { ms: 1, sh: lo, nl: +(q.get("nl") || 16) });
    window.A = A;
    const names = (q.get("z") || "a1").split(",");
    await E.base(A);
    await E.textures(["board", "panel", "floor", "cut", "earth", "oak", "ply", "pine", "gravel", "lime", "plaster", "rust"]);
    await E.tree();
    for (const k of names) await E.zone(k, window.OPT?.[k] || {});
    if (names.includes("b1") || q.get("m")) for (let i = 1; i <= 6; i++) await E.model("m" + i);
    const W = innerWidth, H = innerHeight;
    E.resize(W, H);
    const h = (k, b) => {
      let f = 1, r = 0;
      while (k > 0) {
        f /= b;
        r += f * (k % b);
        k = Math.floor(k / b);
      }
      return r;
    };
    window.shot = (nm, cam, sun, n = 1, o = {}) => {
      const s = { ...sun, ...suncol(sun.el), ...o.sun || {} };
      E.sun = s;
      const ls = nm.split(",").map((k, i) => {
        const z = E.Z[k];
        Object.assign(z, o[k] || {});
        return { z, T: E.shadow(z, i, o.box || z.box, E.sunOf(z), Math.random()) };
      });
      if (o.env) {
        E.capture(ls[0].z, ls, ...o.env);
      }
      E.acc = 0;
      for (let i = 0; i < n; i++) E.frame(cam, ls, { acc: n > 1, jx: n > 1 ? h(i + 1, 2) - 0.5 : 0, jy: n > 1 ? h(i + 1, 3) - 0.5 : 0 });
      gl.finish();
      return gl.getError();
    };
    window.ref = (k, i, n = 1, o = {}) => {
      const r = A.ix.zones[k].refs[i];
      const dir = V.norm(V.sub(r.look, r.eye));
      return shot(k, { eye: r.eye, dir, fov: r.fov, shift: r.shift || 0, ev: r.expo }, { az: r.az, el: r.el }, n, o);
    };
    document.title = "ready 0";
  })().catch((e) => {
    console.error("FAIL", e.message, e.stack);
    document.title = "fail";
  });
})();
