// tiny WebGL2 kit
export function makeGL(canvas){
  const gl=canvas.getContext('webgl2',{antialias:false,alpha:false,depth:false,stencil:false,powerPreference:'high-performance',preserveDrawingBuffer:false});
  if(!gl)return null;
  if(!gl.getExtension('EXT_color_buffer_float'))return null;gl.getExtension('EXT_color_buffer_half_float');gl.getExtension('OES_texture_float_linear');gl.getExtension('EXT_float_blend');
  gl.pixelStorei(gl.UNPACK_ALIGNMENT,1);gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);
  const vao=gl.createVertexArray();gl.bindVertexArray(vao);gl.disable(gl.DITHER);
  const par=gl.getExtension('KHR_parallel_shader_compile');
  const FS='#version 300 es\n';const VS=FS+'void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(p*2.-1.,0.,1.);}';
  const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);return o};
  const K={gl,par,
    prog(fs,vs){const p=gl.createProgram(),v=sh(gl.VERTEX_SHADER,vs?FS+vs:VS),f=sh(gl.FRAGMENT_SHADER,FS+fs);gl.attachShader(p,v);gl.attachShader(p,f);gl.linkProgram(p);
      const o={p,u:null,ready:false,done(){if(o.ready)return true;if(par&&!gl.getProgramParameter(p,par.COMPLETION_STATUS_KHR))return false;return o.fin()},
        fin(){if(!gl.getProgramParameter(p,gl.LINK_STATUS)){const e=(gl.getShaderInfoLog(v)||'')+(gl.getShaderInfoLog(f)||'')+gl.getProgramInfoLog(p);console.error('GLSL '+e.slice(0,1500));o.bad=true;o.ready=true;o.u={};return true}
          o.u={};const n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);for(let i=0;i<n;i++){const a=gl.getActiveUniform(p,i);const nm=a.name.replace('[0]','');o.u[nm]={l:gl.getUniformLocation(p,a.name),t:a.type,n:a.size}}o.ready=true;return true}};
      return o},
    use(o,un){if(!o.ready)o.fin();gl.useProgram(o.p);let tu=0;for(const k in un){const d=o.u[k];if(!d)continue;const v=un[k];
      switch(d.t){case gl.FLOAT:d.n>1||v.length?gl.uniform1fv(d.l,v):gl.uniform1f(d.l,v);break;case gl.FLOAT_VEC2:gl.uniform2fv(d.l,v);break;case gl.FLOAT_VEC3:gl.uniform3fv(d.l,v);break;case gl.FLOAT_VEC4:gl.uniform4fv(d.l,v);break;case gl.INT:case gl.BOOL:gl.uniform1i(d.l,v);break;case gl.FLOAT_MAT3:gl.uniformMatrix3fv(d.l,false,v);break;
      default:gl.activeTexture(gl.TEXTURE0+tu);gl.bindTexture(d.t===gl.SAMPLER_2D_ARRAY?gl.TEXTURE_2D_ARRAY:gl.TEXTURE_2D,(v&&v.t)||v);gl.uniform1i(d.l,tu++)}}},
    tex(w,h,ifmt,fmt,type,data,o={}){const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);
      if(o.levels){gl.texStorage2D(gl.TEXTURE_2D,o.levels,gl[ifmt],w,h);if(data)gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,w,h,gl[fmt],gl[type],data)}else gl.texImage2D(gl.TEXTURE_2D,0,gl[ifmt],w,h,0,gl[fmt],gl[type],data||null);
      const f=o.near?gl.NEAREST:gl.LINEAR;gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,o.levels?gl.LINEAR_MIPMAP_LINEAR:f);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,f);
      gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,o.repS?gl.REPEAT:o.mir?gl.MIRRORED_REPEAT:gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,o.mir?gl.MIRRORED_REPEAT:gl.CLAMP_TO_EDGE);
      return {t,w,h}},
    rt(w,h,ifmt='RGBA16F',fmt='RGBA',type='HALF_FLOAT',o={},n=1){const ts=[];for(let i=0;i<n;i++)ts.push(K.tex(w,h,ifmt,fmt,type,null,o));const f=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,f);
      ts.forEach((t,i)=>gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0+i,gl.TEXTURE_2D,t.t,0));gl.drawBuffers(ts.map((_,i)=>gl.COLOR_ATTACHMENT0+i));
      return {f,w,h,t:ts[0].t,ts,free(){ts.forEach(t=>gl.deleteTexture(t.t));gl.deleteFramebuffer(f)}}},
    to(r,x=0,y=0,w,h){gl.bindFramebuffer(gl.FRAMEBUFFER,r?r.f:null);gl.viewport(x,y,w||(r?r.w:gl.drawingBufferWidth),h||(r?r.h:gl.drawingBufferHeight))},
    tri(){gl.drawArrays(gl.TRIANGLES,0,3)},
    grid(w,h){const a=new Uint32Array((w-1)*(h-1)*6);let k=0;for(let y=0;y<h-1;y++)for(let x=0;x<w-1;x++){const i=y*w+x;a[k++]=i;a[k++]=i+1;a[k++]=i+w;a[k++]=i+1;a[k++]=i+w+1;a[k++]=i+w}const b=gl.createBuffer();gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,b);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,a,gl.STATIC_DRAW);return{b,n:k}},
    mip(t){gl.bindTexture(gl.TEXTURE_2D,t.t||t);gl.generateMipmap(gl.TEXTURE_2D)}
  };
  return K;
}
