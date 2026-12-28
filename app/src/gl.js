export function makeGL(cv){const gl=cv.getContext('webgl2',{antialias:false,depth:false,stencil:false,alpha:false,powerPreference:'high-performance',preserveDrawingBuffer:false});
 if(!gl)return null;gl.getExtension('EXT_color_buffer_float');gl.getExtension('EXT_color_buffer_half_float');gl.getExtension('OES_texture_float_linear');return gl;}
export function prog(gl,vs,fs){const p=gl.createProgram();const s=[[gl.VERTEX_SHADER,vs],[gl.FRAGMENT_SHADER,fs]].map(([t,src])=>{const o=gl.createShader(t);gl.shaderSource(o,src);gl.compileShader(o);gl.attachShader(p,o);return o;});
 gl.linkProgram(p);return {p,s,vs,fs,u:null};}
export function ready(gl,o){if(o.u)return o;if(!gl.getProgramParameter(o.p,gl.LINK_STATUS)){for(const s of o.s){const l=gl.getShaderInfoLog(s);if(l)console.error('SHADER',l);}console.error('LINK',gl.getProgramInfoLog(o.p));window.__why&&!gl.isContextLost()&&window.__why('shader, '+String(gl.getProgramInfoLog(o.p)).slice(0,160));}
 o.u={};const n=gl.getProgramParameter(o.p,gl.ACTIVE_UNIFORMS);for(let i=0;i<n;i++){const a=gl.getActiveUniform(o.p,i);const nm=a.name.replace(/\[0\]$/,'');o.u[nm]={l:gl.getUniformLocation(o.p,a.name),t:a.type,s:a.size};}return o;}
export function setU(gl,o,vals,units){for(const k in vals){const u=o.u[k];if(!u)continue;const v=vals[k];switch(u.t){
 case gl.FLOAT:gl.uniform1f(u.l,v);break;case gl.FLOAT_VEC2:gl.uniform2fv(u.l,v);break;case gl.FLOAT_VEC3:gl.uniform3fv(u.l,v);break;case gl.FLOAT_VEC4:gl.uniform4fv(u.l,v);break;
 case gl.INT:gl.uniform1i(u.l,v);break;case gl.INT_VEC2:gl.uniform2iv(u.l,v);break;case gl.FLOAT_MAT3:gl.uniformMatrix3fv(u.l,false,v);break;case gl.FLOAT_MAT4:gl.uniformMatrix4fv(u.l,false,v);break;
 case gl.SAMPLER_2D:case gl.UNSIGNED_INT_SAMPLER_2D:{let n=units.n++;gl.activeTexture(gl.TEXTURE0+n);gl.bindTexture(gl.TEXTURE_2D,v);gl.uniform1i(u.l,n);}break;}}}
export function tex(gl,w,h,ifmt,fmt,type,data,o={}){const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_ALIGNMENT,1);gl.texImage2D(gl.TEXTURE_2D,0,ifmt,w,h,0,fmt,type,data||null);
 const f=o.nearest?gl.NEAREST:gl.LINEAR;gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,f);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,o.mip?gl.LINEAR_MIPMAP_LINEAR:f);
 gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,o.wrap||o.wrapS?gl.REPEAT:gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,o.wrap?gl.REPEAT:gl.CLAMP_TO_EDGE);if(o.mip)gl.generateMipmap(gl.TEXTURE_2D);
 if(o.aniso){const e=gl.getExtension('EXT_texture_filter_anisotropic');if(e)gl.texParameterf(gl.TEXTURE_2D,e.TEXTURE_MAX_ANISOTROPY_EXT,o.aniso);}return t;}
export function fbo(gl,w,h,fmts){const f=gl.createFramebuffer();const t=fmts.map(([i,fm,ty,o])=>tex(gl,w,h,i,fm,ty,null,o||{}));gl.bindFramebuffer(gl.FRAMEBUFFER,f);t.forEach((x,i)=>gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0+i,gl.TEXTURE_2D,x,0));gl.drawBuffers(t.map((_,i)=>gl.COLOR_ATTACHMENT0+i));return {f,t,w,h};}
