(()=>{var Bl=0,ah=1,jl=2;var ms=1,Gl=2,Si=3,yn=0,Wt=1,jt=2,an=0,Ai=1,nh=2,ih=3,sh=4,Mn=5;var ja=100,Hl=101,Vl=102,Wl=103,$r=104,ql=200,Gn=201,Xl=202,Jl=203,rh=204,Ei=205,Kl=206,Yl=207,Zl=208,Ql=209,$l=210,ed=211,td=212,eo=213,to=214,mr=0,gr=1,xr=2,di=3,vr=4,yr=5,Mr=6,_r=7,oh=0,ad=1,nd=2,xa=0,ch=1,hh=2,lh=3,dh=4,fh=5,uh=6,bh=7;var ph=300,nn=301,_n=302,gs=303,xs=304,fi=1e3,Da=1001,ui=1002,gt=1003,ao=1004;var mh=1005;var _t=1006,id=1007;var ka=1008;var ta=1009,gh=1010,xh=1011,Ti=1012,no=1013,ca=1014,ha=1015,la=1016,io=1017,so=1018,Hn=1020,vh=35902,yh=35899,Mh=1021,_h=1022,da=1023,La=1026,Ga=1027,ro=1028,oo=1029,wn=1030,co=1031;var ho=1033,vs=33776,ys=33777,Ms=33778,_s=33779,lo=35840,fo=35841,uo=35842,bo=35843,po=36196,mo=37492,go=37496,xo=37488,vo=37489,ws=37490,yo=37491,Mo=37808,_o=37809,wo=37810,So=37811,Ao=37812,Eo=37813,To=37814,Ro=37815,Io=37816,Co=37817,ko=37818,Po=37819,No=37820,Fo=37821,Do=36492,Lo=36494,Uo=36495,Oo=36283,zo=36284,Ss=36285,Bo=36286;var qi=2300,wr=2301,br=2302,Wc=2303,qc=2400,Xc=2401,Jc=2402;var sd=3200;var jo=0,rd=1,fa="",Ht="srgb",Ln="srgb-linear",Xi="linear",ut="srgb";var pr=7680;var od=519,cd=512,hd=513,ld=514,As=515,dd=516,fd=517,wh=518,Sh=519,ud=35044,Es=35048;var Ri="300 es",pa=2e3,bi=2001;function If(i){for(let e=i.length-1;e>=0;--e)if(i[e]>=65535)return!0;return!1}var Cf={Int8Array,Uint8Array,Uint8ClampedArray,Int16Array,Uint16Array,Int32Array,Uint32Array,Float32Array,Float64Array};typeof Float16Array<"u"&&(Cf.Float16Array=Float16Array);function kf(i){return ArrayBuffer.isView(i)&&!(i instanceof DataView)}function Ji(i){return document.createElementNS("http://www.w3.org/1999/xhtml",i)}function bd(){let i=Ji("canvas");return i.style.display="block",i}var rl={},pi=null;function Ah(...i){let e="THREE."+i.shift();pi?pi("log",e,...i):console.log(e,...i)}function pd(i){let e=i[0];if(typeof e=="string"&&e.startsWith("TSL:")){let t=i[1];t&&t.isStackTrace?i[0]+=" "+t.getLocation():i[1]='Stack trace not available. Enable "THREE.Node.captureStackTrace" to capture stack traces.'}return i}function je(...i){i=pd(i);let e="THREE."+i.shift();if(pi)pi("warn",e,...i);else{let t=i[0];t&&t.isStackTrace?console.warn(t.getError(e)):console.warn(e,...i)}}function ze(...i){i=pd(i);let e="THREE."+i.shift();if(pi)pi("error",e,...i);else{let t=i[0];t&&t.isStackTrace?console.error(t.getError(e)):console.error(e,...i)}}function ma(...i){let e=i.join(" ");e in rl||(rl[e]=!0,je(...i))}function md(i,e,t){return new Promise(function(a,n){function s(){switch(i.clientWaitSync(e,i.SYNC_FLUSH_COMMANDS_BIT,0)){case i.WAIT_FAILED:n();break;case i.TIMEOUT_EXPIRED:setTimeout(s,t);break;default:a()}}setTimeout(s,t)})}var gd={[mr]:mr,[xr]:Mr,[vr]:vr,[di]:yr,[gr]:gr,[Mr]:xr,[_r]:_r,[yr]:di},Ua=class{addEventListener(e,t){this._listeners===void 0&&(this._listeners={});let a=this._listeners;a[e]===void 0&&(a[e]=[]),a[e].indexOf(t)===-1&&a[e].push(t)}hasEventListener(e,t){let a=this._listeners;return a===void 0?!1:a[e]!==void 0&&a[e].indexOf(t)!==-1}removeEventListener(e,t){let a=this._listeners;if(a===void 0)return;let n=a[e];if(n!==void 0){let s=n.indexOf(t);s!==-1&&n.splice(s,1)}}dispatchEvent(e){let t=this._listeners;if(t===void 0)return;let a=t[e.type];if(a!==void 0){e.target=this;let n=a.slice(0);for(let s=0,r=n.length;s<r;s++)n[s].call(this,e);e.target=null}}},Jt=["00","01","02","03","04","05","06","07","08","09","0a","0b","0c","0d","0e","0f","10","11","12","13","14","15","16","17","18","19","1a","1b","1c","1d","1e","1f","20","21","22","23","24","25","26","27","28","29","2a","2b","2c","2d","2e","2f","30","31","32","33","34","35","36","37","38","39","3a","3b","3c","3d","3e","3f","40","41","42","43","44","45","46","47","48","49","4a","4b","4c","4d","4e","4f","50","51","52","53","54","55","56","57","58","59","5a","5b","5c","5d","5e","5f","60","61","62","63","64","65","66","67","68","69","6a","6b","6c","6d","6e","6f","70","71","72","73","74","75","76","77","78","79","7a","7b","7c","7d","7e","7f","80","81","82","83","84","85","86","87","88","89","8a","8b","8c","8d","8e","8f","90","91","92","93","94","95","96","97","98","99","9a","9b","9c","9d","9e","9f","a0","a1","a2","a3","a4","a5","a6","a7","a8","a9","aa","ab","ac","ad","ae","af","b0","b1","b2","b3","b4","b5","b6","b7","b8","b9","ba","bb","bc","bd","be","bf","c0","c1","c2","c3","c4","c5","c6","c7","c8","c9","ca","cb","cc","cd","ce","cf","d0","d1","d2","d3","d4","d5","d6","d7","d8","d9","da","db","dc","dd","de","df","e0","e1","e2","e3","e4","e5","e6","e7","e8","e9","ea","eb","ec","ed","ee","ef","f0","f1","f2","f3","f4","f5","f6","f7","f8","f9","fa","fb","fc","fd","fe","ff"];var xc=Math.PI/180,Sr=180/Math.PI;function Ii(){let i=Math.random()*4294967295|0,e=Math.random()*4294967295|0,t=Math.random()*4294967295|0,a=Math.random()*4294967295|0;return(Jt[i&255]+Jt[i>>8&255]+Jt[i>>16&255]+Jt[i>>24&255]+"-"+Jt[e&255]+Jt[e>>8&255]+"-"+Jt[e>>16&15|64]+Jt[e>>24&255]+"-"+Jt[t&63|128]+Jt[t>>8&255]+"-"+Jt[t>>16&255]+Jt[t>>24&255]+Jt[a&255]+Jt[a>>8&255]+Jt[a>>16&255]+Jt[a>>24&255]).toLowerCase()}function Qe(i,e,t){return Math.max(e,Math.min(t,i))}function Pf(i,e){return(i%e+e)%e}function vc(i,e,t){return(1-t)*i+t*e}function Go(i){return Math.pow(2,Math.floor(Math.log2(i)))}function Eh(i){switch(i.constructor){case Uint32Array:return 4294967295;case Uint16Array:return 65535;case Uint8Array:case Uint8ClampedArray:return 255;case Int32Array:return 2147483647;case Int16Array:return 32767;case Int8Array:return 127;default:return}}function Nf(i,e){if(e.constructor===Float32Array||typeof Float16Array<"u"&&e.constructor===Float16Array)return i;let t=Eh(e);if(t===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.max(i/t,-1)}function Ff(i,e){if(e.constructor===Float32Array||typeof Float16Array<"u"&&e.constructor===Float16Array)return i;let t=Eh(e);if(t===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.round(i*t)}var oe=class{static{this.prototype.isVector2=!0}constructor(e=0,t=0){this.x=e,this.y=t}get width(){return this.x}set width(e){this.x=e}get height(){return this.y}set height(e){this.y=e}set(e,t){return this.x=e,this.y=t,this}setScalar(e){return this.x=e,this.y=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;default:throw new Error("THREE.Vector2: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;default:throw new Error("THREE.Vector2: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y)}copy(e){return this.x=e.x,this.y=e.y,this}add(e){return this.x+=e.x,this.y+=e.y,this}addScalar(e){return this.x+=e,this.y+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this}subScalar(e){return this.x-=e,this.y-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this}multiply(e){return this.x*=e.x,this.y*=e.y,this}multiplyScalar(e){return this.x*=e,this.y*=e,this}divide(e){return this.x/=e.x,this.y/=e.y,this}divideScalar(e){return this.multiplyScalar(1/e)}applyMatrix3(e){let t=this.x,a=this.y,n=e.elements;return this.x=n[0]*t+n[3]*a+n[6],this.y=n[1]*t+n[4]*a+n[7],this}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this}clamp(e,t){return this.x=Qe(this.x,e.x,t.x),this.y=Qe(this.y,e.y,t.y),this}clampScalar(e,t){return this.x=Qe(this.x,e,t),this.y=Qe(this.y,e,t),this}clampLength(e,t){let a=this.length();return this.divideScalar(a||1).multiplyScalar(Qe(a,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this}negate(){return this.x=-this.x,this.y=-this.y,this}dot(e){return this.x*e.x+this.y*e.y}cross(e){return this.x*e.y-this.y*e.x}lengthSq(){return this.x*this.x+this.y*this.y}length(){return Math.sqrt(this.x*this.x+this.y*this.y)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)}normalize(){return this.divideScalar(this.length()||1)}angle(){return Math.atan2(-this.y,-this.x)+Math.PI}angleTo(e){let t=Math.sqrt(this.lengthSq()*e.lengthSq());if(t===0)return Math.PI/2;let a=this.dot(e)/t;return Math.acos(Qe(a,-1,1))}distanceTo(e){return Math.sqrt(this.distanceToSquared(e))}distanceToSquared(e){let t=this.x-e.x,a=this.y-e.y;return t*t+a*a}manhattanDistanceTo(e){return Math.abs(this.x-e.x)+Math.abs(this.y-e.y)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this}lerpVectors(e,t,a){return this.x=e.x+(t.x-e.x)*a,this.y=e.y+(t.y-e.y)*a,this}equals(e){return e.x===this.x&&e.y===this.y}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this}rotateAround(e,t){let a=Math.cos(t),n=Math.sin(t),s=this.x-e.x,r=this.y-e.y;return this.x=s*a-r*n+e.x,this.y=s*n+r*a+e.y,this}random(){return this.x=Math.random(),this.y=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y}},zt=class{constructor(e=0,t=0,a=0,n=1){this.isQuaternion=!0,this._x=e,this._y=t,this._z=a,this._w=n}static slerpFlat(e,t,a,n,s,r,o){let c=a[n+0],h=a[n+1],d=a[n+2],p=a[n+3],u=s[r+0],l=s[r+1],b=s[r+2],g=s[r+3];if(p!==g||c!==u||h!==l||d!==b){let f=c*u+h*l+d*b+p*g;f<0&&(u=-u,l=-l,b=-b,g=-g,f=-f);let m=1-o;if(f<.9995){let M=Math.acos(f),w=Math.sin(M);m=Math.sin(m*M)/w,o=Math.sin(o*M)/w,c=c*m+u*o,h=h*m+l*o,d=d*m+b*o,p=p*m+g*o}else{c=c*m+u*o,h=h*m+l*o,d=d*m+b*o,p=p*m+g*o;let M=1/Math.sqrt(c*c+h*h+d*d+p*p);c*=M,h*=M,d*=M,p*=M}}e[t]=c,e[t+1]=h,e[t+2]=d,e[t+3]=p}static multiplyQuaternionsFlat(e,t,a,n,s,r){let o=a[n],c=a[n+1],h=a[n+2],d=a[n+3],p=s[r],u=s[r+1],l=s[r+2],b=s[r+3];return e[t]=o*b+d*p+c*l-h*u,e[t+1]=c*b+d*u+h*p-o*l,e[t+2]=h*b+d*l+o*u-c*p,e[t+3]=d*b-o*p-c*u-h*l,e}get x(){return this._x}set x(e){this._x=e,this._onChangeCallback()}get y(){return this._y}set y(e){this._y=e,this._onChangeCallback()}get z(){return this._z}set z(e){this._z=e,this._onChangeCallback()}get w(){return this._w}set w(e){this._w=e,this._onChangeCallback()}set(e,t,a,n){return this._x=e,this._y=t,this._z=a,this._w=n,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._w)}copy(e){return this._x=e.x,this._y=e.y,this._z=e.z,this._w=e.w,this._onChangeCallback(),this}setFromEuler(e,t=!0){let a=e._x,n=e._y,s=e._z,r=e._order,o=Math.cos,c=Math.sin,h=o(a/2),d=o(n/2),p=o(s/2),u=c(a/2),l=c(n/2),b=c(s/2);switch(r){case"XYZ":this._x=u*d*p+h*l*b,this._y=h*l*p-u*d*b,this._z=h*d*b+u*l*p,this._w=h*d*p-u*l*b;break;case"YXZ":this._x=u*d*p+h*l*b,this._y=h*l*p-u*d*b,this._z=h*d*b-u*l*p,this._w=h*d*p+u*l*b;break;case"ZXY":this._x=u*d*p-h*l*b,this._y=h*l*p+u*d*b,this._z=h*d*b+u*l*p,this._w=h*d*p-u*l*b;break;case"ZYX":this._x=u*d*p-h*l*b,this._y=h*l*p+u*d*b,this._z=h*d*b-u*l*p,this._w=h*d*p+u*l*b;break;case"YZX":this._x=u*d*p+h*l*b,this._y=h*l*p+u*d*b,this._z=h*d*b-u*l*p,this._w=h*d*p-u*l*b;break;case"XZY":this._x=u*d*p-h*l*b,this._y=h*l*p-u*d*b,this._z=h*d*b+u*l*p,this._w=h*d*p+u*l*b;break;default:je("Quaternion: .setFromEuler() encountered an unknown order: "+r)}return t===!0&&this._onChangeCallback(),this}setFromAxisAngle(e,t){let a=t/2,n=Math.sin(a);return this._x=e.x*n,this._y=e.y*n,this._z=e.z*n,this._w=Math.cos(a),this._onChangeCallback(),this}setFromRotationMatrix(e){let t=e.elements,a=t[0],n=t[4],s=t[8],r=t[1],o=t[5],c=t[9],h=t[2],d=t[6],p=t[10],u=a+o+p;if(u>0){let l=.5/Math.sqrt(u+1);this._w=.25/l,this._x=(d-c)*l,this._y=(s-h)*l,this._z=(r-n)*l}else if(a>o&&a>p){let l=2*Math.sqrt(1+a-o-p);this._w=(d-c)/l,this._x=.25*l,this._y=(n+r)/l,this._z=(s+h)/l}else if(o>p){let l=2*Math.sqrt(1+o-a-p);this._w=(s-h)/l,this._x=(n+r)/l,this._y=.25*l,this._z=(c+d)/l}else{let l=2*Math.sqrt(1+p-a-o);this._w=(r-n)/l,this._x=(s+h)/l,this._y=(c+d)/l,this._z=.25*l}return this._onChangeCallback(),this}setFromUnitVectors(e,t){let a=e.dot(t)+1;return a<1e-8?(a=0,Math.abs(e.x)>Math.abs(e.z)?(this._x=-e.y,this._y=e.x,this._z=0,this._w=a):(this._x=0,this._y=-e.z,this._z=e.y,this._w=a)):(this._x=e.y*t.z-e.z*t.y,this._y=e.z*t.x-e.x*t.z,this._z=e.x*t.y-e.y*t.x,this._w=a),this.normalize()}angleTo(e){return 2*Math.acos(Math.abs(Qe(this.dot(e),-1,1)))}rotateTowards(e,t){let a=this.angleTo(e);if(a===0)return this;let n=Math.min(1,t/a);return this.slerp(e,n),this}identity(){return this.set(0,0,0,1)}invert(){return this.conjugate()}conjugate(){return this._x*=-1,this._y*=-1,this._z*=-1,this._onChangeCallback(),this}dot(e){return this._x*e._x+this._y*e._y+this._z*e._z+this._w*e._w}lengthSq(){return this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w}length(){return Math.sqrt(this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w)}normalize(){let e=this.length();return e===0?(this._x=0,this._y=0,this._z=0,this._w=1):(e=1/e,this._x=this._x*e,this._y=this._y*e,this._z=this._z*e,this._w=this._w*e),this._onChangeCallback(),this}multiply(e){return this.multiplyQuaternions(this,e)}premultiply(e){return this.multiplyQuaternions(e,this)}multiplyQuaternions(e,t){let a=e._x,n=e._y,s=e._z,r=e._w,o=t._x,c=t._y,h=t._z,d=t._w;return this._x=a*d+r*o+n*h-s*c,this._y=n*d+r*c+s*o-a*h,this._z=s*d+r*h+a*c-n*o,this._w=r*d-a*o-n*c-s*h,this._onChangeCallback(),this}slerp(e,t){let a=e._x,n=e._y,s=e._z,r=e._w,o=this.dot(e);o<0&&(a=-a,n=-n,s=-s,r=-r,o=-o);let c=1-t;if(o<.9995){let h=Math.acos(o),d=Math.sin(h);c=Math.sin(c*h)/d,t=Math.sin(t*h)/d,this._x=this._x*c+a*t,this._y=this._y*c+n*t,this._z=this._z*c+s*t,this._w=this._w*c+r*t,this._onChangeCallback()}else this._x=this._x*c+a*t,this._y=this._y*c+n*t,this._z=this._z*c+s*t,this._w=this._w*c+r*t,this.normalize();return this}slerpQuaternions(e,t,a){return this.copy(e).slerp(t,a)}random(){let e=2*Math.PI*Math.random(),t=2*Math.PI*Math.random(),a=Math.random(),n=Math.sqrt(1-a),s=Math.sqrt(a);return this.set(n*Math.sin(e),n*Math.cos(e),s*Math.sin(t),s*Math.cos(t))}equals(e){return e._x===this._x&&e._y===this._y&&e._z===this._z&&e._w===this._w}fromArray(e,t=0){return this._x=e[t],this._y=e[t+1],this._z=e[t+2],this._w=e[t+3],this._onChangeCallback(),this}toArray(e=[],t=0){return e[t]=this._x,e[t+1]=this._y,e[t+2]=this._z,e[t+3]=this._w,e}fromBufferAttribute(e,t){return this._x=e.getX(t),this._y=e.getY(t),this._z=e.getZ(t),this._w=e.getW(t),this._onChangeCallback(),this}toJSON(){return this.toArray()}_onChange(e){return this._onChangeCallback=e,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._w}},z=class{static{this.prototype.isVector3=!0}constructor(e=0,t=0,a=0){this.x=e,this.y=t,this.z=a}set(e,t,a){return a===void 0&&(a=this.z),this.x=e,this.y=t,this.z=a,this}setScalar(e){return this.x=e,this.y=e,this.z=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setZ(e){return this.z=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;case 2:this.z=t;break;default:throw new Error("THREE.Vector3: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;case 2:return this.z;default:throw new Error("THREE.Vector3: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y,this.z)}copy(e){return this.x=e.x,this.y=e.y,this.z=e.z,this}add(e){return this.x+=e.x,this.y+=e.y,this.z+=e.z,this}addScalar(e){return this.x+=e,this.y+=e,this.z+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this.z=e.z+t.z,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this.z+=e.z*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this.z-=e.z,this}subScalar(e){return this.x-=e,this.y-=e,this.z-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this.z=e.z-t.z,this}multiply(e){return this.x*=e.x,this.y*=e.y,this.z*=e.z,this}multiplyScalar(e){return this.x*=e,this.y*=e,this.z*=e,this}multiplyVectors(e,t){return this.x=e.x*t.x,this.y=e.y*t.y,this.z=e.z*t.z,this}applyEuler(e){return this.applyQuaternion(ol.setFromEuler(e))}applyAxisAngle(e,t){return this.applyQuaternion(ol.setFromAxisAngle(e,t))}applyMatrix3(e){let t=this.x,a=this.y,n=this.z,s=e.elements;return this.x=s[0]*t+s[3]*a+s[6]*n,this.y=s[1]*t+s[4]*a+s[7]*n,this.z=s[2]*t+s[5]*a+s[8]*n,this}applyNormalMatrix(e){return this.applyMatrix3(e).normalize()}applyMatrix4(e){let t=this.x,a=this.y,n=this.z,s=e.elements,r=1/(s[3]*t+s[7]*a+s[11]*n+s[15]);return this.x=(s[0]*t+s[4]*a+s[8]*n+s[12])*r,this.y=(s[1]*t+s[5]*a+s[9]*n+s[13])*r,this.z=(s[2]*t+s[6]*a+s[10]*n+s[14])*r,this}applyQuaternion(e){let t=this.x,a=this.y,n=this.z,s=e.x,r=e.y,o=e.z,c=e.w,h=2*(r*n-o*a),d=2*(o*t-s*n),p=2*(s*a-r*t);return this.x=t+c*h+r*p-o*d,this.y=a+c*d+o*h-s*p,this.z=n+c*p+s*d-r*h,this}project(e){return this.applyMatrix4(e.matrixWorldInverse).applyMatrix4(e.projectionMatrix)}unproject(e){return this.applyMatrix4(e.projectionMatrixInverse).applyMatrix4(e.matrixWorld)}transformDirection(e){let t=this.x,a=this.y,n=this.z,s=e.elements;return this.x=s[0]*t+s[4]*a+s[8]*n,this.y=s[1]*t+s[5]*a+s[9]*n,this.z=s[2]*t+s[6]*a+s[10]*n,this.normalize()}divide(e){return this.x/=e.x,this.y/=e.y,this.z/=e.z,this}divideScalar(e){return this.multiplyScalar(1/e)}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this.z=Math.min(this.z,e.z),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this.z=Math.max(this.z,e.z),this}clamp(e,t){return this.x=Qe(this.x,e.x,t.x),this.y=Qe(this.y,e.y,t.y),this.z=Qe(this.z,e.z,t.z),this}clampScalar(e,t){return this.x=Qe(this.x,e,t),this.y=Qe(this.y,e,t),this.z=Qe(this.z,e,t),this}clampLength(e,t){let a=this.length();return this.divideScalar(a||1).multiplyScalar(Qe(a,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this}dot(e){return this.x*e.x+this.y*e.y+this.z*e.z}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)}normalize(){return this.divideScalar(this.length()||1)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this.z+=(e.z-this.z)*t,this}lerpVectors(e,t,a){return this.x=e.x+(t.x-e.x)*a,this.y=e.y+(t.y-e.y)*a,this.z=e.z+(t.z-e.z)*a,this}cross(e){return this.crossVectors(this,e)}crossVectors(e,t){let a=e.x,n=e.y,s=e.z,r=t.x,o=t.y,c=t.z;return this.x=n*c-s*o,this.y=s*r-a*c,this.z=a*o-n*r,this}projectOnVector(e){let t=e.lengthSq();if(t===0)return this.set(0,0,0);let a=e.dot(this)/t;return this.copy(e).multiplyScalar(a)}projectOnPlane(e){return yc.copy(this).projectOnVector(e),this.sub(yc)}reflect(e){return this.sub(yc.copy(e).multiplyScalar(2*this.dot(e)))}angleTo(e){let t=Math.sqrt(this.lengthSq()*e.lengthSq());if(t===0)return Math.PI/2;let a=this.dot(e)/t;return Math.acos(Qe(a,-1,1))}distanceTo(e){return Math.sqrt(this.distanceToSquared(e))}distanceToSquared(e){let t=this.x-e.x,a=this.y-e.y,n=this.z-e.z;return t*t+a*a+n*n}manhattanDistanceTo(e){return Math.abs(this.x-e.x)+Math.abs(this.y-e.y)+Math.abs(this.z-e.z)}setFromSpherical(e){return this.setFromSphericalCoords(e.radius,e.phi,e.theta)}setFromSphericalCoords(e,t,a){let n=Math.sin(t)*e;return this.x=n*Math.sin(a),this.y=Math.cos(t)*e,this.z=n*Math.cos(a),this}setFromCylindrical(e){return this.setFromCylindricalCoords(e.radius,e.theta,e.y)}setFromCylindricalCoords(e,t,a){return this.x=e*Math.sin(t),this.y=a,this.z=e*Math.cos(t),this}setFromMatrixPosition(e){let t=e.elements;return this.x=t[12],this.y=t[13],this.z=t[14],this}setFromMatrixScale(e){let t=this.setFromMatrixColumn(e,0).length(),a=this.setFromMatrixColumn(e,1).length(),n=this.setFromMatrixColumn(e,2).length();return this.x=t,this.y=a,this.z=n,this}setFromMatrixColumn(e,t){return this.fromArray(e.elements,t*4)}setFromMatrix3Column(e,t){return this.fromArray(e.elements,t*3)}setFromEuler(e){return this.x=e._x,this.y=e._y,this.z=e._z,this}setFromColor(e){return this.x=e.r,this.y=e.g,this.z=e.b,this}equals(e){return e.x===this.x&&e.y===this.y&&e.z===this.z}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this.z=e[t+2],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e[t+2]=this.z,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this.z=e.getZ(t),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this}randomDirection(){let e=Math.random()*Math.PI*2,t=Math.random()*2-1,a=Math.sqrt(1-t*t);return this.x=a*Math.cos(e),this.y=t,this.z=a*Math.sin(e),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z}},yc=new z,ol=new zt,We=class{static{this.prototype.isMatrix3=!0}constructor(e,t,a,n,s,r,o,c,h){this.elements=[1,0,0,0,1,0,0,0,1],e!==void 0&&this.set(e,t,a,n,s,r,o,c,h)}set(e,t,a,n,s,r,o,c,h){let d=this.elements;return d[0]=e,d[1]=n,d[2]=o,d[3]=t,d[4]=s,d[5]=c,d[6]=a,d[7]=r,d[8]=h,this}identity(){return this.set(1,0,0,0,1,0,0,0,1),this}copy(e){let t=this.elements,a=e.elements;return t[0]=a[0],t[1]=a[1],t[2]=a[2],t[3]=a[3],t[4]=a[4],t[5]=a[5],t[6]=a[6],t[7]=a[7],t[8]=a[8],this}extractBasis(e,t,a){return e.setFromMatrix3Column(this,0),t.setFromMatrix3Column(this,1),a.setFromMatrix3Column(this,2),this}setFromMatrix4(e){let t=e.elements;return this.set(t[0],t[4],t[8],t[1],t[5],t[9],t[2],t[6],t[10]),this}multiply(e){return this.multiplyMatrices(this,e)}premultiply(e){return this.multiplyMatrices(e,this)}multiplyMatrices(e,t){let a=e.elements,n=t.elements,s=this.elements,r=a[0],o=a[3],c=a[6],h=a[1],d=a[4],p=a[7],u=a[2],l=a[5],b=a[8],g=n[0],f=n[3],m=n[6],M=n[1],w=n[4],x=n[7],y=n[2],_=n[5],v=n[8];return s[0]=r*g+o*M+c*y,s[3]=r*f+o*w+c*_,s[6]=r*m+o*x+c*v,s[1]=h*g+d*M+p*y,s[4]=h*f+d*w+p*_,s[7]=h*m+d*x+p*v,s[2]=u*g+l*M+b*y,s[5]=u*f+l*w+b*_,s[8]=u*m+l*x+b*v,this}multiplyScalar(e){let t=this.elements;return t[0]*=e,t[3]*=e,t[6]*=e,t[1]*=e,t[4]*=e,t[7]*=e,t[2]*=e,t[5]*=e,t[8]*=e,this}determinant(){let e=this.elements,t=e[0],a=e[1],n=e[2],s=e[3],r=e[4],o=e[5],c=e[6],h=e[7],d=e[8];return t*r*d-t*o*h-a*s*d+a*o*c+n*s*h-n*r*c}invert(){let e=this.elements,t=e[0],a=e[1],n=e[2],s=e[3],r=e[4],o=e[5],c=e[6],h=e[7],d=e[8],p=d*r-o*h,u=o*c-d*s,l=h*s-r*c,b=t*p+a*u+n*l;if(b===0)return this.set(0,0,0,0,0,0,0,0,0);let g=1/b;return e[0]=p*g,e[1]=(n*h-d*a)*g,e[2]=(o*a-n*r)*g,e[3]=u*g,e[4]=(d*t-n*c)*g,e[5]=(n*s-o*t)*g,e[6]=l*g,e[7]=(a*c-h*t)*g,e[8]=(r*t-a*s)*g,this}transpose(){let e,t=this.elements;return e=t[1],t[1]=t[3],t[3]=e,e=t[2],t[2]=t[6],t[6]=e,e=t[5],t[5]=t[7],t[7]=e,this}getNormalMatrix(e){return this.setFromMatrix4(e).invert().transpose()}transposeIntoArray(e){let t=this.elements;return e[0]=t[0],e[1]=t[3],e[2]=t[6],e[3]=t[1],e[4]=t[4],e[5]=t[7],e[6]=t[2],e[7]=t[5],e[8]=t[8],this}setUvTransform(e,t,a,n,s,r,o){let c=Math.cos(s),h=Math.sin(s);return this.set(a*c,a*h,-a*(c*r+h*o)+r+e,-n*h,n*c,-n*(-h*r+c*o)+o+t,0,0,1),this}scale(e,t){return ma("Matrix3: .scale() is deprecated. Use .makeScale() instead."),this.premultiply(Mc.makeScale(e,t)),this}rotate(e){return ma("Matrix3: .rotate() is deprecated. Use .makeRotation() instead."),this.premultiply(Mc.makeRotation(-e)),this}translate(e,t){return ma("Matrix3: .translate() is deprecated. Use .makeTranslation() instead."),this.premultiply(Mc.makeTranslation(e,t)),this}makeTranslation(e,t){return e.isVector2?this.set(1,0,e.x,0,1,e.y,0,0,1):this.set(1,0,e,0,1,t,0,0,1),this}makeRotation(e){let t=Math.cos(e),a=Math.sin(e);return this.set(t,-a,0,a,t,0,0,0,1),this}makeScale(e,t){return this.set(e,0,0,0,t,0,0,0,1),this}equals(e){let t=this.elements,a=e.elements;for(let n=0;n<9;n++)if(t[n]!==a[n])return!1;return!0}fromArray(e,t=0){for(let a=0;a<9;a++)this.elements[a]=e[a+t];return this}toArray(e=[],t=0){let a=this.elements;return e[t]=a[0],e[t+1]=a[1],e[t+2]=a[2],e[t+3]=a[3],e[t+4]=a[4],e[t+5]=a[5],e[t+6]=a[6],e[t+7]=a[7],e[t+8]=a[8],e}clone(){return new this.constructor().fromArray(this.elements)}},Mc=new We,cl=new We().set(.4123908,.3575843,.1804808,.212639,.7151687,.0721923,.0193308,.1191948,.9505322),hl=new We().set(3.2409699,-1.5373832,-.4986108,-.9692436,1.8759675,.0415551,.0556301,-.203977,1.0569715);function Df(){let i={enabled:!0,workingColorSpace:Ln,spaces:{},convert:function(n,s,r){return this.enabled===!1||s===r||!s||!r||(this.spaces[s].transfer===ut&&(n.r=Qa(n.r),n.g=Qa(n.g),n.b=Qa(n.b)),this.spaces[s].primaries!==this.spaces[r].primaries&&(n.applyMatrix3(this.spaces[s].toXYZ),n.applyMatrix3(this.spaces[r].fromXYZ)),this.spaces[r].transfer===ut&&(n.r=li(n.r),n.g=li(n.g),n.b=li(n.b))),n},workingToColorSpace:function(n,s){return this.convert(n,this.workingColorSpace,s)},colorSpaceToWorking:function(n,s){return this.convert(n,s,this.workingColorSpace)},getPrimaries:function(n){return this.spaces[n].primaries},getTransfer:function(n){return n===fa?Xi:this.spaces[n].transfer},getToneMappingMode:function(n){return this.spaces[n].outputColorSpaceConfig.toneMappingMode||"standard"},getLuminanceCoefficients:function(n,s=this.workingColorSpace){return n.fromArray(this.spaces[s].luminanceCoefficients)},define:function(n){Object.assign(this.spaces,n)},_getMatrix:function(n,s,r){return n.copy(this.spaces[r].fromXYZ).multiply(this.spaces[s].toXYZ)},_getDrawingBufferColorSpace:function(n){return this.spaces[n].outputColorSpaceConfig.drawingBufferColorSpace},_getUnpackColorSpace:function(n=this.workingColorSpace){return this.spaces[n].workingColorSpaceConfig.unpackColorSpace}},e=[.64,.33,.3,.6,.15,.06],t=[.2126,.7152,.0722],a=[.3127,.329];return i.define({[Ln]:{primaries:e,whitePoint:a,transfer:Xi,toXYZ:cl,fromXYZ:hl,luminanceCoefficients:t,workingColorSpaceConfig:{unpackColorSpace:Ht},outputColorSpaceConfig:{drawingBufferColorSpace:Ht}},[Ht]:{primaries:e,whitePoint:a,transfer:ut,toXYZ:cl,fromXYZ:hl,luminanceCoefficients:t,outputColorSpaceConfig:{drawingBufferColorSpace:Ht}}}),i}var st=Df();function Qa(i){return i<.04045?i*.0773993808:Math.pow(i*.9478672986+.0521327014,2.4)}function li(i){return i<.0031308?i*12.92:1.055*Math.pow(i,.41666)-.055}var Yn,Ar=class{static getDataURL(e,t="image/png"){if(/^data:/i.test(e.src)||typeof HTMLCanvasElement>"u")return e.src;let a;if(e instanceof HTMLCanvasElement)a=e;else{Yn===void 0&&(Yn=Ji("canvas")),Yn.width=e.width,Yn.height=e.height;let n=Yn.getContext("2d");e instanceof ImageData?n.putImageData(e,0,0):n.drawImage(e,0,0,e.width,e.height),a=Yn}return a.toDataURL(t)}static sRGBToLinear(e){if(typeof HTMLImageElement<"u"&&e instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&e instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&e instanceof ImageBitmap){let t=Ji("canvas");t.width=e.width,t.height=e.height;let a=t.getContext("2d");a.drawImage(e,0,0,e.width,e.height);let n=a.getImageData(0,0,e.width,e.height),s=n.data;for(let r=0;r<s.length;r++)s[r]=Qa(s[r]/255)*255;return a.putImageData(n,0,0),t}else if(e.data){let t=e.data.slice(0);for(let a=0;a<t.length;a++)t instanceof Uint8Array||t instanceof Uint8ClampedArray?t[a]=Math.floor(Qa(t[a]/255)*255):t[a]=Qa(t[a]);return{data:t,width:e.width,height:e.height}}else return je("ImageUtils.sRGBToLinear(): Unsupported image type. No color space conversion applied."),e}},Lf=0,mi=class{constructor(e=null){this.isTextureSource=!0,Object.defineProperty(this,"id",{value:Lf++}),this.uuid=Ii(),this.data=e,this.dataReady=!0,this.version=0}getSize(e){let t=this.data;return typeof HTMLVideoElement<"u"&&t instanceof HTMLVideoElement?e.set(t.videoWidth,t.videoHeight,0):typeof VideoFrame<"u"&&t instanceof VideoFrame?e.set(t.displayWidth,t.displayHeight,0):t!==null?e.set(t.width||0,t.height||0,t.depth||0):e.set(0,0,0),e}set needsUpdate(e){e===!0&&this.version++}toJSON(e){let t=e===void 0||typeof e=="string";if(!t&&e.images[this.uuid]!==void 0)return e.images[this.uuid];let a={uuid:this.uuid,url:""},n=this.data;if(n!==null){let s;if(Array.isArray(n)){s=[];for(let r=0,o=n.length;r<o;r++)n[r].isDataTexture?s.push(_c(n[r].image)):s.push(_c(n[r]))}else s=_c(n);a.url=s}return t||(e.images[this.uuid]=a),a}};function _c(i){return typeof HTMLImageElement<"u"&&i instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&i instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&i instanceof ImageBitmap?Ar.getDataURL(i):i.data?{data:Array.from(i.data),width:i.width,height:i.height,type:i.data.constructor.name}:(je("Texture: Unable to serialize Texture."),{})}var Uf=0,wc=new z,Vt=class i extends Ua{constructor(e=i.DEFAULT_IMAGE,t=i.DEFAULT_MAPPING,a=Da,n=Da,s=_t,r=ka,o=da,c=ta,h=i.DEFAULT_ANISOTROPY,d=fa){super(),this.isTexture=!0,Object.defineProperty(this,"id",{value:Uf++}),this.uuid=Ii(),this.name="",this.source=new mi(e),this.mipmaps=[],this.mapping=t,this.channel=0,this.wrapS=a,this.wrapT=n,this.magFilter=s,this.minFilter=r,this.anisotropy=h,this.format=o,this.internalFormat=null,this.type=c,this.offset=new oe(0,0),this.repeat=new oe(1,1),this.center=new oe(0,0),this.rotation=0,this.matrixAutoUpdate=!0,this.matrix=new We,this.generateMipmaps=!0,this.mipmapsAutoUpdate=!0,this.premultiplyAlpha=!1,this.flipY=!0,this.unpackAlignment=4,this.colorSpace=d,this.userData={},this.updateRanges=[],this.version=0,this.onUpdate=null,this.renderTarget=null,this.isRenderTargetTexture=!1,this.isArrayTexture=!!(e&&e.depth&&e.depth>1),this.pmremVersion=0,this.isPMREMTexture=!1,this.normalized=!1}get width(){return this.source.getSize(wc).x}get height(){return this.source.getSize(wc).y}get depth(){return this.source.getSize(wc).z}get image(){return this.source.data}set image(e){this.source.data=e}updateMatrix(){this.matrix.setUvTransform(this.offset.x,this.offset.y,this.repeat.x,this.repeat.y,this.rotation,this.center.x,this.center.y)}addUpdateRange(e,t){this.updateRanges.push({start:e,count:t})}clearUpdateRanges(){this.updateRanges.length=0}clone(){return new this.constructor().copy(this)}copy(e){return this.name=e.name,this.source=e.source,this.mipmaps=e.mipmaps.slice(0),this.mapping=e.mapping,this.channel=e.channel,this.wrapS=e.wrapS,this.wrapT=e.wrapT,this.magFilter=e.magFilter,this.minFilter=e.minFilter,this.anisotropy=e.anisotropy,this.format=e.format,this.internalFormat=e.internalFormat,this.type=e.type,this.normalized=e.normalized,this.offset.copy(e.offset),this.repeat.copy(e.repeat),this.center.copy(e.center),this.rotation=e.rotation,this.matrixAutoUpdate=e.matrixAutoUpdate,this.matrix.copy(e.matrix),this.generateMipmaps=e.generateMipmaps,this.mipmapsAutoUpdate=e.mipmapsAutoUpdate,this.premultiplyAlpha=e.premultiplyAlpha,this.flipY=e.flipY,this.unpackAlignment=e.unpackAlignment,this.colorSpace=e.colorSpace,this.renderTarget=e.renderTarget,this.isRenderTargetTexture=e.isRenderTargetTexture,this.isPMREMTexture=e.isPMREMTexture,this.isArrayTexture=e.isArrayTexture,this.userData=JSON.parse(JSON.stringify(e.userData)),this.needsUpdate=!0,this}setValues(e){for(let t in e){let a=e[t];if(a===void 0){je(`Texture.setValues(): parameter '${t}' has value of undefined.`);continue}let n=this[t];if(n===void 0){je(`Texture.setValues(): property '${t}' does not exist.`);continue}n&&a&&n.isVector2&&a.isVector2||n&&a&&n.isVector3&&a.isVector3||n&&a&&n.isMatrix3&&a.isMatrix3?n.copy(a):this[t]=a}}toJSON(e){let t=e===void 0||typeof e=="string";if(!t&&e.textures[this.uuid]!==void 0)return e.textures[this.uuid];let a={metadata:{version:4.7,type:"Texture",generator:"Texture.toJSON"},uuid:this.uuid,name:this.name,image:this.source.toJSON(e).uuid,mapping:this.mapping,channel:this.channel,repeat:[this.repeat.x,this.repeat.y],offset:[this.offset.x,this.offset.y],center:[this.center.x,this.center.y],rotation:this.rotation,wrap:[this.wrapS,this.wrapT],format:this.format,internalFormat:this.internalFormat,type:this.type,normalized:this.normalized,colorSpace:this.colorSpace,minFilter:this.minFilter,magFilter:this.magFilter,anisotropy:this.anisotropy,flipY:this.flipY,generateMipmaps:this.generateMipmaps,mipmapsAutoUpdate:this.mipmapsAutoUpdate,premultiplyAlpha:this.premultiplyAlpha,unpackAlignment:this.unpackAlignment};return Object.keys(this.userData).length>0&&(a.userData=this.userData),t||(e.textures[this.uuid]=a),a}dispose(){this.dispatchEvent({type:"dispose"})}transformUv(e){if(this.mapping!==ph)return e;if(e.applyMatrix3(this.matrix),e.x<0||e.x>1)switch(this.wrapS){case fi:e.x=e.x-Math.floor(e.x);break;case Da:e.x=e.x<0?0:1;break;case ui:Math.abs(Math.floor(e.x)%2)===1?e.x=Math.ceil(e.x)-e.x:e.x=e.x-Math.floor(e.x);break}if(e.y<0||e.y>1)switch(this.wrapT){case fi:e.y=e.y-Math.floor(e.y);break;case Da:e.y=e.y<0?0:1;break;case ui:Math.abs(Math.floor(e.y)%2)===1?e.y=Math.ceil(e.y)-e.y:e.y=e.y-Math.floor(e.y);break}return this.flipY&&(e.y=1-e.y),e}set needsUpdate(e){e===!0&&(this.version++,this.source.needsUpdate=!0)}set needsPMREMUpdate(e){e===!0&&this.pmremVersion++}};Vt.DEFAULT_IMAGE=null;Vt.DEFAULT_MAPPING=ph;Vt.DEFAULT_ANISOTROPY=1;var rt=class{static{this.prototype.isVector4=!0}constructor(e=0,t=0,a=0,n=1){this.x=e,this.y=t,this.z=a,this.w=n}get width(){return this.z}set width(e){this.z=e}get height(){return this.w}set height(e){this.w=e}set(e,t,a,n){return this.x=e,this.y=t,this.z=a,this.w=n,this}setScalar(e){return this.x=e,this.y=e,this.z=e,this.w=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setZ(e){return this.z=e,this}setW(e){return this.w=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;case 2:this.z=t;break;case 3:this.w=t;break;default:throw new Error("THREE.Vector4: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;case 2:return this.z;case 3:return this.w;default:throw new Error("THREE.Vector4: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y,this.z,this.w)}copy(e){return this.x=e.x,this.y=e.y,this.z=e.z,this.w=e.w!==void 0?e.w:1,this}add(e){return this.x+=e.x,this.y+=e.y,this.z+=e.z,this.w+=e.w,this}addScalar(e){return this.x+=e,this.y+=e,this.z+=e,this.w+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this.z=e.z+t.z,this.w=e.w+t.w,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this.z+=e.z*t,this.w+=e.w*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this.z-=e.z,this.w-=e.w,this}subScalar(e){return this.x-=e,this.y-=e,this.z-=e,this.w-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this.z=e.z-t.z,this.w=e.w-t.w,this}multiply(e){return this.x*=e.x,this.y*=e.y,this.z*=e.z,this.w*=e.w,this}multiplyScalar(e){return this.x*=e,this.y*=e,this.z*=e,this.w*=e,this}applyMatrix4(e){let t=this.x,a=this.y,n=this.z,s=this.w,r=e.elements;return this.x=r[0]*t+r[4]*a+r[8]*n+r[12]*s,this.y=r[1]*t+r[5]*a+r[9]*n+r[13]*s,this.z=r[2]*t+r[6]*a+r[10]*n+r[14]*s,this.w=r[3]*t+r[7]*a+r[11]*n+r[15]*s,this}divide(e){return this.x/=e.x,this.y/=e.y,this.z/=e.z,this.w/=e.w,this}divideScalar(e){return this.multiplyScalar(1/e)}setAxisAngleFromQuaternion(e){let t=Qe(e.w,-1,1);this.w=2*Math.acos(t);let a=Math.sqrt(1-t*t);return a<1e-4?(this.x=1,this.y=0,this.z=0):(this.x=e.x/a,this.y=e.y/a,this.z=e.z/a),this}setAxisAngleFromRotationMatrix(e){let t,a,n,s,c=e.elements,h=c[0],d=c[4],p=c[8],u=c[1],l=c[5],b=c[9],g=c[2],f=c[6],m=c[10];if(Math.abs(d-u)<.01&&Math.abs(p-g)<.01&&Math.abs(b-f)<.01){if(Math.abs(d+u)<.1&&Math.abs(p+g)<.1&&Math.abs(b+f)<.1&&Math.abs(h+l+m-3)<.1)return this.set(1,0,0,0),this;t=Math.PI;let w=(h+1)/2,x=(l+1)/2,y=(m+1)/2,_=(d+u)/4,v=(p+g)/4,S=(b+f)/4;return w>x&&w>y?w<.01?(a=0,n=.707106781,s=.707106781):(a=Math.sqrt(w),n=_/a,s=v/a):x>y?x<.01?(a=.707106781,n=0,s=.707106781):(n=Math.sqrt(x),a=_/n,s=S/n):y<.01?(a=.707106781,n=.707106781,s=0):(s=Math.sqrt(y),a=v/s,n=S/s),this.set(a,n,s,t),this}let M=Math.sqrt((f-b)*(f-b)+(p-g)*(p-g)+(u-d)*(u-d));return Math.abs(M)<.001&&(M=1),this.x=(f-b)/M,this.y=(p-g)/M,this.z=(u-d)/M,this.w=Math.acos((h+l+m-1)/2),this}setFromMatrixPosition(e){let t=e.elements;return this.x=t[12],this.y=t[13],this.z=t[14],this.w=t[15],this}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this.z=Math.min(this.z,e.z),this.w=Math.min(this.w,e.w),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this.z=Math.max(this.z,e.z),this.w=Math.max(this.w,e.w),this}clamp(e,t){return this.x=Qe(this.x,e.x,t.x),this.y=Qe(this.y,e.y,t.y),this.z=Qe(this.z,e.z,t.z),this.w=Qe(this.w,e.w,t.w),this}clampScalar(e,t){return this.x=Qe(this.x,e,t),this.y=Qe(this.y,e,t),this.z=Qe(this.z,e,t),this.w=Qe(this.w,e,t),this}clampLength(e,t){let a=this.length();return this.divideScalar(a||1).multiplyScalar(Qe(a,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this.w=Math.floor(this.w),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this.w=Math.ceil(this.w),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this.w=Math.round(this.w),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this.w=Math.trunc(this.w),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this.w=-this.w,this}dot(e){return this.x*e.x+this.y*e.y+this.z*e.z+this.w*e.w}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)+Math.abs(this.w)}normalize(){return this.divideScalar(this.length()||1)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this.z+=(e.z-this.z)*t,this.w+=(e.w-this.w)*t,this}lerpVectors(e,t,a){return this.x=e.x+(t.x-e.x)*a,this.y=e.y+(t.y-e.y)*a,this.z=e.z+(t.z-e.z)*a,this.w=e.w+(t.w-e.w)*a,this}equals(e){return e.x===this.x&&e.y===this.y&&e.z===this.z&&e.w===this.w}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this.z=e[t+2],this.w=e[t+3],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e[t+2]=this.z,e[t+3]=this.w,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this.z=e.getZ(t),this.w=e.getW(t),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this.w=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z,yield this.w}},Er=class extends Ua{constructor(e=1,t=1,a={}){super(),a=Object.assign({generateMipmaps:!1,internalFormat:null,minFilter:_t,depthBuffer:!0,stencilBuffer:!1,resolveColorBuffer:!0,resolveDepthBuffer:!0,resolveStencilBuffer:!0,storeMultisampledColorBuffer:!0,storeMultisampledDepthBuffer:!0,storeMultisampledStencilBuffer:!0,depthTexture:null,samples:0,count:1,depth:1,multiview:!1,useArrayDepthTexture:!1},a),this.isRenderTarget=!0,this.width=e,this.height=t,this.depth=a.depth,this.scissor=new rt(0,0,e,t),this.scissorTest=!1,this.viewport=new rt(0,0,e,t),this.textures=[];let n=a.count;for(let s=0;s<n;s++)this.textures[s]=new Vt({width:e,height:t,depth:a.depth}),this.textures[s].isRenderTargetTexture=!0,this.textures[s].renderTarget=this;this._setTextureOptions(a),this.depthBuffer=a.depthBuffer,this.stencilBuffer=a.stencilBuffer,this.resolveColorBuffer=a.resolveColorBuffer,this.resolveDepthBuffer=a.resolveDepthBuffer,this.resolveStencilBuffer=a.resolveStencilBuffer,this.storeMultisampledColorBuffer=a.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=a.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=a.storeMultisampledStencilBuffer,this._depthTexture=null,this.depthTexture=a.depthTexture,this.samples=a.samples,this.multiview=a.multiview,this.useArrayDepthTexture=a.useArrayDepthTexture}_setTextureOptions(e={}){let t={minFilter:_t,generateMipmaps:!1,flipY:!1,internalFormat:null};e.mapping!==void 0&&(t.mapping=e.mapping),e.wrapS!==void 0&&(t.wrapS=e.wrapS),e.wrapT!==void 0&&(t.wrapT=e.wrapT),e.wrapR!==void 0&&(t.wrapR=e.wrapR),e.magFilter!==void 0&&(t.magFilter=e.magFilter),e.minFilter!==void 0&&(t.minFilter=e.minFilter),e.format!==void 0&&(t.format=e.format),e.type!==void 0&&(t.type=e.type),e.anisotropy!==void 0&&(t.anisotropy=e.anisotropy),e.colorSpace!==void 0&&(t.colorSpace=e.colorSpace),e.flipY!==void 0&&(t.flipY=e.flipY),e.generateMipmaps!==void 0&&(t.generateMipmaps=e.generateMipmaps),e.mipmapsAutoUpdate!==void 0&&(t.mipmapsAutoUpdate=e.mipmapsAutoUpdate),e.internalFormat!==void 0&&(t.internalFormat=e.internalFormat);for(let a=0;a<this.textures.length;a++)this.textures[a].setValues(t)}get texture(){return this.textures[0]}set texture(e){this.textures[0]=e}set depthTexture(e){this._depthTexture!==null&&this._depthTexture.renderTarget===this&&(this._depthTexture.renderTarget=null),e!==null&&e.renderTarget===null&&(e.renderTarget=this),this._depthTexture=e}get depthTexture(){return this._depthTexture}setSize(e,t,a=1){if(this.width!==e||this.height!==t||this.depth!==a){this.width=e,this.height=t,this.depth=a;for(let s=0,r=this.textures.length;s<r;s++){let o=this.textures[s],c=o.images?o.images[0]:o.image;c.width=e,c.height=t,c.depth=a,o.isData3DTexture!==!0&&(o.isArrayTexture=c.depth>1)}let n=this._depthTexture;this.textures.length===0&&n!==null&&n.renderTarget===this&&(n.image.width=e,n.image.height=t,n.image.depth=a),this.dispose()}this.viewport.set(0,0,e,t),this.scissor.set(0,0,e,t)}clone(){return new this.constructor().copy(this)}copy(e){this.width=e.width,this.height=e.height,this.depth=e.depth,this.scissor.copy(e.scissor),this.scissorTest=e.scissorTest,this.viewport.copy(e.viewport),this.textures.length=0;for(let t=0,a=e.textures.length;t<a;t++){this.textures[t]=e.textures[t].clone(),this.textures[t].isRenderTargetTexture=!0,this.textures[t].renderTarget=this;let n=Object.assign({},e.textures[t].image);this.textures[t].source=new mi(n)}if(this.depthBuffer=e.depthBuffer,this.stencilBuffer=e.stencilBuffer,this.resolveColorBuffer=e.resolveColorBuffer,this.resolveDepthBuffer=e.resolveDepthBuffer,this.resolveStencilBuffer=e.resolveStencilBuffer,this.storeMultisampledColorBuffer=e.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=e.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=e.storeMultisampledStencilBuffer,e.depthTexture!==null)if(e.depthTexture.renderTarget===e){let t=e.depthTexture.clone();t.renderTarget=null,this.depthTexture=t}else this.depthTexture=e.depthTexture;else this.depthTexture=null;return this.samples=e.samples,this.multiview=e.multiview,this.useArrayDepthTexture=e.useArrayDepthTexture,this}dispose(){this.dispatchEvent({type:"dispose"})}},Bt=class extends Er{constructor(e=1,t=1,a={}){super(e,t,a),this.isWebGLRenderTarget=!0}},Ki=class extends Vt{constructor(e=null,t=1,a=1,n=1){super(null),this.isDataArrayTexture=!0,this.image={data:e,width:t,height:a,depth:n},this.magFilter=gt,this.minFilter=gt,this.wrapR=Da,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1,this.layerUpdates=new Set}copy(e){return super.copy(e),this.wrapR=e.wrapR,this}addLayerUpdate(e){this.layerUpdates.add(e)}clearLayerUpdates(){this.layerUpdates.clear()}};var Tr=class extends Vt{constructor(e=null,t=1,a=1,n=1){super(null),this.isData3DTexture=!0,this.image={data:e,width:t,height:a,depth:n},this.magFilter=gt,this.minFilter=gt,this.wrapR=Da,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}copy(e){return super.copy(e),this.wrapR=e.wrapR,this}};var dt=class i{static{this.prototype.isMatrix4=!0}constructor(e,t,a,n,s,r,o,c,h,d,p,u,l,b,g,f){this.elements=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],e!==void 0&&this.set(e,t,a,n,s,r,o,c,h,d,p,u,l,b,g,f)}set(e,t,a,n,s,r,o,c,h,d,p,u,l,b,g,f){let m=this.elements;return m[0]=e,m[4]=t,m[8]=a,m[12]=n,m[1]=s,m[5]=r,m[9]=o,m[13]=c,m[2]=h,m[6]=d,m[10]=p,m[14]=u,m[3]=l,m[7]=b,m[11]=g,m[15]=f,this}identity(){return this.set(1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1),this}clone(){return new i().fromArray(this.elements)}copy(e){let t=this.elements,a=e.elements;return t[0]=a[0],t[1]=a[1],t[2]=a[2],t[3]=a[3],t[4]=a[4],t[5]=a[5],t[6]=a[6],t[7]=a[7],t[8]=a[8],t[9]=a[9],t[10]=a[10],t[11]=a[11],t[12]=a[12],t[13]=a[13],t[14]=a[14],t[15]=a[15],this}copyPosition(e){let t=this.elements,a=e.elements;return t[12]=a[12],t[13]=a[13],t[14]=a[14],this}setFromMatrix3(e){let t=e.elements;return this.set(t[0],t[3],t[6],0,t[1],t[4],t[7],0,t[2],t[5],t[8],0,0,0,0,1),this}extractBasis(e,t,a){return this.determinantAffine()===0?(e.set(1,0,0),t.set(0,1,0),a.set(0,0,1),this):(e.setFromMatrixColumn(this,0),t.setFromMatrixColumn(this,1),a.setFromMatrixColumn(this,2),this)}makeBasis(e,t,a){return this.set(e.x,t.x,a.x,0,e.y,t.y,a.y,0,e.z,t.z,a.z,0,0,0,0,1),this}extractRotation(e){if(e.determinantAffine()===0)return this.identity();let t=this.elements,a=e.elements,n=1/Zn.setFromMatrixColumn(e,0).length(),s=1/Zn.setFromMatrixColumn(e,1).length(),r=1/Zn.setFromMatrixColumn(e,2).length();return t[0]=a[0]*n,t[1]=a[1]*n,t[2]=a[2]*n,t[3]=0,t[4]=a[4]*s,t[5]=a[5]*s,t[6]=a[6]*s,t[7]=0,t[8]=a[8]*r,t[9]=a[9]*r,t[10]=a[10]*r,t[11]=0,t[12]=0,t[13]=0,t[14]=0,t[15]=1,this}makeRotationFromEuler(e){let t=this.elements,a=e.x,n=e.y,s=e.z,r=Math.cos(a),o=Math.sin(a),c=Math.cos(n),h=Math.sin(n),d=Math.cos(s),p=Math.sin(s);if(e.order==="XYZ"){let u=r*d,l=r*p,b=o*d,g=o*p;t[0]=c*d,t[4]=-c*p,t[8]=h,t[1]=l+b*h,t[5]=u-g*h,t[9]=-o*c,t[2]=g-u*h,t[6]=b+l*h,t[10]=r*c}else if(e.order==="YXZ"){let u=c*d,l=c*p,b=h*d,g=h*p;t[0]=u+g*o,t[4]=b*o-l,t[8]=r*h,t[1]=r*p,t[5]=r*d,t[9]=-o,t[2]=l*o-b,t[6]=g+u*o,t[10]=r*c}else if(e.order==="ZXY"){let u=c*d,l=c*p,b=h*d,g=h*p;t[0]=u-g*o,t[4]=-r*p,t[8]=b+l*o,t[1]=l+b*o,t[5]=r*d,t[9]=g-u*o,t[2]=-r*h,t[6]=o,t[10]=r*c}else if(e.order==="ZYX"){let u=r*d,l=r*p,b=o*d,g=o*p;t[0]=c*d,t[4]=b*h-l,t[8]=u*h+g,t[1]=c*p,t[5]=g*h+u,t[9]=l*h-b,t[2]=-h,t[6]=o*c,t[10]=r*c}else if(e.order==="YZX"){let u=r*c,l=r*h,b=o*c,g=o*h;t[0]=c*d,t[4]=g-u*p,t[8]=b*p+l,t[1]=p,t[5]=r*d,t[9]=-o*d,t[2]=-h*d,t[6]=l*p+b,t[10]=u-g*p}else if(e.order==="XZY"){let u=r*c,l=r*h,b=o*c,g=o*h;t[0]=c*d,t[4]=-p,t[8]=h*d,t[1]=u*p+g,t[5]=r*d,t[9]=l*p-b,t[2]=b*p-l,t[6]=o*d,t[10]=g*p+u}return t[3]=0,t[7]=0,t[11]=0,t[12]=0,t[13]=0,t[14]=0,t[15]=1,this}makeRotationFromQuaternion(e){return this.compose(Of,e,zf)}lookAt(e,t,a){let n=this.elements;return na.subVectors(e,t),na.lengthSq()===0&&(na.z=1),na.normalize(),dn.crossVectors(a,na),dn.lengthSq()===0&&(Math.abs(a.z)===1?na.x+=1e-4:na.z+=1e-4,na.normalize(),dn.crossVectors(a,na)),dn.normalize(),Bs.crossVectors(na,dn),n[0]=dn.x,n[4]=Bs.x,n[8]=na.x,n[1]=dn.y,n[5]=Bs.y,n[9]=na.y,n[2]=dn.z,n[6]=Bs.z,n[10]=na.z,this}multiply(e){return this.multiplyMatrices(this,e)}premultiply(e){return this.multiplyMatrices(e,this)}multiplyMatrices(e,t){let a=e.elements,n=t.elements,s=this.elements,r=a[0],o=a[4],c=a[8],h=a[12],d=a[1],p=a[5],u=a[9],l=a[13],b=a[2],g=a[6],f=a[10],m=a[14],M=a[3],w=a[7],x=a[11],y=a[15],_=n[0],v=n[4],S=n[8],R=n[12],T=n[1],I=n[5],D=n[9],P=n[13],L=n[2],B=n[6],k=n[10],N=n[14],G=n[3],j=n[7],W=n[11],te=n[15];return s[0]=r*_+o*T+c*L+h*G,s[4]=r*v+o*I+c*B+h*j,s[8]=r*S+o*D+c*k+h*W,s[12]=r*R+o*P+c*N+h*te,s[1]=d*_+p*T+u*L+l*G,s[5]=d*v+p*I+u*B+l*j,s[9]=d*S+p*D+u*k+l*W,s[13]=d*R+p*P+u*N+l*te,s[2]=b*_+g*T+f*L+m*G,s[6]=b*v+g*I+f*B+m*j,s[10]=b*S+g*D+f*k+m*W,s[14]=b*R+g*P+f*N+m*te,s[3]=M*_+w*T+x*L+y*G,s[7]=M*v+w*I+x*B+y*j,s[11]=M*S+w*D+x*k+y*W,s[15]=M*R+w*P+x*N+y*te,this}multiplyScalar(e){let t=this.elements;return t[0]*=e,t[4]*=e,t[8]*=e,t[12]*=e,t[1]*=e,t[5]*=e,t[9]*=e,t[13]*=e,t[2]*=e,t[6]*=e,t[10]*=e,t[14]*=e,t[3]*=e,t[7]*=e,t[11]*=e,t[15]*=e,this}determinant(){let e=this.elements,t=e[0],a=e[4],n=e[8],s=e[12],r=e[1],o=e[5],c=e[9],h=e[13],d=e[2],p=e[6],u=e[10],l=e[14],b=e[3],g=e[7],f=e[11],m=e[15],M=c*l-h*u,w=o*l-h*p,x=o*u-c*p,y=r*l-h*d,_=r*u-c*d,v=r*p-o*d;return t*(g*M-f*w+m*x)-a*(b*M-f*y+m*_)+n*(b*w-g*y+m*v)-s*(b*x-g*_+f*v)}determinantAffine(){let e=this.elements,t=e[0],a=e[4],n=e[8],s=e[1],r=e[5],o=e[9],c=e[2],h=e[6],d=e[10];return t*(r*d-o*h)-a*(s*d-o*c)+n*(s*h-r*c)}transpose(){let e=this.elements,t;return t=e[1],e[1]=e[4],e[4]=t,t=e[2],e[2]=e[8],e[8]=t,t=e[6],e[6]=e[9],e[9]=t,t=e[3],e[3]=e[12],e[12]=t,t=e[7],e[7]=e[13],e[13]=t,t=e[11],e[11]=e[14],e[14]=t,this}setPosition(e,t,a){let n=this.elements;return e.isVector3?(n[12]=e.x,n[13]=e.y,n[14]=e.z):(n[12]=e,n[13]=t,n[14]=a),this}invert(){let e=this.elements,t=e[0],a=e[1],n=e[2],s=e[3],r=e[4],o=e[5],c=e[6],h=e[7],d=e[8],p=e[9],u=e[10],l=e[11],b=e[12],g=e[13],f=e[14],m=e[15],M=t*o-a*r,w=t*c-n*r,x=t*h-s*r,y=a*c-n*o,_=a*h-s*o,v=n*h-s*c,S=d*g-p*b,R=d*f-u*b,T=d*m-l*b,I=p*f-u*g,D=p*m-l*g,P=u*m-l*f,L=M*P-w*D+x*I+y*T-_*R+v*S;if(L===0)return this.set(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0);let B=1/L;return e[0]=(o*P-c*D+h*I)*B,e[1]=(n*D-a*P-s*I)*B,e[2]=(g*v-f*_+m*y)*B,e[3]=(u*_-p*v-l*y)*B,e[4]=(c*T-r*P-h*R)*B,e[5]=(t*P-n*T+s*R)*B,e[6]=(f*x-b*v-m*w)*B,e[7]=(d*v-u*x+l*w)*B,e[8]=(r*D-o*T+h*S)*B,e[9]=(a*T-t*D-s*S)*B,e[10]=(b*_-g*x+m*M)*B,e[11]=(p*x-d*_-l*M)*B,e[12]=(o*R-r*I-c*S)*B,e[13]=(t*I-a*R+n*S)*B,e[14]=(g*w-b*y-f*M)*B,e[15]=(d*y-p*w+u*M)*B,this}scale(e){let t=this.elements,a=e.x,n=e.y,s=e.z;return t[0]*=a,t[4]*=n,t[8]*=s,t[1]*=a,t[5]*=n,t[9]*=s,t[2]*=a,t[6]*=n,t[10]*=s,t[3]*=a,t[7]*=n,t[11]*=s,this}getMaxScaleOnAxis(){let e=this.elements,t=e[0]*e[0]+e[1]*e[1]+e[2]*e[2],a=e[4]*e[4]+e[5]*e[5]+e[6]*e[6],n=e[8]*e[8]+e[9]*e[9]+e[10]*e[10];return Math.sqrt(Math.max(t,a,n))}makeTranslation(e,t,a){return e.isVector3?this.set(1,0,0,e.x,0,1,0,e.y,0,0,1,e.z,0,0,0,1):this.set(1,0,0,e,0,1,0,t,0,0,1,a,0,0,0,1),this}makeRotationX(e){let t=Math.cos(e),a=Math.sin(e);return this.set(1,0,0,0,0,t,-a,0,0,a,t,0,0,0,0,1),this}makeRotationY(e){let t=Math.cos(e),a=Math.sin(e);return this.set(t,0,a,0,0,1,0,0,-a,0,t,0,0,0,0,1),this}makeRotationZ(e){let t=Math.cos(e),a=Math.sin(e);return this.set(t,-a,0,0,a,t,0,0,0,0,1,0,0,0,0,1),this}makeRotationAxis(e,t){let a=Math.cos(t),n=Math.sin(t),s=1-a,r=e.x,o=e.y,c=e.z,h=s*r,d=s*o;return this.set(h*r+a,h*o-n*c,h*c+n*o,0,h*o+n*c,d*o+a,d*c-n*r,0,h*c-n*o,d*c+n*r,s*c*c+a,0,0,0,0,1),this}makeScale(e,t,a){return this.set(e,0,0,0,0,t,0,0,0,0,a,0,0,0,0,1),this}makeShear(e,t,a,n,s,r){return this.set(1,a,s,0,e,1,r,0,t,n,1,0,0,0,0,1),this}compose(e,t,a){let n=this.elements,s=t._x,r=t._y,o=t._z,c=t._w,h=s+s,d=r+r,p=o+o,u=s*h,l=s*d,b=s*p,g=r*d,f=r*p,m=o*p,M=c*h,w=c*d,x=c*p,y=a.x,_=a.y,v=a.z;return n[0]=(1-(g+m))*y,n[1]=(l+x)*y,n[2]=(b-w)*y,n[3]=0,n[4]=(l-x)*_,n[5]=(1-(u+m))*_,n[6]=(f+M)*_,n[7]=0,n[8]=(b+w)*v,n[9]=(f-M)*v,n[10]=(1-(u+g))*v,n[11]=0,n[12]=e.x,n[13]=e.y,n[14]=e.z,n[15]=1,this}decompose(e,t,a){let n=this.elements;e.x=n[12],e.y=n[13],e.z=n[14];let s=this.determinantAffine();if(s===0)return a.set(1,1,1),t.identity(),this;let r=Zn.set(n[0],n[1],n[2]).length(),o=Zn.set(n[4],n[5],n[6]).length(),c=Zn.set(n[8],n[9],n[10]).length();s<0&&(r=-r),wa.copy(this);let h=1/r,d=1/o,p=1/c;return wa.elements[0]*=h,wa.elements[1]*=h,wa.elements[2]*=h,wa.elements[4]*=d,wa.elements[5]*=d,wa.elements[6]*=d,wa.elements[8]*=p,wa.elements[9]*=p,wa.elements[10]*=p,t.setFromRotationMatrix(wa),a.x=r,a.y=o,a.z=c,this}makePerspective(e,t,a,n,s,r,o=pa,c=!1){let h=this.elements,d=2*s/(t-e),p=2*s/(a-n),u=(t+e)/(t-e),l=(a+n)/(a-n),b,g;if(c)b=s/(r-s),g=r*s/(r-s);else if(o===pa)b=-(r+s)/(r-s),g=-2*r*s/(r-s);else if(o===bi)b=-r/(r-s),g=-r*s/(r-s);else throw new Error("THREE.Matrix4.makePerspective(): Invalid coordinate system: "+o);return h[0]=d,h[4]=0,h[8]=u,h[12]=0,h[1]=0,h[5]=p,h[9]=l,h[13]=0,h[2]=0,h[6]=0,h[10]=b,h[14]=g,h[3]=0,h[7]=0,h[11]=-1,h[15]=0,this}makeOrthographic(e,t,a,n,s,r,o=pa,c=!1){let h=this.elements,d=2/(t-e),p=2/(a-n),u=-(t+e)/(t-e),l=-(a+n)/(a-n),b,g;if(c)b=1/(r-s),g=r/(r-s);else if(o===pa)b=-2/(r-s),g=-(r+s)/(r-s);else if(o===bi)b=-1/(r-s),g=-s/(r-s);else throw new Error("THREE.Matrix4.makeOrthographic(): Invalid coordinate system: "+o);return h[0]=d,h[4]=0,h[8]=0,h[12]=u,h[1]=0,h[5]=p,h[9]=0,h[13]=l,h[2]=0,h[6]=0,h[10]=b,h[14]=g,h[3]=0,h[7]=0,h[11]=0,h[15]=1,this}equals(e){let t=this.elements,a=e.elements;for(let n=0;n<16;n++)if(t[n]!==a[n])return!1;return!0}fromArray(e,t=0){for(let a=0;a<16;a++)this.elements[a]=e[a+t];return this}toArray(e=[],t=0){let a=this.elements;return e[t]=a[0],e[t+1]=a[1],e[t+2]=a[2],e[t+3]=a[3],e[t+4]=a[4],e[t+5]=a[5],e[t+6]=a[6],e[t+7]=a[7],e[t+8]=a[8],e[t+9]=a[9],e[t+10]=a[10],e[t+11]=a[11],e[t+12]=a[12],e[t+13]=a[13],e[t+14]=a[14],e[t+15]=a[15],e}},Zn=new z,wa=new dt,Of=new z(0,0,0),zf=new z(1,1,1),dn=new z,Bs=new z,na=new z,ll=new dt,dl=new zt,Ra=class i{constructor(e=0,t=0,a=0,n=i.DEFAULT_ORDER){this.isEuler=!0,this._x=e,this._y=t,this._z=a,this._order=n}get x(){return this._x}set x(e){this._x=e,this._onChangeCallback()}get y(){return this._y}set y(e){this._y=e,this._onChangeCallback()}get z(){return this._z}set z(e){this._z=e,this._onChangeCallback()}get order(){return this._order}set order(e){this._order=e,this._onChangeCallback()}set(e,t,a,n=this._order){return this._x=e,this._y=t,this._z=a,this._order=n,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._order)}copy(e){return this._x=e._x,this._y=e._y,this._z=e._z,this._order=e._order,this._onChangeCallback(),this}setFromRotationMatrix(e,t=this._order,a=!0){let n=e.elements,s=n[0],r=n[4],o=n[8],c=n[1],h=n[5],d=n[9],p=n[2],u=n[6],l=n[10];switch(t){case"XYZ":this._y=Math.asin(Qe(o,-1,1)),Math.abs(o)<.9999999?(this._x=Math.atan2(-d,l),this._z=Math.atan2(-r,s)):(this._x=Math.atan2(u,h),this._z=0);break;case"YXZ":this._x=Math.asin(-Qe(d,-1,1)),Math.abs(d)<.9999999?(this._y=Math.atan2(o,l),this._z=Math.atan2(c,h)):(this._y=Math.atan2(-p,s),this._z=0);break;case"ZXY":this._x=Math.asin(Qe(u,-1,1)),Math.abs(u)<.9999999?(this._y=Math.atan2(-p,l),this._z=Math.atan2(-r,h)):(this._y=0,this._z=Math.atan2(c,s));break;case"ZYX":this._y=Math.asin(-Qe(p,-1,1)),Math.abs(p)<.9999999?(this._x=Math.atan2(u,l),this._z=Math.atan2(c,s)):(this._x=0,this._z=Math.atan2(-r,h));break;case"YZX":this._z=Math.asin(Qe(c,-1,1)),Math.abs(c)<.9999999?(this._x=Math.atan2(-d,h),this._y=Math.atan2(-p,s)):(this._x=0,this._y=Math.atan2(o,l));break;case"XZY":this._z=Math.asin(-Qe(r,-1,1)),Math.abs(r)<.9999999?(this._x=Math.atan2(u,h),this._y=Math.atan2(o,s)):(this._x=Math.atan2(-d,l),this._y=0);break;default:je("Euler: .setFromRotationMatrix() encountered an unknown order: "+t)}return this._order=t,a===!0&&this._onChangeCallback(),this}setFromQuaternion(e,t,a){return ll.makeRotationFromQuaternion(e),this.setFromRotationMatrix(ll,t,a)}setFromVector3(e,t=this._order){return this.set(e.x,e.y,e.z,t)}reorder(e){return dl.setFromEuler(this),this.setFromQuaternion(dl,e)}equals(e){return e._x===this._x&&e._y===this._y&&e._z===this._z&&e._order===this._order}fromArray(e){return this._x=e[0],this._y=e[1],this._z=e[2],e[3]!==void 0&&(this._order=e[3]),this._onChangeCallback(),this}toArray(e=[],t=0){return e[t]=this._x,e[t+1]=this._y,e[t+2]=this._z,e[t+3]=this._order,e}_onChange(e){return this._onChangeCallback=e,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._order}};Ra.DEFAULT_ORDER="XYZ";var Yi=class{constructor(){this.mask=1}set(e){this.mask=(1<<e|0)>>>0}enable(e){this.mask|=1<<e|0}enableAll(){this.mask=-1}toggle(e){this.mask^=1<<e|0}disable(e){this.mask&=~(1<<e|0)}disableAll(){this.mask=0}test(e){return(this.mask&e.mask)!==0}isEnabled(e){return(this.mask&(1<<e|0))!==0}},Bf=0,fl=new z,Qn=new zt,Xa=new dt,js=new z,Ui=new z,jf=new z,Gf=new zt,ul=new z(1,0,0),bl=new z(0,1,0),pl=new z(0,0,1),ml={type:"added"},Hf={type:"removed"},$n={type:"childadded",child:null},Sc={type:"childremoved",child:null},Ac=!0,Ec=!0,Nt=class i extends Ua{constructor(){super(),this.isObject3D=!0,Object.defineProperty(this,"id",{value:Bf++}),this.uuid=Ii(),this.name="",this.type="Object3D",this.parent=null,this.children=[],this.up=i.DEFAULT_UP.clone();let e=new z,t=new Ra,a=new zt,n=new z(1,1,1);function s(){a.setFromEuler(t,!1)}function r(){t.setFromQuaternion(a,void 0,!1)}t._onChange(s),a._onChange(r),Object.defineProperties(this,{position:{configurable:!0,enumerable:!0,value:e},rotation:{configurable:!0,enumerable:!0,value:t},quaternion:{configurable:!0,enumerable:!0,value:a},scale:{configurable:!0,enumerable:!0,value:n},modelViewMatrix:{value:new dt},normalMatrix:{value:new We}}),this.matrix=new dt,this.matrixWorld=new dt,this.matrixAutoUpdate=Ac,this.matrixWorldAutoUpdate=Ec,this.matrixWorldNeedsUpdate=!1,this.layers=new Yi,this.visible=!0,this.castShadow=!1,this.receiveShadow=!1,this.frustumCulled=!0,this.renderOrder=0,this.animations=[],this.customDepthMaterial=void 0,this.customDistanceMaterial=void 0,this.static=!1,this.userData={},this.pivot=null}onBeforeShadow(){}onAfterShadow(){}onBeforeRender(){}onAfterRender(){}applyMatrix4(e){this.matrixAutoUpdate&&this.updateMatrix(),this.matrix.premultiply(e),this.matrix.decompose(this.position,this.quaternion,this.scale),this.pivot!==null&&this.position.copy(this.pivot).applyMatrix4(this.matrix).sub(this.pivot)}applyQuaternion(e){return this.quaternion.premultiply(e),this}setRotationFromAxisAngle(e,t){this.quaternion.setFromAxisAngle(e,t)}setRotationFromEuler(e){this.quaternion.setFromEuler(e,!0)}setRotationFromMatrix(e){this.quaternion.setFromRotationMatrix(e)}setRotationFromQuaternion(e){this.quaternion.copy(e)}rotateOnAxis(e,t){return Qn.setFromAxisAngle(e,t),this.quaternion.multiply(Qn),this}rotateOnWorldAxis(e,t){return Qn.setFromAxisAngle(e,t),this.quaternion.premultiply(Qn),this}rotateX(e){return this.rotateOnAxis(ul,e)}rotateY(e){return this.rotateOnAxis(bl,e)}rotateZ(e){return this.rotateOnAxis(pl,e)}translateOnAxis(e,t){return fl.copy(e).applyQuaternion(this.quaternion),this.position.add(fl.multiplyScalar(t)),this}translateX(e){return this.translateOnAxis(ul,e)}translateY(e){return this.translateOnAxis(bl,e)}translateZ(e){return this.translateOnAxis(pl,e)}localToWorld(e){return this.updateWorldMatrix(!0,!1),e.applyMatrix4(this.matrixWorld)}worldToLocal(e){return this.updateWorldMatrix(!0,!1),e.applyMatrix4(Xa.copy(this.matrixWorld).invert())}lookAt(e,t,a){e.isVector3?js.copy(e):js.set(e,t,a);let n=this.parent;this.updateWorldMatrix(!0,!1),Ui.setFromMatrixPosition(this.matrixWorld),this.isCamera||this.isLight?Xa.lookAt(Ui,js,this.up):Xa.lookAt(js,Ui,this.up),this.quaternion.setFromRotationMatrix(Xa),n&&(Xa.extractRotation(n.matrixWorld),Qn.setFromRotationMatrix(Xa),this.quaternion.premultiply(Qn.invert()))}add(e){if(arguments.length>1){for(let t=0;t<arguments.length;t++)this.add(arguments[t]);return this}return e===this?(ze("Object3D.add: object can't be added as a child of itself.",e),this):(e&&e.isObject3D?(e.removeFromParent(),e.parent=this,this.children.push(e),e.dispatchEvent(ml),$n.child=e,this.dispatchEvent($n),$n.child=null):ze("Object3D.add: object not an instance of THREE.Object3D.",e),this)}remove(e){if(arguments.length>1){for(let a=0;a<arguments.length;a++)this.remove(arguments[a]);return this}let t=this.children.indexOf(e);return t!==-1&&(e.parent=null,this.children.splice(t,1),e.dispatchEvent(Hf),Sc.child=e,this.dispatchEvent(Sc),Sc.child=null),this}removeFromParent(){let e=this.parent;return e!==null&&e.remove(this),this}clear(){return this.remove(...this.children)}attach(e){return this.updateWorldMatrix(!0,!1),Xa.copy(this.matrixWorld).invert(),e.parent!==null&&(e.parent.updateWorldMatrix(!0,!1),Xa.multiply(e.parent.matrixWorld)),e.applyMatrix4(Xa),e.removeFromParent(),e.parent=this,this.children.push(e),e.updateWorldMatrix(!1,!0),e.dispatchEvent(ml),$n.child=e,this.dispatchEvent($n),$n.child=null,this}getObjectById(e){return this.getObjectByProperty("id",e)}getObjectByName(e){return this.getObjectByProperty("name",e)}getObjectByProperty(e,t){if(this[e]===t)return this;for(let a=0,n=this.children.length;a<n;a++){let r=this.children[a].getObjectByProperty(e,t);if(r!==void 0)return r}}getObjectsByProperty(e,t,a=[]){this[e]===t&&a.push(this);let n=this.children;for(let s=0,r=n.length;s<r;s++)n[s].getObjectsByProperty(e,t,a);return a}getWorldPosition(e){return this.updateWorldMatrix(!0,!1),e.setFromMatrixPosition(this.matrixWorld)}getWorldQuaternion(e){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Ui,e,jf),e}getWorldScale(e){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Ui,Gf,e),e}getWorldDirection(e){this.updateWorldMatrix(!0,!1);let t=this.matrixWorld.elements;return e.set(t[8],t[9],t[10]).normalize()}raycast(){}intersectsFrustum(){return!0}traverse(e){e(this);let t=this.children;for(let a=0,n=t.length;a<n;a++)t[a].traverse(e)}traverseVisible(e){if(this.visible===!1)return;e(this);let t=this.children;for(let a=0,n=t.length;a<n;a++)t[a].traverseVisible(e)}traverseAncestors(e){let t=this.parent;t!==null&&(e(t),t.traverseAncestors(e))}updateMatrix(){this.matrix.compose(this.position,this.quaternion,this.scale);let e=this.pivot;if(e!==null){let t=e.x,a=e.y,n=e.z,s=this.matrix.elements;s[12]+=t-s[0]*t-s[4]*a-s[8]*n,s[13]+=a-s[1]*t-s[5]*a-s[9]*n,s[14]+=n-s[2]*t-s[6]*a-s[10]*n}this.matrixWorldNeedsUpdate=!0}updateMatrixWorld(e){this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||e)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,e=!0);let t=this.children;for(let a=0,n=t.length;a<n;a++)t[a].updateMatrixWorld(e)}updateWorldMatrix(e,t,a=!1){let n=this.parent;if(e===!0&&n!==null&&n.updateWorldMatrix(!0,!1)===!0&&(a=!0),this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||a)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,a=!0),t===!0){let s=this.children;for(let r=0,o=s.length;r<o;r++)s[r].updateWorldMatrix(!1,!0,a)}return a}toJSON(e){let t=e===void 0||typeof e=="string",a={};t&&(e={geometries:{},materials:{},textures:{},images:{},shapes:{},skeletons:{},animations:{},nodes:{}},a.metadata={version:4.7,type:"Object",generator:"Object3D.toJSON"});let n={};n.uuid=this.uuid,n.type=this.type,n.name=this.name,n.castShadow=this.castShadow,n.receiveShadow=this.receiveShadow,n.visible=this.visible,n.frustumCulled=this.frustumCulled,n.renderOrder=this.renderOrder,n.static=this.static,n.matrixAutoUpdate=this.matrixAutoUpdate,n.matrixWorldAutoUpdate=this.matrixWorldAutoUpdate,Object.keys(this.userData).length>0&&(n.userData=this.userData),n.layers=this.layers.mask,n.matrix=this.matrix.toArray(),n.up=this.up.toArray(),this.pivot!==null&&(n.pivot=this.pivot.toArray()),this.morphTargetDictionary!==void 0&&(n.morphTargetDictionary=Object.assign({},this.morphTargetDictionary)),this.morphTargetInfluences!==void 0&&(n.morphTargetInfluences=this.morphTargetInfluences.slice()),this.isMesh&&(n.count=this.count),this.isInstancedMesh&&(n.type="InstancedMesh",n.instanceMatrix=this.instanceMatrix.toJSON(),this.instanceColor!==null&&(n.instanceColor=this.instanceColor.toJSON()),this.morphTexture!==null&&(n.morphTexture=this.morphTexture.toJSON(e))),this.isBatchedMesh&&(n.type="BatchedMesh",n.perObjectFrustumCulled=this.perObjectFrustumCulled,n.sortObjects=this.sortObjects,n.drawRanges=this._drawRanges,n.reservedRanges=this._reservedRanges,n.geometryInfo=this._geometryInfo.map(o=>({...o,boundingBox:o.boundingBox?o.boundingBox.toJSON():void 0,boundingSphere:o.boundingSphere?o.boundingSphere.toJSON():void 0})),n.instanceInfo=this._instanceInfo.map(o=>({...o})),n.availableInstanceIds=this._availableInstanceIds.slice(),n.availableGeometryIds=this._availableGeometryIds.slice(),n.nextIndexStart=this._nextIndexStart,n.nextVertexStart=this._nextVertexStart,n.geometryCount=this._geometryCount,n.maxInstanceCount=this._maxInstanceCount,n.maxVertexCount=this._maxVertexCount,n.maxIndexCount=this._maxIndexCount,n.geometryInitialized=this._geometryInitialized,n.matricesTexture=this._matricesTexture.toJSON(e),n.indirectTexture=this._indirectTexture.toJSON(e),this._colorsTexture!==null&&(n.colorsTexture=this._colorsTexture.toJSON(e)),this.boundingSphere!==null&&(n.boundingSphere=this.boundingSphere.toJSON()),this.boundingBox!==null&&(n.boundingBox=this.boundingBox.toJSON()));function s(o,c){return o[c.uuid]===void 0&&(o[c.uuid]=c.toJSON(e)),c.uuid}if(this.isScene)this.background&&(this.background.isColor?n.background=this.background.toJSON():this.background.isTexture&&(n.background=this.background.toJSON(e).uuid)),this.environment&&this.environment.isTexture&&this.environment.isRenderTargetTexture!==!0&&(n.environment=this.environment.toJSON(e).uuid);else if(this.isMesh||this.isLine||this.isPoints){n.geometry=s(e.geometries,this.geometry);let o=this.geometry.parameters;if(o!==void 0&&o.shapes!==void 0){let c=o.shapes;if(Array.isArray(c))for(let h=0,d=c.length;h<d;h++){let p=c[h];s(e.shapes,p)}else s(e.shapes,c)}}if(this.isSkinnedMesh&&(n.bindMode=this.bindMode,n.bindMatrix=this.bindMatrix.toArray(),this.skeleton!==void 0&&(s(e.skeletons,this.skeleton),n.skeleton=this.skeleton.uuid)),this.material!==void 0)if(Array.isArray(this.material)){let o=[];for(let c=0,h=this.material.length;c<h;c++)o.push(s(e.materials,this.material[c]));n.material=o}else n.material=s(e.materials,this.material);if(this.children.length>0){n.children=[];for(let o=0;o<this.children.length;o++)n.children.push(this.children[o].toJSON(e).object)}if(this.animations.length>0){n.animations=[];for(let o=0;o<this.animations.length;o++){let c=this.animations[o];n.animations.push(s(e.animations,c))}}if(t){let o=r(e.geometries),c=r(e.materials),h=r(e.textures),d=r(e.images),p=r(e.shapes),u=r(e.skeletons),l=r(e.animations),b=r(e.nodes);o.length>0&&(a.geometries=o),c.length>0&&(a.materials=c),h.length>0&&(a.textures=h),d.length>0&&(a.images=d),p.length>0&&(a.shapes=p),u.length>0&&(a.skeletons=u),l.length>0&&(a.animations=l),b.length>0&&(a.nodes=b)}return a.object=n,a;function r(o){let c=[];for(let h in o){let d=o[h];delete d.metadata,c.push(d)}return c}}clone(e){return new this.constructor().copy(this,e)}copy(e,t=!0){if(this.name=e.name,this.up.copy(e.up),this.position.copy(e.position),this.rotation.order=e.rotation.order,this.quaternion.copy(e.quaternion),this.scale.copy(e.scale),this.pivot=e.pivot!==null?e.pivot.clone():null,this.matrix.copy(e.matrix),this.matrixWorld.copy(e.matrixWorld),this.matrixAutoUpdate=e.matrixAutoUpdate,this.matrixWorldAutoUpdate=e.matrixWorldAutoUpdate,this.matrixWorldNeedsUpdate=e.matrixWorldNeedsUpdate,this.layers.mask=e.layers.mask,this.visible=e.visible,this.castShadow=e.castShadow,this.receiveShadow=e.receiveShadow,this.frustumCulled=e.frustumCulled,this.renderOrder=e.renderOrder,this.static=e.static,this.animations=e.animations.slice(),this.userData=JSON.parse(JSON.stringify(e.userData)),t===!0)for(let a=0;a<e.children.length;a++){let n=e.children[a];this.add(n.clone())}return this}dispose(){this.dispatchEvent({type:"dispose"})}static get DEFAULT_MATRIX_AUTO_UPDATE(){return ma('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.'),Ac}static set DEFAULT_MATRIX_AUTO_UPDATE(e){ma('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.'),Ac=e}static get DEFAULT_MATRIX_WORLD_AUTO_UPDATE(){return ma('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.'),Ec}static set DEFAULT_MATRIX_WORLD_AUTO_UPDATE(e){ma('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.'),Ec=e}};Nt.DEFAULT_UP=new z(0,1,0);var sa=class extends Nt{constructor(){super(),this.isGroup=!0,this.type="Group"}},Vf={type:"move"},gi=class{constructor(){this._targetRay=null,this._grip=null,this._hand=null}getHandSpace(){return this._hand===null&&(this._hand=new sa,this._hand.matrixAutoUpdate=!1,this._hand.visible=!1,this._hand.joints={},this._hand.inputState={pinching:!1}),this._hand}getTargetRaySpace(){return this._targetRay===null&&(this._targetRay=new sa,this._targetRay.matrixAutoUpdate=!1,this._targetRay.visible=!1,this._targetRay.hasLinearVelocity=!1,this._targetRay.linearVelocity=new z,this._targetRay.hasAngularVelocity=!1,this._targetRay.angularVelocity=new z),this._targetRay}getGripSpace(){return this._grip===null&&(this._grip=new sa,this._grip.matrixAutoUpdate=!1,this._grip.visible=!1,this._grip.hasLinearVelocity=!1,this._grip.linearVelocity=new z,this._grip.hasAngularVelocity=!1,this._grip.angularVelocity=new z,this._grip.eventsEnabled=!1),this._grip}dispatchEvent(e){return this._targetRay!==null&&this._targetRay.dispatchEvent(e),this._grip!==null&&this._grip.dispatchEvent(e),this._hand!==null&&this._hand.dispatchEvent(e),this}connect(e){if(e&&e.hand){let t=this._hand;if(t)for(let a of e.hand.values())this._getHandJoint(t,a)}return this.dispatchEvent({type:"connected",data:e}),this}disconnect(e){return this.dispatchEvent({type:"disconnected",data:e}),this._targetRay!==null&&(this._targetRay.visible=!1),this._grip!==null&&(this._grip.visible=!1),this._hand!==null&&(this._hand.visible=!1),this}update(e,t,a){let n=null,s=null,r=null,o=this._targetRay,c=this._grip,h=this._hand;if(e&&t.session.visibilityState!=="visible-blurred"){if(h&&e.hand){r=!0;for(let g of e.hand.values()){let f=t.getJointPose(g,a),m=this._getHandJoint(h,g);f!==null&&(m.matrix.fromArray(f.transform.matrix),m.matrix.decompose(m.position,m.quaternion,m.scale),m.matrixWorldNeedsUpdate=!0,m.jointRadius=f.radius),m.visible=f!==null}let d=h.joints["index-finger-tip"],p=h.joints["thumb-tip"],u=d.position.distanceTo(p.position),l=.02,b=.005;h.inputState.pinching&&u>l+b?(h.inputState.pinching=!1,this.dispatchEvent({type:"pinchend",handedness:e.handedness,target:this})):!h.inputState.pinching&&u<=l-b&&(h.inputState.pinching=!0,this.dispatchEvent({type:"pinchstart",handedness:e.handedness,target:this}))}else c!==null&&e.gripSpace&&(s=t.getPose(e.gripSpace,a),s!==null&&(c.matrix.fromArray(s.transform.matrix),c.matrix.decompose(c.position,c.quaternion,c.scale),c.matrixWorldNeedsUpdate=!0,s.linearVelocity?(c.hasLinearVelocity=!0,c.linearVelocity.copy(s.linearVelocity)):c.hasLinearVelocity=!1,s.angularVelocity?(c.hasAngularVelocity=!0,c.angularVelocity.copy(s.angularVelocity)):c.hasAngularVelocity=!1,c.eventsEnabled&&c.dispatchEvent({type:"gripUpdated",data:e,target:this})));o!==null&&(n=t.getPose(e.targetRaySpace,a),n===null&&s!==null&&(n=s),n!==null&&(o.matrix.fromArray(n.transform.matrix),o.matrix.decompose(o.position,o.quaternion,o.scale),o.matrixWorldNeedsUpdate=!0,n.linearVelocity?(o.hasLinearVelocity=!0,o.linearVelocity.copy(n.linearVelocity)):o.hasLinearVelocity=!1,n.angularVelocity?(o.hasAngularVelocity=!0,o.angularVelocity.copy(n.angularVelocity)):o.hasAngularVelocity=!1,this.dispatchEvent(Vf)))}return o!==null&&(o.visible=n!==null),c!==null&&(c.visible=s!==null),h!==null&&(h.visible=r!==null),this}_getHandJoint(e,t){if(e.joints[t.jointName]===void 0){let a=new sa;a.matrixAutoUpdate=!1,a.visible=!1,e.joints[t.jointName]=a,e.add(a)}return e.joints[t.jointName]}},xd={aliceblue:15792383,antiquewhite:16444375,aqua:65535,aquamarine:8388564,azure:15794175,beige:16119260,bisque:16770244,black:0,blanchedalmond:16772045,blue:255,blueviolet:9055202,brown:10824234,burlywood:14596231,cadetblue:6266528,chartreuse:8388352,chocolate:13789470,coral:16744272,cornflowerblue:6591981,cornsilk:16775388,crimson:14423100,cyan:65535,darkblue:139,darkcyan:35723,darkgoldenrod:12092939,darkgray:11119017,darkgreen:25600,darkgrey:11119017,darkkhaki:12433259,darkmagenta:9109643,darkolivegreen:5597999,darkorange:16747520,darkorchid:10040012,darkred:9109504,darksalmon:15308410,darkseagreen:9419919,darkslateblue:4734347,darkslategray:3100495,darkslategrey:3100495,darkturquoise:52945,darkviolet:9699539,deeppink:16716947,deepskyblue:49151,dimgray:6908265,dimgrey:6908265,dodgerblue:2003199,firebrick:11674146,floralwhite:16775920,forestgreen:2263842,fuchsia:16711935,gainsboro:14474460,ghostwhite:16316671,gold:16766720,goldenrod:14329120,gray:8421504,green:32768,greenyellow:11403055,grey:8421504,honeydew:15794160,hotpink:16738740,indianred:13458524,indigo:4915330,ivory:16777200,khaki:15787660,lavender:15132410,lavenderblush:16773365,lawngreen:8190976,lemonchiffon:16775885,lightblue:11393254,lightcoral:15761536,lightcyan:14745599,lightgoldenrodyellow:16448210,lightgray:13882323,lightgreen:9498256,lightgrey:13882323,lightpink:16758465,lightsalmon:16752762,lightseagreen:2142890,lightskyblue:8900346,lightslategray:7833753,lightslategrey:7833753,lightsteelblue:11584734,lightyellow:16777184,lime:65280,limegreen:3329330,linen:16445670,magenta:16711935,maroon:8388608,mediumaquamarine:6737322,mediumblue:205,mediumorchid:12211667,mediumpurple:9662683,mediumseagreen:3978097,mediumslateblue:8087790,mediumspringgreen:64154,mediumturquoise:4772300,mediumvioletred:13047173,midnightblue:1644912,mintcream:16121850,mistyrose:16770273,moccasin:16770229,navajowhite:16768685,navy:128,oldlace:16643558,olive:8421376,olivedrab:7048739,orange:16753920,orangered:16729344,orchid:14315734,palegoldenrod:15657130,palegreen:10025880,paleturquoise:11529966,palevioletred:14381203,papayawhip:16773077,peachpuff:16767673,peru:13468991,pink:16761035,plum:14524637,powderblue:11591910,purple:8388736,rebeccapurple:6697881,red:16711680,rosybrown:12357519,royalblue:4286945,saddlebrown:9127187,salmon:16416882,sandybrown:16032864,seagreen:3050327,seashell:16774638,sienna:10506797,silver:12632256,skyblue:8900331,slateblue:6970061,slategray:7372944,slategrey:7372944,snow:16775930,springgreen:65407,steelblue:4620980,tan:13808780,teal:32896,thistle:14204888,tomato:16737095,turquoise:4251856,violet:15631086,wheat:16113331,white:16777215,whitesmoke:16119285,yellow:16776960,yellowgreen:10145074},Sa={h:0,s:0,l:0},Cn={h:0,s:0,l:0};function Tc(i,e,t){return t<0&&(t+=1),t>1&&(t-=1),t<1/6?i+(e-i)*6*t:t<1/2?e:t<2/3?i+(e-i)*6*(2/3-t):i}var Ge=class{constructor(e,t,a){return this.isColor=!0,this.r=1,this.g=1,this.b=1,this.set(e,t,a)}set(e,t,a){if(t===void 0&&a===void 0){let n=e;n&&n.isColor?this.copy(n):typeof n=="number"?this.setHex(n):typeof n=="string"&&this.setStyle(n)}else this.setRGB(e,t,a);return this}setScalar(e){return this.r=e,this.g=e,this.b=e,this}setHex(e,t=Ht){return e=Math.floor(e),this.r=(e>>16&255)/255,this.g=(e>>8&255)/255,this.b=(e&255)/255,st.colorSpaceToWorking(this,t),this}setRGB(e,t,a,n=st.workingColorSpace){return this.r=e,this.g=t,this.b=a,st.colorSpaceToWorking(this,n),this}setHSL(e,t,a,n=st.workingColorSpace){if(e=Pf(e,1),t=Qe(t,0,1),a=Qe(a,0,1),t===0)this.r=this.g=this.b=a;else{let s=a<=.5?a*(1+t):a+t-a*t,r=2*a-s;this.r=Tc(r,s,e+1/3),this.g=Tc(r,s,e),this.b=Tc(r,s,e-1/3)}return st.colorSpaceToWorking(this,n),this}setStyle(e,t=Ht){function a(s){s!==void 0&&parseFloat(s)<1&&je("Color: Alpha component of "+e+" will be ignored.")}let n;if(n=/^(\w+)\(([^\)]*)\)/.exec(e)){let s,r=n[1],o=n[2];switch(r){case"rgb":case"rgba":if(s=/^\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return a(s[4]),this.setRGB(Math.min(255,parseInt(s[1],10))/255,Math.min(255,parseInt(s[2],10))/255,Math.min(255,parseInt(s[3],10))/255,t);if(s=/^\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return a(s[4]),this.setRGB(Math.min(100,parseFloat(s[1]))/100,Math.min(100,parseFloat(s[2]))/100,Math.min(100,parseFloat(s[3]))/100,t);break;case"hsl":case"hsla":if(s=/^\s*([+-]?(?:\d+(?:\.\d+)?|\.\d+))\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return a(s[4]),this.setHSL(parseFloat(s[1])/360,parseFloat(s[2])/100,parseFloat(s[3])/100,t);break;default:je("Color: Unknown color model "+e)}}else if(n=/^\#([A-Fa-f\d]+)$/.exec(e)){let s=n[1],r=s.length;if(r===3)return this.setRGB(parseInt(s.charAt(0),16)/15,parseInt(s.charAt(1),16)/15,parseInt(s.charAt(2),16)/15,t);if(r===6)return this.setHex(parseInt(s,16),t);je("Color: Invalid hex color "+e)}else if(e&&e.length>0)return this.setColorName(e,t);return this}setColorName(e,t=Ht){let a=xd[e.toLowerCase()];return a!==void 0?this.setHex(a,t):je("Color: Unknown color "+e),this}clone(){return new this.constructor(this.r,this.g,this.b)}copy(e){return this.r=e.r,this.g=e.g,this.b=e.b,this}copySRGBToLinear(e){return this.r=Qa(e.r),this.g=Qa(e.g),this.b=Qa(e.b),this}copyLinearToSRGB(e){return this.r=li(e.r),this.g=li(e.g),this.b=li(e.b),this}convertSRGBToLinear(){return this.copySRGBToLinear(this),this}convertLinearToSRGB(){return this.copyLinearToSRGB(this),this}getHex(e=Ht){return st.workingToColorSpace(Kt.copy(this),e),Math.round(Qe(Kt.r*255,0,255))*65536+Math.round(Qe(Kt.g*255,0,255))*256+Math.round(Qe(Kt.b*255,0,255))}getHexString(e=Ht){return("000000"+this.getHex(e).toString(16)).slice(-6)}getHSL(e,t=st.workingColorSpace){st.workingToColorSpace(Kt.copy(this),t);let a=Kt.r,n=Kt.g,s=Kt.b,r=Math.max(a,n,s),o=Math.min(a,n,s),c,h,d=(o+r)/2;if(o===r)c=0,h=0;else{let p=r-o;switch(h=d<=.5?p/(r+o):p/(2-r-o),r){case a:c=(n-s)/p+(n<s?6:0);break;case n:c=(s-a)/p+2;break;case s:c=(a-n)/p+4;break}c/=6}return e.h=c,e.s=h,e.l=d,e}getRGB(e,t=st.workingColorSpace){return st.workingToColorSpace(Kt.copy(this),t),e.r=Kt.r,e.g=Kt.g,e.b=Kt.b,e}getStyle(e=Ht){st.workingToColorSpace(Kt.copy(this),e);let t=Kt.r,a=Kt.g,n=Kt.b;return e!==Ht?`color(${e} ${t.toFixed(3)} ${a.toFixed(3)} ${n.toFixed(3)})`:`rgb(${Math.round(t*255)},${Math.round(a*255)},${Math.round(n*255)})`}offsetHSL(e,t,a){return this.getHSL(Sa),this.setHSL(Sa.h+e,Sa.s+t,Sa.l+a)}add(e){return this.r+=e.r,this.g+=e.g,this.b+=e.b,this}addColors(e,t){return this.r=e.r+t.r,this.g=e.g+t.g,this.b=e.b+t.b,this}addScalar(e){return this.r+=e,this.g+=e,this.b+=e,this}sub(e){return this.r=Math.max(0,this.r-e.r),this.g=Math.max(0,this.g-e.g),this.b=Math.max(0,this.b-e.b),this}multiply(e){return this.r*=e.r,this.g*=e.g,this.b*=e.b,this}multiplyScalar(e){return this.r*=e,this.g*=e,this.b*=e,this}lerp(e,t){return this.r+=(e.r-this.r)*t,this.g+=(e.g-this.g)*t,this.b+=(e.b-this.b)*t,this}lerpColors(e,t,a){return this.r=e.r+(t.r-e.r)*a,this.g=e.g+(t.g-e.g)*a,this.b=e.b+(t.b-e.b)*a,this}lerpHSL(e,t){this.getHSL(Sa),e.getHSL(Cn),Sa.s===0&&(Sa.h=Cn.h),Cn.s===0&&(Cn.h=Sa.h);let a=vc(Sa.h,Cn.h,t),n=vc(Sa.s,Cn.s,t),s=vc(Sa.l,Cn.l,t);return this.setHSL(a,n,s),this}setFromVector3(e){return this.r=e.x,this.g=e.y,this.b=e.z,this}applyMatrix3(e){let t=this.r,a=this.g,n=this.b,s=e.elements;return this.r=s[0]*t+s[3]*a+s[6]*n,this.g=s[1]*t+s[4]*a+s[7]*n,this.b=s[2]*t+s[5]*a+s[8]*n,this}equals(e){return e.r===this.r&&e.g===this.g&&e.b===this.b}fromArray(e,t=0){return this.r=e[t],this.g=e[t+1],this.b=e[t+2],this}toArray(e=[],t=0){return e[t]=this.r,e[t+1]=this.g,e[t+2]=this.b,e}fromBufferAttribute(e,t){return this.r=e.getX(t),this.g=e.getY(t),this.b=e.getZ(t),this}toJSON(){return this.getHex()}*[Symbol.iterator](){yield this.r,yield this.g,yield this.b}},Kt=new Ge;Ge.NAMES=xd;var $a=class extends Nt{constructor(){super(),this.isScene=!0,this.type="Scene",this.background=null,this.environment=null,this.fog=null,this.backgroundBlurriness=0,this.backgroundIntensity=1,this.backgroundRotation=new Ra,this.environmentIntensity=1,this.environmentRotation=new Ra,this.overrideMaterial=null,typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}copy(e,t){return super.copy(e,t),this.background=e.background!==null?e.background.clone():null,this.environment=e.environment!==null?e.environment.clone():null,this.fog=e.fog!==null?e.fog.clone():null,this.backgroundBlurriness=e.backgroundBlurriness,this.backgroundIntensity=e.backgroundIntensity,this.backgroundRotation.copy(e.backgroundRotation),this.environmentIntensity=e.environmentIntensity,this.environmentRotation.copy(e.environmentRotation),this.overrideMaterial=e.overrideMaterial!==null?e.overrideMaterial.clone():null,this.matrixAutoUpdate=e.matrixAutoUpdate,this}toJSON(e){let t=super.toJSON(e);return this.fog!==null&&(t.object.fog=this.fog.toJSON()),t.object.backgroundBlurriness=this.backgroundBlurriness,t.object.backgroundIntensity=this.backgroundIntensity,t.object.backgroundRotation=this.backgroundRotation.toArray(),t.object.environmentIntensity=this.environmentIntensity,t.object.environmentRotation=this.environmentRotation.toArray(),t}},Aa=new z,Ja=new z,Rc=new z,Ka=new z,ei=new z,ti=new z,gl=new z,Ic=new z,Cc=new z,kc=new z,Pc=new rt,Nc=new rt,Fc=new rt,Zi=class i{constructor(e=new z,t=new z,a=new z){this.a=e,this.b=t,this.c=a}static getNormal(e,t,a,n){n.subVectors(a,t),Aa.subVectors(e,t),n.cross(Aa);let s=n.lengthSq();return s>0?n.multiplyScalar(1/Math.sqrt(s)):n.set(0,0,0)}static getBarycoord(e,t,a,n,s){Aa.subVectors(n,t),Ja.subVectors(a,t),Rc.subVectors(e,t);let r=Aa.dot(Aa),o=Aa.dot(Ja),c=Aa.dot(Rc),h=Ja.dot(Ja),d=Ja.dot(Rc),p=r*h-o*o;if(p===0)return s.set(0,0,0),null;let u=1/p,l=(h*c-o*d)*u,b=(r*d-o*c)*u;return s.set(1-l-b,b,l)}static containsPoint(e,t,a,n){return this.getBarycoord(e,t,a,n,Ka)===null?!1:Ka.x>=0&&Ka.y>=0&&Ka.x+Ka.y<=1}static getInterpolation(e,t,a,n,s,r,o,c){return this.getBarycoord(e,t,a,n,Ka)===null?(c.x=0,c.y=0,"z"in c&&(c.z=0),"w"in c&&(c.w=0),null):(c.setScalar(0),c.addScaledVector(s,Ka.x),c.addScaledVector(r,Ka.y),c.addScaledVector(o,Ka.z),c)}static getInterpolatedAttribute(e,t,a,n,s,r){return Pc.setScalar(0),Nc.setScalar(0),Fc.setScalar(0),Pc.fromBufferAttribute(e,t),Nc.fromBufferAttribute(e,a),Fc.fromBufferAttribute(e,n),r.setScalar(0),r.addScaledVector(Pc,s.x),r.addScaledVector(Nc,s.y),r.addScaledVector(Fc,s.z),r}static isFrontFacing(e,t,a,n){return Aa.subVectors(a,t),Ja.subVectors(e,t),Aa.cross(Ja).dot(n)<0}set(e,t,a){return this.a.copy(e),this.b.copy(t),this.c.copy(a),this}setFromPointsAndIndices(e,t,a,n){return this.a.copy(e[t]),this.b.copy(e[a]),this.c.copy(e[n]),this}setFromAttributeAndIndices(e,t,a,n){return this.a.fromBufferAttribute(e,t),this.b.fromBufferAttribute(e,a),this.c.fromBufferAttribute(e,n),this}clone(){return new this.constructor().copy(this)}copy(e){return this.a.copy(e.a),this.b.copy(e.b),this.c.copy(e.c),this}getArea(){return Aa.subVectors(this.c,this.b),Ja.subVectors(this.a,this.b),Aa.cross(Ja).length()*.5}getMidpoint(e){return e.addVectors(this.a,this.b).add(this.c).multiplyScalar(1/3)}getNormal(e){return i.getNormal(this.a,this.b,this.c,e)}getPlane(e){return e.setFromCoplanarPoints(this.a,this.b,this.c)}getBarycoord(e,t){return i.getBarycoord(e,this.a,this.b,this.c,t)}getInterpolation(e,t,a,n,s){return i.getInterpolation(e,this.a,this.b,this.c,t,a,n,s)}containsPoint(e){return i.containsPoint(e,this.a,this.b,this.c)}isFrontFacing(e){return i.isFrontFacing(this.a,this.b,this.c,e)}intersectsBox(e){return e.intersectsTriangle(this)}closestPointToPoint(e,t){let a=this.a,n=this.b,s=this.c,r,o;ei.subVectors(n,a),ti.subVectors(s,a),Ic.subVectors(e,a);let c=ei.dot(Ic),h=ti.dot(Ic);if(c<=0&&h<=0)return t.copy(a);Cc.subVectors(e,n);let d=ei.dot(Cc),p=ti.dot(Cc);if(d>=0&&p<=d)return t.copy(n);let u=c*p-d*h;if(u<=0&&c>=0&&d<=0&&c-d>0)return r=c/(c-d),t.copy(a).addScaledVector(ei,r);kc.subVectors(e,s);let l=ei.dot(kc),b=ti.dot(kc);if(b>=0&&l<=b)return t.copy(s);let g=l*h-c*b;if(g<=0&&h>=0&&b<=0)return o=h/(h-b),t.copy(a).addScaledVector(ti,o);let f=d*b-l*p;if(f<=0&&p-d>=0&&l-b>=0)return gl.subVectors(s,n),o=(p-d)/(p-d+(l-b)),t.copy(n).addScaledVector(gl,o);let m=1/(f+g+u);return r=g*m,o=u*m,t.copy(a).addScaledVector(ei,r).addScaledVector(ti,o)}equals(e){return e.a.equals(this.a)&&e.b.equals(this.b)&&e.c.equals(this.c)}},Oa=class{constructor(e=new z(1/0,1/0,1/0),t=new z(-1/0,-1/0,-1/0)){this.isBox3=!0,this.min=e,this.max=t}set(e,t){return this.min.copy(e),this.max.copy(t),this}setFromArray(e){this.makeEmpty();for(let t=0,a=e.length;t<a;t+=3)this.expandByPoint(Ea.fromArray(e,t));return this}setFromBufferAttribute(e){this.makeEmpty();for(let t=0,a=e.count;t<a;t++)this.expandByPoint(Ea.fromBufferAttribute(e,t));return this}setFromPoints(e){this.makeEmpty();for(let t=0,a=e.length;t<a;t++)this.expandByPoint(e[t]);return this}setFromCenterAndSize(e,t){let a=Ea.copy(t).multiplyScalar(.5);return this.min.copy(e).sub(a),this.max.copy(e).add(a),this}setFromObject(e,t=!1){return this.makeEmpty(),this.expandByObject(e,t)}clone(){return new this.constructor().copy(this)}copy(e){return this.min.copy(e.min),this.max.copy(e.max),this}makeEmpty(){return this.min.x=this.min.y=this.min.z=1/0,this.max.x=this.max.y=this.max.z=-1/0,this}isEmpty(){return this.max.x<this.min.x||this.max.y<this.min.y||this.max.z<this.min.z}getCenter(e){return this.isEmpty()?e.set(0,0,0):e.addVectors(this.min,this.max).multiplyScalar(.5)}getSize(e){return this.isEmpty()?e.set(0,0,0):e.subVectors(this.max,this.min)}expandByPoint(e){return this.min.min(e),this.max.max(e),this}expandByVector(e){return this.min.sub(e),this.max.add(e),this}expandByScalar(e){return this.min.addScalar(-e),this.max.addScalar(e),this}expandByObject(e,t=!1){e.updateWorldMatrix(!1,!1);let a=e.geometry;if(a!==void 0){let s=a.getAttribute("position");if(t===!0&&s!==void 0&&e.isInstancedMesh!==!0&&e.isBatchedMesh!==!0)for(let r=0,o=s.count;r<o;r++)e.isMesh===!0?e.getVertexPosition(r,Ea):Ea.fromBufferAttribute(s,r),Ea.applyMatrix4(e.matrixWorld),this.expandByPoint(Ea);else e.boundingBox!==void 0?(e.boundingBox===null&&e.computeBoundingBox(),Gs.copy(e.boundingBox)):(a.boundingBox===null&&a.computeBoundingBox(),Gs.copy(a.boundingBox)),Gs.applyMatrix4(e.matrixWorld),this.union(Gs)}let n=e.children;for(let s=0,r=n.length;s<r;s++)this.expandByObject(n[s],t);return this}containsPoint(e){return e.x>=this.min.x&&e.x<=this.max.x&&e.y>=this.min.y&&e.y<=this.max.y&&e.z>=this.min.z&&e.z<=this.max.z}containsBox(e){return this.min.x<=e.min.x&&e.max.x<=this.max.x&&this.min.y<=e.min.y&&e.max.y<=this.max.y&&this.min.z<=e.min.z&&e.max.z<=this.max.z}getParameter(e,t){return t.set((e.x-this.min.x)/(this.max.x-this.min.x),(e.y-this.min.y)/(this.max.y-this.min.y),(e.z-this.min.z)/(this.max.z-this.min.z))}intersectsBox(e){return e.max.x>=this.min.x&&e.min.x<=this.max.x&&e.max.y>=this.min.y&&e.min.y<=this.max.y&&e.max.z>=this.min.z&&e.min.z<=this.max.z}intersectsSphere(e){return e.isEmpty()?!1:(this.clampPoint(e.center,Ea),Ea.distanceToSquared(e.center)<=e.radius*e.radius)}intersectsPlane(e){let t,a;return e.normal.x>0?(t=e.normal.x*this.min.x,a=e.normal.x*this.max.x):(t=e.normal.x*this.max.x,a=e.normal.x*this.min.x),e.normal.y>0?(t+=e.normal.y*this.min.y,a+=e.normal.y*this.max.y):(t+=e.normal.y*this.max.y,a+=e.normal.y*this.min.y),e.normal.z>0?(t+=e.normal.z*this.min.z,a+=e.normal.z*this.max.z):(t+=e.normal.z*this.max.z,a+=e.normal.z*this.min.z),t<=-e.constant&&a>=-e.constant}intersectsTriangle(e){if(this.isEmpty()||(this.getCenter(Oi),Hs.subVectors(this.max,Oi),ai.subVectors(e.a,Oi),ni.subVectors(e.b,Oi),ii.subVectors(e.c,Oi),!Dc(Wf,ai,ni,ii,Hs)))return!1;fn.subVectors(ni,ai),un.subVectors(ii,ni),kn.subVectors(ai,ii);let t=[0,-fn.z,fn.y,0,-un.z,un.y,0,-kn.z,kn.y,fn.z,0,-fn.x,un.z,0,-un.x,kn.z,0,-kn.x,-fn.y,fn.x,0,-un.y,un.x,0,-kn.y,kn.x,0];return Dc(t,ai,ni,ii,Hs)?(Vs.crossVectors(fn,un),t=[Vs.x,Vs.y,Vs.z],Dc(t,ai,ni,ii,Hs)):!1}clampPoint(e,t){return t.copy(e).clamp(this.min,this.max)}distanceToPoint(e){return this.clampPoint(e,Ea).distanceTo(e)}getBoundingSphere(e){return this.isEmpty()?e.makeEmpty():(this.getCenter(e.center),e.radius=this.getSize(Ea).length()*.5),e}intersect(e){return this.min.max(e.min),this.max.min(e.max),this.isEmpty()&&this.makeEmpty(),this}union(e){return this.min.min(e.min),this.max.max(e.max),this}applyMatrix4(e){return this.isEmpty()?this:(Ya[0].set(this.min.x,this.min.y,this.min.z).applyMatrix4(e),Ya[1].set(this.min.x,this.min.y,this.max.z).applyMatrix4(e),Ya[2].set(this.min.x,this.max.y,this.min.z).applyMatrix4(e),Ya[3].set(this.min.x,this.max.y,this.max.z).applyMatrix4(e),Ya[4].set(this.max.x,this.min.y,this.min.z).applyMatrix4(e),Ya[5].set(this.max.x,this.min.y,this.max.z).applyMatrix4(e),Ya[6].set(this.max.x,this.max.y,this.min.z).applyMatrix4(e),Ya[7].set(this.max.x,this.max.y,this.max.z).applyMatrix4(e),this.setFromPoints(Ya),this)}translate(e){return this.min.add(e),this.max.add(e),this}equals(e){return e.min.equals(this.min)&&e.max.equals(this.max)}toJSON(){return{min:this.min.toArray(),max:this.max.toArray()}}fromJSON(e){return this.min.fromArray(e.min),this.max.fromArray(e.max),this}},Ya=[new z,new z,new z,new z,new z,new z,new z,new z],Ea=new z,Gs=new Oa,ai=new z,ni=new z,ii=new z,fn=new z,un=new z,kn=new z,Oi=new z,Hs=new z,Vs=new z,Pn=new z,Wf=[1,0,0,0,1,0,0,0,1];function Dc(i,e,t,a,n){for(let s=0,r=i.length-3;s<=r;s+=3){Pn.fromArray(i,s);let o=n.x*Math.abs(Pn.x)+n.y*Math.abs(Pn.y)+n.z*Math.abs(Pn.z),c=e.dot(Pn),h=t.dot(Pn),d=a.dot(Pn);if(Math.max(-Math.max(c,h,d),Math.min(c,h,d))>o)return!1}return!0}var Rt=new z,Ws=new oe,qf=0,Mt=class extends Ua{constructor(e,t,a=!1){if(super(),Array.isArray(e))throw new TypeError("THREE.BufferAttribute: array should be a Typed Array.");this.isBufferAttribute=!0,Object.defineProperty(this,"id",{value:qf++}),this.name="",this.array=e,this.itemSize=t,this.count=e!==void 0?e.length/t:0,this.normalized=a,this.usage=ud,this.updateRanges=[],this.gpuType=ha,this.version=0,this._normalizationScale=e!==void 0?Eh(e):void 0}onUploadCallback(){}set needsUpdate(e){e===!0&&this.version++}setUsage(e){return this.usage=e,this}addUpdateRange(e,t){this.updateRanges.push({start:e,count:t})}clearUpdateRanges(){this.updateRanges.length=0}copy(e){return this.name=e.name,this.array=new e.array.constructor(e.array),this.itemSize=e.itemSize,this.count=e.count,this.normalized=e.normalized,this.usage=e.usage,this.gpuType=e.gpuType,this._normalizationScale=e._normalizationScale,this}copyAt(e,t,a){e*=this.itemSize,a*=t.itemSize;for(let n=0,s=this.itemSize;n<s;n++)this.array[e+n]=t.array[a+n];return this}copyArray(e){return this.array.set(e),this}applyMatrix3(e){if(this.itemSize===2)for(let t=0,a=this.count;t<a;t++)Ws.fromBufferAttribute(this,t),Ws.applyMatrix3(e),this.setXY(t,Ws.x,Ws.y);else if(this.itemSize===3)for(let t=0,a=this.count;t<a;t++)Rt.fromBufferAttribute(this,t),Rt.applyMatrix3(e),this.setXYZ(t,Rt.x,Rt.y,Rt.z);return this}applyMatrix4(e){for(let t=0,a=this.count;t<a;t++)Rt.fromBufferAttribute(this,t),Rt.applyMatrix4(e),this.setXYZ(t,Rt.x,Rt.y,Rt.z);return this}applyNormalMatrix(e){for(let t=0,a=this.count;t<a;t++)Rt.fromBufferAttribute(this,t),Rt.applyNormalMatrix(e),this.setXYZ(t,Rt.x,Rt.y,Rt.z);return this}transformDirection(e){for(let t=0,a=this.count;t<a;t++)Rt.fromBufferAttribute(this,t),Rt.transformDirection(e),this.setXYZ(t,Rt.x,Rt.y,Rt.z);return this}set(e,t=0){return this.array.set(e,t),this}getComponent(e,t){let a=this.array[e*this.itemSize+t];return this.normalized&&(a=this._denormalize(a)),a}setComponent(e,t,a){return this.normalized&&(a=this._normalize(a)),this.array[e*this.itemSize+t]=a,this}getX(e){let t=this.array[e*this.itemSize];return this.normalized&&(t=this._denormalize(t)),t}setX(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize]=t,this}getY(e){let t=this.array[e*this.itemSize+1];return this.normalized&&(t=this._denormalize(t)),t}setY(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+1]=t,this}getZ(e){let t=this.array[e*this.itemSize+2];return this.normalized&&(t=this._denormalize(t)),t}setZ(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+2]=t,this}getW(e){let t=this.array[e*this.itemSize+3];return this.normalized&&(t=this._denormalize(t)),t}setW(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+3]=t,this}setXY(e,t,a){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),a=this._normalize(a)),this.array[e+0]=t,this.array[e+1]=a,this}setXYZ(e,t,a,n){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),a=this._normalize(a),n=this._normalize(n)),this.array[e+0]=t,this.array[e+1]=a,this.array[e+2]=n,this}setXYZW(e,t,a,n,s){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),a=this._normalize(a),n=this._normalize(n),s=this._normalize(s)),this.array[e+0]=t,this.array[e+1]=a,this.array[e+2]=n,this.array[e+3]=s,this}onUpload(e){return this.onUploadCallback=e,this}clone(){return new this.constructor(this.array,this.itemSize).copy(this)}toJSON(){let e={itemSize:this.itemSize,type:this.array.constructor.name,array:Array.from(this.array),normalized:this.normalized};return e.name=this.name,e.usage=this.usage,e.gpuType=this.gpuType,e}dispose(){this.dispatchEvent({type:"dispose"})}_denormalize(e){let t=this._normalizationScale;return t!==void 0?Math.max(e/t,-1):Nf(e,this.array)}_normalize(e){let t=this._normalizationScale;return t!==void 0?Math.round(e*t):Ff(e,this.array)}};var Qi=class extends Mt{constructor(e,t,a){super(new Uint16Array(e),t,a)}};var $i=class extends Mt{constructor(e,t,a){super(new Uint32Array(e),t,a)}};var at=class extends Mt{constructor(e,t,a){super(new Float32Array(e),t,a)}},Xf=new Oa,zi=new z,Lc=new z,za=class{constructor(e=new z,t=-1){this.isSphere=!0,this.center=e,this.radius=t}set(e,t){return this.center.copy(e),this.radius=t,this}setFromPoints(e,t){let a=this.center;t!==void 0?a.copy(t):Xf.setFromPoints(e).getCenter(a);let n=0;for(let s=0,r=e.length;s<r;s++)n=Math.max(n,a.distanceToSquared(e[s]));return this.radius=Math.sqrt(n),this}copy(e){return this.center.copy(e.center),this.radius=e.radius,this}isEmpty(){return this.radius<0}makeEmpty(){return this.center.set(0,0,0),this.radius=-1,this}containsPoint(e){return this.radius>=0&&e.distanceToSquared(this.center)<=this.radius*this.radius}distanceToPoint(e){return e.distanceTo(this.center)-this.radius}intersectsSphere(e){if(this.isEmpty()||e.isEmpty())return!1;let t=this.radius+e.radius;return e.center.distanceToSquared(this.center)<=t*t}intersectsBox(e){return e.intersectsSphere(this)}intersectsPlane(e){return Math.abs(e.distanceToPoint(this.center))<=this.radius}clampPoint(e,t){let a=this.center.distanceToSquared(e);return t.copy(e),a>this.radius*this.radius&&(t.sub(this.center).normalize(),t.multiplyScalar(this.radius).add(this.center)),t}getBoundingBox(e){return this.isEmpty()?(e.makeEmpty(),e):(e.set(this.center,this.center),e.expandByScalar(this.radius),e)}applyMatrix4(e){return this.center.applyMatrix4(e),this.radius=this.radius*e.getMaxScaleOnAxis(),this}translate(e){return this.center.add(e),this}expandByPoint(e){if(this.isEmpty())return this.center.copy(e),this.radius=0,this;zi.subVectors(e,this.center);let t=zi.lengthSq();if(t>this.radius*this.radius){let a=Math.sqrt(t),n=(a-this.radius)*.5;this.center.addScaledVector(zi,n/a),this.radius+=n}return this}union(e){return e.isEmpty()?this:this.isEmpty()?(this.copy(e),this):(this.center.equals(e.center)===!0?this.radius=Math.max(this.radius,e.radius):(Lc.subVectors(e.center,this.center).setLength(e.radius),this.expandByPoint(zi.copy(e.center).add(Lc)),this.expandByPoint(zi.copy(e.center).sub(Lc))),this)}equals(e){return e.center.equals(this.center)&&e.radius===this.radius}clone(){return new this.constructor().copy(this)}toJSON(){return{radius:this.radius,center:this.center.toArray()}}fromJSON(e){return this.radius=e.radius,this.center.fromArray(e.center),this}},Jf=0,ba=new dt,Uc=new Nt,si=new z,ia=new Oa,Bi=new Oa,Na=new z,qs=new z,Xs=new z,It=class i extends Ua{constructor(){super(),this.isBufferGeometry=!0,Object.defineProperty(this,"id",{value:Jf++}),this.uuid=Ii(),this.name="",this.type="BufferGeometry",this.index=null,this.indirect=null,this.indirectOffset=0,this.attributes={},this.morphAttributes={},this.morphTargetsRelative=!1,this.groups=[],this.boundingBox=null,this.boundingSphere=null,this.drawRange={start:0,count:1/0},this.userData={},this._transformed=!1}getIndex(){return this.index}setIndex(e){return Array.isArray(e)?this.index=new(If(e)?$i:Qi)(e,1):this.index=e,this}setIndirect(e,t=0){return this.indirect=e,this.indirectOffset=t,this}getIndirect(){return this.indirect}getAttribute(e){return this.attributes[e]}setAttribute(e,t){return this.attributes[e]=t,this}deleteAttribute(e){return delete this.attributes[e],this}hasAttribute(e){return this.attributes[e]!==void 0}addGroup(e,t,a=0){this.groups.push({start:e,count:t,materialIndex:a})}clearGroups(){this.groups=[]}setDrawRange(e,t){this.drawRange.start=e,this.drawRange.count=t}applyMatrix4(e){let t=this.attributes.position;t!==void 0&&(t.applyMatrix4(e),t.needsUpdate=!0);let a=this.attributes.normal;if(a!==void 0){let s=new We().getNormalMatrix(e);a.applyNormalMatrix(s),a.needsUpdate=!0}let n=this.attributes.tangent;return n!==void 0&&(n.transformDirection(e),n.needsUpdate=!0),this.boundingBox!==null&&this.computeBoundingBox(),this.boundingSphere!==null&&this.computeBoundingSphere(),this._transformed=!0,this}applyQuaternion(e){return ba.makeRotationFromQuaternion(e),this.applyMatrix4(ba),this}rotateX(e){return ba.makeRotationX(e),this.applyMatrix4(ba),this}rotateY(e){return ba.makeRotationY(e),this.applyMatrix4(ba),this}rotateZ(e){return ba.makeRotationZ(e),this.applyMatrix4(ba),this}translate(e,t,a){return ba.makeTranslation(e,t,a),this.applyMatrix4(ba),this}scale(e,t,a){return ba.makeScale(e,t,a),this.applyMatrix4(ba),this}lookAt(e){return Uc.lookAt(e),Uc.updateMatrix(),this.applyMatrix4(Uc.matrix),this}center(){return this.computeBoundingBox(),this.boundingBox.getCenter(si).negate(),this.translate(si.x,si.y,si.z),this}setFromPoints(e){let t=this.getAttribute("position");if(t===void 0){let a=[];for(let n=0,s=e.length;n<s;n++){let r=e[n];a.push(r.x,r.y,r.z||0)}this.setAttribute("position",new at(a,3))}else{let a=Math.min(e.length,t.count);for(let n=0;n<a;n++){let s=e[n];t.setXYZ(n,s.x,s.y,s.z||0)}e.length>t.count&&je("BufferGeometry: Buffer size too small for points data. Use .dispose() and create a new geometry."),t.needsUpdate=!0}return this}computeBoundingBox(){this.boundingBox===null&&(this.boundingBox=new Oa);let e=this.attributes.position,t=this.morphAttributes.position;if(e&&e.isGLBufferAttribute){ze("BufferGeometry.computeBoundingBox(): GLBufferAttribute requires a manual bounding box.",this),this.boundingBox.set(new z(-1/0,-1/0,-1/0),new z(1/0,1/0,1/0));return}if(e!==void 0){if(this.boundingBox.setFromBufferAttribute(e),t)for(let a=0,n=t.length;a<n;a++){let s=t[a];ia.setFromBufferAttribute(s),this.morphTargetsRelative?(qs.addVectors(this.boundingBox.min,ia.min),Xs.addVectors(this.boundingBox.max,ia.max),this.boundingBox.expandByPoint(qs),this.boundingBox.expandByPoint(Xs)):(this.boundingBox.expandByPoint(ia.min),this.boundingBox.expandByPoint(ia.max))}}else this.boundingBox.makeEmpty();(isNaN(this.boundingBox.min.x)||isNaN(this.boundingBox.min.y)||isNaN(this.boundingBox.min.z))&&ze('BufferGeometry.computeBoundingBox(): Computed min/max have NaN values. The "position" attribute is likely to have NaN values.',this)}computeBoundingSphere(){this.boundingSphere===null&&(this.boundingSphere=new za);let e=this.attributes.position,t=this.morphAttributes.position;if(e&&e.isGLBufferAttribute){ze("BufferGeometry.computeBoundingSphere(): GLBufferAttribute requires a manual bounding sphere.",this),this.boundingSphere.set(new z,1/0);return}if(e){let a=this.boundingSphere.center;if(ia.setFromBufferAttribute(e),t)for(let s=0,r=t.length;s<r;s++){let o=t[s];Bi.setFromBufferAttribute(o),this.morphTargetsRelative?(qs.addVectors(ia.min,Bi.min),Xs.addVectors(ia.max,Bi.max),ia.expandByPoint(qs),ia.expandByPoint(Xs)):(ia.expandByPoint(Bi.min),ia.expandByPoint(Bi.max))}ia.getCenter(a);let n=0;for(let s=0,r=e.count;s<r;s++)Na.fromBufferAttribute(e,s),n=Math.max(n,a.distanceToSquared(Na));if(t)for(let s=0,r=t.length;s<r;s++){let o=t[s],c=this.morphTargetsRelative;for(let h=0,d=o.count;h<d;h++)Na.fromBufferAttribute(o,h),c&&(si.fromBufferAttribute(e,h),Na.add(si)),n=Math.max(n,a.distanceToSquared(Na))}this.boundingSphere.radius=Math.sqrt(n),isNaN(this.boundingSphere.radius)&&ze('BufferGeometry.computeBoundingSphere(): Computed radius is NaN. The "position" attribute is likely to have NaN values.',this)}}computeTangents(){let e=this.index,t=this.attributes;if(e===null||t.position===void 0||t.normal===void 0||t.uv===void 0){ze("BufferGeometry: .computeTangents() failed. Missing required attributes (index, position, normal or uv)");return}let a=t.position,n=t.normal,s=t.uv,r=this.getAttribute("tangent");(r===void 0||r.count!==a.count)&&(r=new Mt(new Float32Array(4*a.count),4),this.setAttribute("tangent",r));let o=[],c=[],h=new Uint8Array(a.count);for(let R=0;R<a.count;R++)o[R]=new z,c[R]=new z;let d=new z,p=new z,u=new z,l=new oe,b=new oe,g=new oe,f=new z,m=new z;function M(R,T,I){h[R]=h[T]=h[I]=1,d.fromBufferAttribute(a,R),p.fromBufferAttribute(a,T),u.fromBufferAttribute(a,I),l.fromBufferAttribute(s,R),b.fromBufferAttribute(s,T),g.fromBufferAttribute(s,I),p.sub(d),u.sub(d),b.sub(l),g.sub(l);let D=1/(b.x*g.y-g.x*b.y);isFinite(D)&&(f.copy(p).multiplyScalar(g.y).addScaledVector(u,-b.y).multiplyScalar(D),m.copy(u).multiplyScalar(b.x).addScaledVector(p,-g.x).multiplyScalar(D),o[R].add(f),o[T].add(f),o[I].add(f),c[R].add(m),c[T].add(m),c[I].add(m))}let w=this.groups;w.length===0&&(w=[{start:0,count:e.count}]);for(let R=0,T=w.length;R<T;++R){let I=w[R],D=I.start,P=I.count;for(let L=D,B=Math.min(e.count,D+P);L<B;L+=3)M(e.getX(L+0),e.getX(L+1),e.getX(L+2))}let x=new z,y=new z,_=new z,v=new z;function S(R){_.fromBufferAttribute(n,R),v.copy(_);let T=o[R];x.copy(T),x.sub(_.multiplyScalar(_.dot(T))).normalize(),x.lengthSq()===0&&(Math.abs(v.x)<.9?x.set(1,0,0):x.set(0,1,0),x.crossVectors(v,x).normalize()),y.crossVectors(v,T);let D=y.dot(c[R])<0?-1:1;r.setXYZW(R,x.x,x.y,x.z,D)}for(let R=0,T=a.count;R<T;++R)h[R]&&S(R);this._transformed=!0}computeVertexNormals(){let e=this.index,t=this.getAttribute("position");if(t!==void 0){let a=this.getAttribute("normal");if(a===void 0||a.count!==t.count)a=new Mt(new Float32Array(t.count*3),3),this.setAttribute("normal",a);else for(let u=0,l=a.count;u<l;u++)a.setXYZ(u,0,0,0);let n=new z,s=new z,r=new z,o=new z,c=new z,h=new z,d=new z,p=new z;if(e)for(let u=0,l=e.count;u<l;u+=3){let b=e.getX(u+0),g=e.getX(u+1),f=e.getX(u+2);n.fromBufferAttribute(t,b),s.fromBufferAttribute(t,g),r.fromBufferAttribute(t,f),d.subVectors(r,s),p.subVectors(n,s),d.cross(p),o.fromBufferAttribute(a,b),c.fromBufferAttribute(a,g),h.fromBufferAttribute(a,f),o.add(d),c.add(d),h.add(d),a.setXYZ(b,o.x,o.y,o.z),a.setXYZ(g,c.x,c.y,c.z),a.setXYZ(f,h.x,h.y,h.z)}else for(let u=0,l=t.count;u<l;u+=3)n.fromBufferAttribute(t,u+0),s.fromBufferAttribute(t,u+1),r.fromBufferAttribute(t,u+2),d.subVectors(r,s),p.subVectors(n,s),d.cross(p),a.setXYZ(u+0,d.x,d.y,d.z),a.setXYZ(u+1,d.x,d.y,d.z),a.setXYZ(u+2,d.x,d.y,d.z);this.normalizeNormals(),a.needsUpdate=!0}}normalizeNormals(){let e=this.attributes.normal;for(let t=0,a=e.count;t<a;t++)Na.fromBufferAttribute(e,t),Na.normalize(),e.setXYZ(t,Na.x,Na.y,Na.z)}toNonIndexed(){function e(o,c){let h=o.array,d=o.itemSize,p=o.normalized,u=new h.constructor(c.length*d),l=0,b=0;for(let g=0,f=c.length;g<f;g++){o.isInterleavedBufferAttribute?l=c[g]*o.data.stride+o.offset:l=c[g]*d;for(let m=0;m<d;m++)u[b++]=h[l++]}return new Mt(u,d,p)}if(this.index===null)return je("BufferGeometry.toNonIndexed(): BufferGeometry is already non-indexed."),this;let t=new i,a=this.index.array,n=this.attributes;for(let o in n){let c=n[o],h=e(c,a);t.setAttribute(o,h)}let s=this.morphAttributes;for(let o in s){let c=[],h=s[o];for(let d=0,p=h.length;d<p;d++){let u=h[d],l=e(u,a);c.push(l)}t.morphAttributes[o]=c}t.morphTargetsRelative=this.morphTargetsRelative;let r=this.groups;for(let o=0,c=r.length;o<c;o++){let h=r[o];t.addGroup(h.start,h.count,h.materialIndex)}return t}toJSON(){let e={metadata:{version:4.7,type:"BufferGeometry",generator:"BufferGeometry.toJSON"}};if(e.uuid=this.uuid,e.type=this.parameters!==void 0&&this._transformed===!0?"BufferGeometry":this.type,e.name=this.name,Object.keys(this.userData).length>0&&(e.userData=this.userData),this.parameters!==void 0&&this._transformed!==!0){let c=this.parameters;for(let h in c)c[h]!==void 0&&(e[h]=c[h]);return e}e.data={attributes:{}};let t=this.index;t!==null&&(e.data.index={type:t.array.constructor.name,array:Array.prototype.slice.call(t.array)});let a=this.attributes;for(let c in a){let h=a[c];e.data.attributes[c]=h.toJSON(e.data)}let n={},s=!1;for(let c in this.morphAttributes){let h=this.morphAttributes[c],d=[];for(let p=0,u=h.length;p<u;p++){let l=h[p];d.push(l.toJSON(e.data))}d.length>0&&(n[c]=d,s=!0)}s&&(e.data.morphAttributes=n,e.data.morphTargetsRelative=this.morphTargetsRelative);let r=this.groups;r.length>0&&(e.data.groups=JSON.parse(JSON.stringify(r)));let o=this.boundingSphere;return o!==null&&(e.data.boundingSphere=o.toJSON()),e}clone(){return new this.constructor().copy(this)}copy(e){this.index=null,this.attributes={},this.morphAttributes={},this.groups=[],this.boundingBox=null,this.boundingSphere=null;let t={};this.name=e.name;let a=e.index;a!==null&&this.setIndex(a.clone());let n=e.attributes;for(let h in n){let d=n[h];this.setAttribute(h,d.clone(t))}let s=e.morphAttributes;for(let h in s){let d=[],p=s[h];for(let u=0,l=p.length;u<l;u++)d.push(p[u].clone(t));this.morphAttributes[h]=d}this.morphTargetsRelative=e.morphTargetsRelative;let r=e.groups;for(let h=0,d=r.length;h<d;h++){let p=r[h];this.addGroup(p.start,p.count,p.materialIndex)}let o=e.boundingBox;o!==null&&(this.boundingBox=o.clone());let c=e.boundingSphere;return c!==null&&(this.boundingSphere=c.clone()),this.drawRange.start=e.drawRange.start,this.drawRange.count=e.drawRange.count,this.userData=e.userData,this._transformed=e._transformed,this}dispose(){this.dispatchEvent({type:"dispose"})}};var Oc=new z,Kf=new z,Yf=new We,Ta=class{constructor(e=new z(1,0,0),t=0){this.isPlane=!0,this.normal=e,this.constant=t}set(e,t){return this.normal.copy(e),this.constant=t,this}setComponents(e,t,a,n){return this.normal.set(e,t,a),this.constant=n,this}setFromNormalAndCoplanarPoint(e,t){return this.normal.copy(e),this.constant=-t.dot(this.normal),this}setFromCoplanarPoints(e,t,a){let n=Oc.subVectors(a,t).cross(Kf.subVectors(e,t)).normalize();return this.setFromNormalAndCoplanarPoint(n,e),this}copy(e){return this.normal.copy(e.normal),this.constant=e.constant,this}normalize(){let e=1/this.normal.length();return this.normal.multiplyScalar(e),this.constant*=e,this}negate(){return this.constant*=-1,this.normal.negate(),this}distanceToPoint(e){return this.normal.dot(e)+this.constant}distanceToSphere(e){return this.distanceToPoint(e.center)-e.radius}projectPoint(e,t){return t.copy(e).addScaledVector(this.normal,-this.distanceToPoint(e))}intersectLine(e,t,a=!0){let n=e.delta(Oc),s=this.normal.dot(n);if(s===0)return this.distanceToPoint(e.start)===0?t.copy(e.start):null;let r=-(e.start.dot(this.normal)+this.constant)/s;return a===!0&&(r<0||r>1)?null:t.copy(e.start).addScaledVector(n,r)}intersectsLine(e){let t=this.distanceToPoint(e.start),a=this.distanceToPoint(e.end);return t<0&&a>0||a<0&&t>0}intersectsBox(e){return e.intersectsPlane(this)}intersectsSphere(e){return e.intersectsPlane(this)}coplanarPoint(e){return e.copy(this.normal).multiplyScalar(-this.constant)}applyMatrix4(e,t){let a=t||Yf.getNormalMatrix(e),n=this.coplanarPoint(Oc).applyMatrix4(e),s=this.normal.applyMatrix3(a).normalize();return this.constant=-n.dot(s),this}translate(e){return this.constant-=e.dot(this.normal),this}equals(e){return e.normal.equals(this.normal)&&e.constant===this.constant}clone(){return new this.constructor().copy(this)}toJSON(){return{normal:this.normal.toArray(),constant:this.constant}}fromJSON(e){return this.normal.fromArray(e.normal),this.constant=e.constant,this}},Zf=0,pn=class extends Ua{constructor(){super(),this.isMaterial=!0,Object.defineProperty(this,"id",{value:Zf++}),this.uuid=Ii(),this.name="",this.type="Material",this.blending=Ai,this.side=yn,this.vertexColors=!1,this.opacity=1,this.transparent=!1,this.alphaHash=!1,this.blendSrc=rh,this.blendDst=Ei,this.blendEquation=ja,this.blendSrcAlpha=null,this.blendDstAlpha=null,this.blendEquationAlpha=null,this.blendColor=new Ge(0,0,0),this.blendAlpha=0,this.depthFunc=di,this.depthTest=!0,this.depthWrite=!0,this.stencilWriteMask=255,this.stencilFunc=od,this.stencilRef=0,this.stencilFuncMask=255,this.stencilFail=pr,this.stencilZFail=pr,this.stencilZPass=pr,this.stencilWrite=!1,this.clippingPlanes=null,this.clipIntersection=!1,this.clipShadows=!1,this.shadowSide=null,this.colorWrite=!0,this.precision=null,this.polygonOffset=!1,this.polygonOffsetFactor=0,this.polygonOffsetUnits=0,this.dithering=!1,this.alphaToCoverage=!1,this.premultipliedAlpha=!1,this.forceSinglePass=!1,this.allowOverride=!0,this.visible=!0,this.toneMapped=!0,this.userData={},this.version=0,this._alphaTest=0}get alphaTest(){return this._alphaTest}set alphaTest(e){this._alphaTest>0!=e>0&&this.version++,this._alphaTest=e}onBeforeRender(){}onBeforeCompile(){}customProgramCacheKey(){return this.onBeforeCompile.toString()}setValues(e){if(e!==void 0)for(let t in e){let a=e[t];if(a===void 0){je(`Material: parameter '${t}' has value of undefined.`);continue}let n=this[t];if(n===void 0){je(`Material: '${t}' is not a property of THREE.${this.type}.`);continue}n&&n.isColor?n.set(a):n&&n.isVector2&&a&&a.isVector2||n&&n.isEuler&&a&&a.isEuler||n&&n.isVector3&&a&&a.isVector3?n.copy(a):this[t]=a}}toJSON(e){let t=e===void 0||typeof e=="string";t&&(e={textures:{},images:{}});let a={metadata:{version:4.7,type:"Material",generator:"Material.toJSON"}};a.uuid=this.uuid,a.type=this.type,a.blending=this.blending,a.side=this.side,a.shadowSide=this.shadowSide,a.vertexColors=this.vertexColors,a.opacity=this.opacity,a.transparent=this.transparent,a.blendSrc=this.blendSrc,a.blendDst=this.blendDst,a.blendEquation=this.blendEquation,a.blendSrcAlpha=this.blendSrcAlpha,a.blendDstAlpha=this.blendDstAlpha,a.blendEquationAlpha=this.blendEquationAlpha,a.blendColor=this.blendColor.getHex(),a.blendAlpha=this.blendAlpha,a.depthFunc=this.depthFunc,a.depthTest=this.depthTest,a.depthWrite=this.depthWrite,a.colorWrite=this.colorWrite,a.clipIntersection=this.clipIntersection,a.clipShadows=this.clipShadows,a.stencilWriteMask=this.stencilWriteMask,a.stencilFunc=this.stencilFunc,a.stencilRef=this.stencilRef,a.stencilFuncMask=this.stencilFuncMask,a.stencilFail=this.stencilFail,a.stencilZFail=this.stencilZFail,a.stencilZPass=this.stencilZPass,a.stencilWrite=this.stencilWrite,a.polygonOffset=this.polygonOffset,a.polygonOffsetFactor=this.polygonOffsetFactor,a.polygonOffsetUnits=this.polygonOffsetUnits,a.dithering=this.dithering,a.alphaTest=this.alphaTest,a.alphaHash=this.alphaHash,a.alphaToCoverage=this.alphaToCoverage,a.premultipliedAlpha=this.premultipliedAlpha,a.forceSinglePass=this.forceSinglePass,a.allowOverride=this.allowOverride,a.visible=this.visible,a.toneMapped=this.toneMapped,a.name=this.name,this.color&&this.color.isColor&&(a.color=this.color.getHex()),this.roughness!==void 0&&(a.roughness=this.roughness),this.metalness!==void 0&&(a.metalness=this.metalness),this.sheen!==void 0&&(a.sheen=this.sheen),this.sheenColor&&this.sheenColor.isColor&&(a.sheenColor=this.sheenColor.getHex()),this.sheenRoughness!==void 0&&(a.sheenRoughness=this.sheenRoughness),this.emissive&&this.emissive.isColor&&(a.emissive=this.emissive.getHex()),this.emissiveIntensity!==void 0&&(a.emissiveIntensity=this.emissiveIntensity),this.specular&&this.specular.isColor&&(a.specular=this.specular.getHex()),this.specularIntensity!==void 0&&(a.specularIntensity=this.specularIntensity),this.specularColor&&this.specularColor.isColor&&(a.specularColor=this.specularColor.getHex()),this.shininess!==void 0&&(a.shininess=this.shininess),this.clearcoat!==void 0&&(a.clearcoat=this.clearcoat),this.clearcoatRoughness!==void 0&&(a.clearcoatRoughness=this.clearcoatRoughness),this.diffuseRoughness!==void 0&&(a.diffuseRoughness=this.diffuseRoughness),this.diffuseRoughnessMap&&this.diffuseRoughnessMap.isTexture&&(a.diffuseRoughnessMap=this.diffuseRoughnessMap.toJSON(e).uuid),this.clearcoatMap&&this.clearcoatMap.isTexture&&(a.clearcoatMap=this.clearcoatMap.toJSON(e).uuid),this.clearcoatRoughnessMap&&this.clearcoatRoughnessMap.isTexture&&(a.clearcoatRoughnessMap=this.clearcoatRoughnessMap.toJSON(e).uuid),this.clearcoatNormalMap&&this.clearcoatNormalMap.isTexture&&(a.clearcoatNormalMap=this.clearcoatNormalMap.toJSON(e).uuid,a.clearcoatNormalScale=this.clearcoatNormalScale.toArray()),this.sheenColorMap&&this.sheenColorMap.isTexture&&(a.sheenColorMap=this.sheenColorMap.toJSON(e).uuid),this.sheenRoughnessMap&&this.sheenRoughnessMap.isTexture&&(a.sheenRoughnessMap=this.sheenRoughnessMap.toJSON(e).uuid),this.dispersion!==void 0&&(a.dispersion=this.dispersion),this.retroreflectivity!==void 0&&(a.retroreflectivity=this.retroreflectivity),this.iridescence!==void 0&&(a.iridescence=this.iridescence),this.iridescenceIOR!==void 0&&(a.iridescenceIOR=this.iridescenceIOR),this.iridescenceThicknessMinimum!==void 0&&(a.iridescenceThicknessMinimum=this.iridescenceThicknessMinimum),this.iridescenceThicknessMaximum!==void 0&&(a.iridescenceThicknessMaximum=this.iridescenceThicknessMaximum),this.iridescenceMap&&this.iridescenceMap.isTexture&&(a.iridescenceMap=this.iridescenceMap.toJSON(e).uuid),this.iridescenceThicknessMap&&this.iridescenceThicknessMap.isTexture&&(a.iridescenceThicknessMap=this.iridescenceThicknessMap.toJSON(e).uuid),this.anisotropy!==void 0&&(a.anisotropy=this.anisotropy),this.anisotropyRotation!==void 0&&(a.anisotropyRotation=this.anisotropyRotation),this.anisotropyMap&&this.anisotropyMap.isTexture&&(a.anisotropyMap=this.anisotropyMap.toJSON(e).uuid),this.map&&this.map.isTexture&&(a.map=this.map.toJSON(e).uuid),this.matcap&&this.matcap.isTexture&&(a.matcap=this.matcap.toJSON(e).uuid),this.alphaMap&&this.alphaMap.isTexture&&(a.alphaMap=this.alphaMap.toJSON(e).uuid),this.lightMap&&this.lightMap.isTexture&&(a.lightMap=this.lightMap.toJSON(e).uuid,a.lightMapIntensity=this.lightMapIntensity),this.aoMap&&this.aoMap.isTexture&&(a.aoMap=this.aoMap.toJSON(e).uuid,a.aoMapIntensity=this.aoMapIntensity),this.bumpMap&&this.bumpMap.isTexture&&(a.bumpMap=this.bumpMap.toJSON(e).uuid,a.bumpScale=this.bumpScale),this.normalMap&&this.normalMap.isTexture&&(a.normalMap=this.normalMap.toJSON(e).uuid,a.normalMapType=this.normalMapType,a.normalScale=this.normalScale.toArray()),this.displacementMap&&this.displacementMap.isTexture&&(a.displacementMap=this.displacementMap.toJSON(e).uuid,a.displacementScale=this.displacementScale,a.displacementBias=this.displacementBias),this.roughnessMap&&this.roughnessMap.isTexture&&(a.roughnessMap=this.roughnessMap.toJSON(e).uuid),this.metalnessMap&&this.metalnessMap.isTexture&&(a.metalnessMap=this.metalnessMap.toJSON(e).uuid),this.emissiveMap&&this.emissiveMap.isTexture&&(a.emissiveMap=this.emissiveMap.toJSON(e).uuid),this.specularMap&&this.specularMap.isTexture&&(a.specularMap=this.specularMap.toJSON(e).uuid),this.specularIntensityMap&&this.specularIntensityMap.isTexture&&(a.specularIntensityMap=this.specularIntensityMap.toJSON(e).uuid),this.specularColorMap&&this.specularColorMap.isTexture&&(a.specularColorMap=this.specularColorMap.toJSON(e).uuid),this.envMap&&this.envMap.isTexture&&(a.envMap=this.envMap.toJSON(e).uuid,this.combine!==void 0&&(a.combine=this.combine)),this.envMapRotation!==void 0&&(a.envMapRotation=this.envMapRotation.toArray()),this.envMapIntensity!==void 0&&(a.envMapIntensity=this.envMapIntensity),this.reflectivity!==void 0&&(a.reflectivity=this.reflectivity),this.refractionRatio!==void 0&&(a.refractionRatio=this.refractionRatio),this.gradientMap&&this.gradientMap.isTexture&&(a.gradientMap=this.gradientMap.toJSON(e).uuid),this.transmission!==void 0&&(a.transmission=this.transmission),this.transmissionMap&&this.transmissionMap.isTexture&&(a.transmissionMap=this.transmissionMap.toJSON(e).uuid),this.thickness!==void 0&&(a.thickness=this.thickness),this.thicknessMap&&this.thicknessMap.isTexture&&(a.thicknessMap=this.thicknessMap.toJSON(e).uuid),this.attenuationDistance!==void 0&&(a.attenuationDistance=this.attenuationDistance),this.attenuationColor!==void 0&&(a.attenuationColor=this.attenuationColor.getHex()),this.size!==void 0&&(a.size=this.size),this.sizeAttenuation!==void 0&&(a.sizeAttenuation=this.sizeAttenuation),Array.isArray(this.clippingPlanes)&&this.clippingPlanes.length>0&&(a.clippingPlanes=this.clippingPlanes.map(s=>s.toJSON())),this.rotation!==void 0&&(a.rotation=this.rotation),this.depthPacking!==void 0&&(a.depthPacking=this.depthPacking),this.linewidth!==void 0&&(a.linewidth=this.linewidth),this.linecap!==void 0&&(a.linecap=this.linecap),this.linejoin!==void 0&&(a.linejoin=this.linejoin),this.dashSize!==void 0&&(a.dashSize=this.dashSize),this.gapSize!==void 0&&(a.gapSize=this.gapSize),this.scale!==void 0&&(a.scale=this.scale),this.wireframe!==void 0&&(a.wireframe=this.wireframe),this.wireframeLinewidth!==void 0&&(a.wireframeLinewidth=this.wireframeLinewidth),this.wireframeLinecap!==void 0&&(a.wireframeLinecap=this.wireframeLinecap),this.wireframeLinejoin!==void 0&&(a.wireframeLinejoin=this.wireframeLinejoin),this.flatShading!==void 0&&(a.flatShading=this.flatShading),this.fog!==void 0&&(a.fog=this.fog),Object.keys(this.userData).length>0&&(a.userData=this.userData);function n(s){let r=[];for(let o in s){let c=s[o];delete c.metadata,r.push(c)}return r}if(t){let s=n(e.textures),r=n(e.images);s.length>0&&(a.textures=s),r.length>0&&(a.images=r)}return a}fromJSON(e,t){if(e.uuid!==void 0&&(this.uuid=e.uuid),e.name!==void 0&&(this.name=e.name),e.color!==void 0&&this.color!==void 0&&this.color.setHex(e.color),e.roughness!==void 0&&(this.roughness=e.roughness),e.metalness!==void 0&&(this.metalness=e.metalness),e.sheen!==void 0&&(this.sheen=e.sheen),e.sheenColor!==void 0&&(this.sheenColor=new Ge().setHex(e.sheenColor)),e.sheenRoughness!==void 0&&(this.sheenRoughness=e.sheenRoughness),e.emissive!==void 0&&this.emissive!==void 0&&this.emissive.setHex(e.emissive),e.specular!==void 0&&this.specular!==void 0&&this.specular.setHex(e.specular),e.specularIntensity!==void 0&&(this.specularIntensity=e.specularIntensity),e.specularColor!==void 0&&this.specularColor!==void 0&&this.specularColor.setHex(e.specularColor),e.shininess!==void 0&&(this.shininess=e.shininess),e.clearcoat!==void 0&&(this.clearcoat=e.clearcoat),e.clearcoatRoughness!==void 0&&(this.clearcoatRoughness=e.clearcoatRoughness),e.diffuseRoughness!==void 0&&(this.diffuseRoughness=e.diffuseRoughness),e.dispersion!==void 0&&(this.dispersion=e.dispersion),e.retroreflectivity!==void 0&&(this.retroreflectivity=e.retroreflectivity),e.iridescence!==void 0&&(this.iridescence=e.iridescence),e.iridescenceIOR!==void 0&&(this.iridescenceIOR=e.iridescenceIOR),e.iridescenceThicknessMinimum!==void 0&&(this.iridescenceThicknessMinimum=e.iridescenceThicknessMinimum),e.iridescenceThicknessMaximum!==void 0&&(this.iridescenceThicknessMaximum=e.iridescenceThicknessMaximum),e.iridescenceThicknessRange!==void 0&&(this.iridescenceThicknessMinimum=e.iridescenceThicknessRange[0],this.iridescenceThicknessMaximum=e.iridescenceThicknessRange[1]),e.transmission!==void 0&&(this.transmission=e.transmission),e.thickness!==void 0&&(this.thickness=e.thickness),e.attenuationDistance!==void 0&&(this.attenuationDistance=e.attenuationDistance===null?1/0:e.attenuationDistance),e.attenuationColor!==void 0&&this.attenuationColor!==void 0&&this.attenuationColor.setHex(e.attenuationColor),e.anisotropy!==void 0&&(this.anisotropy=e.anisotropy),e.anisotropyRotation!==void 0&&(this.anisotropyRotation=e.anisotropyRotation),e.fog!==void 0&&(this.fog=e.fog),e.flatShading!==void 0&&(this.flatShading=e.flatShading),e.blending!==void 0&&(this.blending=e.blending),e.combine!==void 0&&(this.combine=e.combine),e.side!==void 0&&(this.side=e.side),e.shadowSide!==void 0&&(this.shadowSide=e.shadowSide),e.opacity!==void 0&&(this.opacity=e.opacity),e.transparent!==void 0&&(this.transparent=e.transparent),e.alphaTest!==void 0&&(this.alphaTest=e.alphaTest),e.alphaHash!==void 0&&(this.alphaHash=e.alphaHash),e.depthFunc!==void 0&&(this.depthFunc=e.depthFunc),e.depthTest!==void 0&&(this.depthTest=e.depthTest),e.depthWrite!==void 0&&(this.depthWrite=e.depthWrite),e.colorWrite!==void 0&&(this.colorWrite=e.colorWrite),e.clippingPlanes!==void 0&&(this.clippingPlanes=e.clippingPlanes.map(a=>new Ta().fromJSON(a))),e.clipIntersection!==void 0&&(this.clipIntersection=e.clipIntersection),e.clipShadows!==void 0&&(this.clipShadows=e.clipShadows),e.depthPacking!==void 0&&(this.depthPacking=e.depthPacking),e.blendSrc!==void 0&&(this.blendSrc=e.blendSrc),e.blendDst!==void 0&&(this.blendDst=e.blendDst),e.blendEquation!==void 0&&(this.blendEquation=e.blendEquation),e.blendSrcAlpha!==void 0&&(this.blendSrcAlpha=e.blendSrcAlpha),e.blendDstAlpha!==void 0&&(this.blendDstAlpha=e.blendDstAlpha),e.blendEquationAlpha!==void 0&&(this.blendEquationAlpha=e.blendEquationAlpha),e.blendColor!==void 0&&this.blendColor!==void 0&&this.blendColor.setHex(e.blendColor),e.blendAlpha!==void 0&&(this.blendAlpha=e.blendAlpha),e.stencilWriteMask!==void 0&&(this.stencilWriteMask=e.stencilWriteMask),e.stencilFunc!==void 0&&(this.stencilFunc=e.stencilFunc),e.stencilRef!==void 0&&(this.stencilRef=e.stencilRef),e.stencilFuncMask!==void 0&&(this.stencilFuncMask=e.stencilFuncMask),e.stencilFail!==void 0&&(this.stencilFail=e.stencilFail),e.stencilZFail!==void 0&&(this.stencilZFail=e.stencilZFail),e.stencilZPass!==void 0&&(this.stencilZPass=e.stencilZPass),e.stencilWrite!==void 0&&(this.stencilWrite=e.stencilWrite),e.wireframe!==void 0&&(this.wireframe=e.wireframe),e.wireframeLinewidth!==void 0&&(this.wireframeLinewidth=e.wireframeLinewidth),e.wireframeLinecap!==void 0&&(this.wireframeLinecap=e.wireframeLinecap),e.wireframeLinejoin!==void 0&&(this.wireframeLinejoin=e.wireframeLinejoin),e.rotation!==void 0&&(this.rotation=e.rotation),e.linewidth!==void 0&&(this.linewidth=e.linewidth),e.linecap!==void 0&&(this.linecap=e.linecap),e.linejoin!==void 0&&(this.linejoin=e.linejoin),e.dashSize!==void 0&&(this.dashSize=e.dashSize),e.gapSize!==void 0&&(this.gapSize=e.gapSize),e.scale!==void 0&&(this.scale=e.scale),e.polygonOffset!==void 0&&(this.polygonOffset=e.polygonOffset),e.polygonOffsetFactor!==void 0&&(this.polygonOffsetFactor=e.polygonOffsetFactor),e.polygonOffsetUnits!==void 0&&(this.polygonOffsetUnits=e.polygonOffsetUnits),e.dithering!==void 0&&(this.dithering=e.dithering),e.alphaToCoverage!==void 0&&(this.alphaToCoverage=e.alphaToCoverage),e.premultipliedAlpha!==void 0&&(this.premultipliedAlpha=e.premultipliedAlpha),e.forceSinglePass!==void 0&&(this.forceSinglePass=e.forceSinglePass),e.allowOverride!==void 0&&(this.allowOverride=e.allowOverride),e.visible!==void 0&&(this.visible=e.visible),e.toneMapped!==void 0&&(this.toneMapped=e.toneMapped),e.userData!==void 0&&(this.userData=e.userData),e.vertexColors!==void 0&&(typeof e.vertexColors=="number"?this.vertexColors=e.vertexColors>0:this.vertexColors=e.vertexColors),e.size!==void 0&&(this.size=e.size),e.sizeAttenuation!==void 0&&(this.sizeAttenuation=e.sizeAttenuation),e.map!==void 0&&(this.map=t[e.map]||null),e.matcap!==void 0&&(this.matcap=t[e.matcap]||null),e.alphaMap!==void 0&&(this.alphaMap=t[e.alphaMap]||null),e.bumpMap!==void 0&&(this.bumpMap=t[e.bumpMap]||null),e.bumpScale!==void 0&&(this.bumpScale=e.bumpScale),e.normalMap!==void 0&&(this.normalMap=t[e.normalMap]||null),e.normalMapType!==void 0&&(this.normalMapType=e.normalMapType),e.normalScale!==void 0){let a=e.normalScale;Array.isArray(a)===!1&&(a=[a,a]),this.normalScale=new oe().fromArray(a)}return e.displacementMap!==void 0&&(this.displacementMap=t[e.displacementMap]||null),e.displacementScale!==void 0&&(this.displacementScale=e.displacementScale),e.displacementBias!==void 0&&(this.displacementBias=e.displacementBias),e.roughnessMap!==void 0&&(this.roughnessMap=t[e.roughnessMap]||null),e.metalnessMap!==void 0&&(this.metalnessMap=t[e.metalnessMap]||null),e.emissiveMap!==void 0&&(this.emissiveMap=t[e.emissiveMap]||null),e.emissiveIntensity!==void 0&&(this.emissiveIntensity=e.emissiveIntensity),e.specularMap!==void 0&&(this.specularMap=t[e.specularMap]||null),e.specularIntensityMap!==void 0&&(this.specularIntensityMap=t[e.specularIntensityMap]||null),e.specularColorMap!==void 0&&(this.specularColorMap=t[e.specularColorMap]||null),e.envMap!==void 0&&(this.envMap=t[e.envMap]||null),e.envMapRotation!==void 0&&this.envMapRotation.fromArray(e.envMapRotation),e.envMapIntensity!==void 0&&(this.envMapIntensity=e.envMapIntensity),e.reflectivity!==void 0&&(this.reflectivity=e.reflectivity),e.refractionRatio!==void 0&&(this.refractionRatio=e.refractionRatio),e.lightMap!==void 0&&(this.lightMap=t[e.lightMap]||null),e.lightMapIntensity!==void 0&&(this.lightMapIntensity=e.lightMapIntensity),e.aoMap!==void 0&&(this.aoMap=t[e.aoMap]||null),e.aoMapIntensity!==void 0&&(this.aoMapIntensity=e.aoMapIntensity),e.gradientMap!==void 0&&(this.gradientMap=t[e.gradientMap]||null),e.clearcoatMap!==void 0&&(this.clearcoatMap=t[e.clearcoatMap]||null),e.clearcoatRoughnessMap!==void 0&&(this.clearcoatRoughnessMap=t[e.clearcoatRoughnessMap]||null),e.clearcoatNormalMap!==void 0&&(this.clearcoatNormalMap=t[e.clearcoatNormalMap]||null),e.clearcoatNormalScale!==void 0&&(this.clearcoatNormalScale=new oe().fromArray(e.clearcoatNormalScale)),e.diffuseRoughnessMap!==void 0&&(this.diffuseRoughnessMap=t[e.diffuseRoughnessMap]||null),e.iridescenceMap!==void 0&&(this.iridescenceMap=t[e.iridescenceMap]||null),e.iridescenceThicknessMap!==void 0&&(this.iridescenceThicknessMap=t[e.iridescenceThicknessMap]||null),e.transmissionMap!==void 0&&(this.transmissionMap=t[e.transmissionMap]||null),e.thicknessMap!==void 0&&(this.thicknessMap=t[e.thicknessMap]||null),e.anisotropyMap!==void 0&&(this.anisotropyMap=t[e.anisotropyMap]||null),e.sheenColorMap!==void 0&&(this.sheenColorMap=t[e.sheenColorMap]||null),e.sheenRoughnessMap!==void 0&&(this.sheenRoughnessMap=t[e.sheenRoughnessMap]||null),this}clone(){return new this.constructor().copy(this)}copy(e){this.name=e.name,this.blending=e.blending,this.side=e.side,this.vertexColors=e.vertexColors,this.opacity=e.opacity,this.transparent=e.transparent,this.blendSrc=e.blendSrc,this.blendDst=e.blendDst,this.blendEquation=e.blendEquation,this.blendSrcAlpha=e.blendSrcAlpha,this.blendDstAlpha=e.blendDstAlpha,this.blendEquationAlpha=e.blendEquationAlpha,this.blendColor.copy(e.blendColor),this.blendAlpha=e.blendAlpha,this.depthFunc=e.depthFunc,this.depthTest=e.depthTest,this.depthWrite=e.depthWrite,this.stencilWriteMask=e.stencilWriteMask,this.stencilFunc=e.stencilFunc,this.stencilRef=e.stencilRef,this.stencilFuncMask=e.stencilFuncMask,this.stencilFail=e.stencilFail,this.stencilZFail=e.stencilZFail,this.stencilZPass=e.stencilZPass,this.stencilWrite=e.stencilWrite;let t=e.clippingPlanes,a=null;if(t!==null){let n=t.length;a=new Array(n);for(let s=0;s!==n;++s)a[s]=t[s].clone()}return this.clippingPlanes=a,this.clipIntersection=e.clipIntersection,this.clipShadows=e.clipShadows,this.shadowSide=e.shadowSide,this.colorWrite=e.colorWrite,this.precision=e.precision,this.polygonOffset=e.polygonOffset,this.polygonOffsetFactor=e.polygonOffsetFactor,this.polygonOffsetUnits=e.polygonOffsetUnits,this.dithering=e.dithering,this.alphaTest=e.alphaTest,this.alphaHash=e.alphaHash,this.alphaToCoverage=e.alphaToCoverage,this.premultipliedAlpha=e.premultipliedAlpha,this.forceSinglePass=e.forceSinglePass,this.allowOverride=e.allowOverride,this.visible=e.visible,this.toneMapped=e.toneMapped,this.userData=JSON.parse(JSON.stringify(e.userData)),this}dispose(){this.dispatchEvent({type:"dispose"})}set needsUpdate(e){e===!0&&this.version++}};var Za=new z,zc=new z,Js=new z,Ks=new z,Rr=class{constructor(e=new z,t=new z(0,0,-1)){this.origin=e,this.direction=t}set(e,t){return this.origin.copy(e),this.direction.copy(t),this}copy(e){return this.origin.copy(e.origin),this.direction.copy(e.direction),this}at(e,t){return t.copy(this.origin).addScaledVector(this.direction,e)}lookAt(e){return this.direction.copy(e).sub(this.origin).normalize(),this}recast(e){return this.origin.copy(this.at(e,Za)),this}closestPointToPoint(e,t){t.subVectors(e,this.origin);let a=t.dot(this.direction);return a<0?t.copy(this.origin):t.copy(this.origin).addScaledVector(this.direction,a)}distanceToPoint(e){return Math.sqrt(this.distanceSqToPoint(e))}distanceSqToPoint(e){let t=Za.subVectors(e,this.origin).dot(this.direction);return t<0?this.origin.distanceToSquared(e):(Za.copy(this.origin).addScaledVector(this.direction,t),Za.distanceToSquared(e))}distanceSqToSegment(e,t,a,n){zc.copy(e).add(t).multiplyScalar(.5),Js.copy(t).sub(e).normalize(),Ks.copy(this.origin).sub(zc);let s=e.distanceTo(t)*.5,r=-this.direction.dot(Js),o=Ks.dot(this.direction),c=-Ks.dot(Js),h=Ks.lengthSq(),d=Math.abs(1-r*r),p,u,l,b;if(d>0)if(p=r*c-o,u=r*o-c,b=s*d,p>=0)if(u>=-b)if(u<=b){let g=1/d;p*=g,u*=g,l=p*(p+r*u+2*o)+u*(r*p+u+2*c)+h}else u=s,p=Math.max(0,-(r*u+o)),l=-p*p+u*(u+2*c)+h;else u=-s,p=Math.max(0,-(r*u+o)),l=-p*p+u*(u+2*c)+h;else u<=-b?(p=Math.max(0,-(-r*s+o)),u=p>0?-s:Math.min(Math.max(-s,-c),s),l=-p*p+u*(u+2*c)+h):u<=b?(p=0,u=Math.min(Math.max(-s,-c),s),l=u*(u+2*c)+h):(p=Math.max(0,-(r*s+o)),u=p>0?s:Math.min(Math.max(-s,-c),s),l=-p*p+u*(u+2*c)+h);else u=r>0?-s:s,p=Math.max(0,-(r*u+o)),l=-p*p+u*(u+2*c)+h;return a&&a.copy(this.origin).addScaledVector(this.direction,p),n&&n.copy(zc).addScaledVector(Js,u),l}intersectSphere(e,t){if(e.radius<0)return null;Za.subVectors(e.center,this.origin);let a=Za.dot(this.direction),n=Za.dot(Za)-a*a,s=e.radius*e.radius;if(n>s)return null;let r=Math.sqrt(s-n),o=a-r,c=a+r;return c<0?null:o<0?this.at(c,t):this.at(o,t)}intersectsSphere(e){return e.radius<0?!1:this.distanceSqToPoint(e.center)<=e.radius*e.radius}distanceToPlane(e){let t=e.normal.dot(this.direction);if(t===0)return e.distanceToPoint(this.origin)===0?0:null;let a=-(this.origin.dot(e.normal)+e.constant)/t;return a>=0?a:null}intersectPlane(e,t){let a=this.distanceToPlane(e);return a===null?null:this.at(a,t)}intersectsPlane(e){let t=e.distanceToPoint(this.origin);return t===0||e.normal.dot(this.direction)*t<0}intersectBox(e,t){let a,n,s,r,o,c,h=1/this.direction.x,d=1/this.direction.y,p=1/this.direction.z,u=this.origin;return h>=0?(a=(e.min.x-u.x)*h,n=(e.max.x-u.x)*h):(a=(e.max.x-u.x)*h,n=(e.min.x-u.x)*h),d>=0?(s=(e.min.y-u.y)*d,r=(e.max.y-u.y)*d):(s=(e.max.y-u.y)*d,r=(e.min.y-u.y)*d),a>r||s>n||((s>a||isNaN(a))&&(a=s),(r<n||isNaN(n))&&(n=r),p>=0?(o=(e.min.z-u.z)*p,c=(e.max.z-u.z)*p):(o=(e.max.z-u.z)*p,c=(e.min.z-u.z)*p),a>c||o>n)||((o>a||a!==a)&&(a=o),(c<n||n!==n)&&(n=c),n<0)?null:this.at(a>=0?a:n,t)}intersectsBox(e){return this.intersectBox(e,Za)!==null}intersectTriangle(e,t,a,n,s){let r=this.origin,o=this.direction,c=o.x,h=o.y,d=o.z,p=e.x-r.x,u=e.y-r.y,l=e.z-r.z,b=t.x-r.x,g=t.y-r.y,f=t.z-r.z,m=a.x-r.x,M=a.y-r.y,w=a.z-r.z,x=Math.abs(c),y=Math.abs(h),_=Math.abs(d),v,S,R,T,I,D,P,L,B,k,N,G;if(x>=y&&x>=_?(R=c,D=p,B=b,G=m,c>=0?(v=h,S=d,T=u,I=l,P=g,L=f,k=M,N=w):(v=d,S=h,T=l,I=u,P=f,L=g,k=w,N=M)):y>=_?(R=h,D=u,B=g,G=M,h>=0?(v=d,S=c,T=l,I=p,P=f,L=b,k=w,N=m):(v=c,S=d,T=p,I=l,P=b,L=f,k=m,N=w)):(R=d,D=l,B=f,G=w,d>=0?(v=c,S=h,T=p,I=u,P=b,L=g,k=m,N=M):(v=h,S=c,T=u,I=p,P=g,L=b,k=M,N=m)),R===0)return null;let j=v/R,W=S/R,te=1/R,ce=T-j*D,he=I-W*D,X=P-j*B,ne=L-W*B,K=k-j*G,le=N-W*G,$=K*ne-le*X,ue=ce*le-he*K,Ue=X*he-ne*ce;if(n){if($<0||ue<0||Ue<0)return null}else if(($<0||ue<0||Ue<0)&&($>0||ue>0||Ue>0))return null;let Ie=$+ue+Ue;if(Ie===0)return null;let Ke=te*($*D+ue*B+Ue*G);return(Ie>0?Ke<0:Ke>0)?null:this.at(Ke/Ie,s)}applyMatrix4(e){return this.origin.applyMatrix4(e),this.direction.transformDirection(e),this}equals(e){return e.origin.equals(this.origin)&&e.direction.equals(this.direction)}clone(){return new this.constructor().copy(this)}},xi=class extends pn{constructor(e){super(),this.isMeshBasicMaterial=!0,this.type="MeshBasicMaterial",this.color=new Ge(16777215),this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.specularMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new Ra,this.combine=oh,this.reflectivity=1,this.refractionRatio=.98,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.map=e.map,this.lightMap=e.lightMap,this.lightMapIntensity=e.lightMapIntensity,this.aoMap=e.aoMap,this.aoMapIntensity=e.aoMapIntensity,this.specularMap=e.specularMap,this.alphaMap=e.alphaMap,this.envMap=e.envMap,this.envMapRotation.copy(e.envMapRotation),this.combine=e.combine,this.reflectivity=e.reflectivity,this.refractionRatio=e.refractionRatio,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.wireframeLinecap=e.wireframeLinecap,this.wireframeLinejoin=e.wireframeLinejoin,this.fog=e.fog,this}},xl=new dt,Nn=new Rr,Ys=new za,vl=new z,Zs=new z,Qs=new z,$s=new z,yl=new z,Ml=new z,_l=new z,er=new oe,tr=new oe,ar=new oe,Bc=new rt,nr=new rt,wl=new z,ir=new z,ct=class extends Nt{constructor(e=new It,t=new xi){super(),this.isMesh=!0,this.type="Mesh",this.geometry=e,this.material=t,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.count=1,this.updateMorphTargets()}copy(e,t){return super.copy(e,t),e.morphTargetInfluences!==void 0?this.morphTargetInfluences=e.morphTargetInfluences.slice():this.morphTargetInfluences=void 0,e.morphTargetDictionary!==void 0?this.morphTargetDictionary=Object.assign({},e.morphTargetDictionary):this.morphTargetDictionary=void 0,this.material=Array.isArray(e.material)?e.material.slice():e.material,this.geometry=e.geometry,this.count=e.count,this}updateMorphTargets(){let t=this.geometry.morphAttributes,a=Object.keys(t);if(a.length>0){let n=t[a[0]];if(n!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let s=0,r=n.length;s<r;s++){let o=n[s].name||String(s);this.morphTargetInfluences.push(0),this.morphTargetDictionary[o]=s}}}}getVertexPosition(e,t){return this.getVertexAttribute("position",e,t)}getVertexAttribute(e,t,a){let n=this.geometry,s=n.attributes[e],r=n.morphAttributes[e],o=n.morphTargetsRelative;a.fromBufferAttribute(s,t);let c=this.morphTargetInfluences;if(r&&c){nr.setScalar(0);for(let h=0,d=r.length;h<d;h++){let p=c[h];p!==0&&(Bc.fromBufferAttribute(r[h],t),o?nr.addScaledVector(Bc,p):nr.addScaledVector(Bc.sub(a),p))}a.add(nr)}return a}intersectsFrustum(e){return e.intersectsObject(this)}raycast(e,t){let a=this.geometry,n=this.material,s=this.matrixWorld;n!==void 0&&(a.boundingSphere===null&&a.computeBoundingSphere(),Ys.copy(a.boundingSphere),Ys.applyMatrix4(s),Nn.copy(e.ray).recast(e.near),!(Ys.containsPoint(Nn.origin)===!1&&(Nn.intersectSphere(Ys,vl)===null||Nn.origin.distanceToSquared(vl)>(e.far-e.near)**2))&&(xl.copy(s).invert(),Nn.copy(e.ray).applyMatrix4(xl),!(a.boundingBox!==null&&Nn.intersectsBox(a.boundingBox)===!1)&&this._computeIntersections(e,t,Nn)))}_computeIntersections(e,t,a){let n,s=this.geometry,r=this.material,o=s.index,c=s.attributes.position,h=s.attributes.uv,d=s.attributes.uv1,p=s.attributes.normal,u=s.groups,l=s.drawRange;if(o!==null)if(Array.isArray(r))for(let b=0,g=u.length;b<g;b++){let f=u[b],m=r[f.materialIndex],M=Math.max(f.start,l.start),w=Math.min(o.count,Math.min(f.start+f.count,l.start+l.count));for(let x=M,y=w;x<y;x+=3){let _=o.getX(x),v=o.getX(x+1),S=o.getX(x+2);n=sr(this,m,e,a,h,d,p,_,v,S),n&&(n.faceIndex=Math.floor(x/3),n.face.materialIndex=f.materialIndex,t.push(n))}}else{let b=Math.max(0,l.start),g=Math.min(o.count,l.start+l.count);for(let f=b,m=g;f<m;f+=3){let M=o.getX(f),w=o.getX(f+1),x=o.getX(f+2);n=sr(this,r,e,a,h,d,p,M,w,x),n&&(n.faceIndex=Math.floor(f/3),t.push(n))}}else if(c!==void 0)if(Array.isArray(r))for(let b=0,g=u.length;b<g;b++){let f=u[b],m=r[f.materialIndex],M=Math.max(f.start,l.start),w=Math.min(c.count,Math.min(f.start+f.count,l.start+l.count));for(let x=M,y=w;x<y;x+=3){let _=x,v=x+1,S=x+2;n=sr(this,m,e,a,h,d,p,_,v,S),n&&(n.faceIndex=Math.floor(x/3),n.face.materialIndex=f.materialIndex,t.push(n))}}else{let b=Math.max(0,l.start),g=Math.min(c.count,l.start+l.count);for(let f=b,m=g;f<m;f+=3){let M=f,w=f+1,x=f+2;n=sr(this,r,e,a,h,d,p,M,w,x),n&&(n.faceIndex=Math.floor(f/3),t.push(n))}}}};function Qf(i,e,t,a,n,s,r,o){let c;if(e.side===Wt?c=a.intersectTriangle(r,s,n,!0,o):c=a.intersectTriangle(n,s,r,e.side===yn,o),c===null)return null;ir.copy(o),ir.applyMatrix4(i.matrixWorld);let h=t.ray.origin.distanceTo(ir);return h<t.near||h>t.far?null:{distance:h,point:ir.clone(),object:i}}function sr(i,e,t,a,n,s,r,o,c,h){i.getVertexAttribute("position",o,Zs),i.getVertexAttribute("position",c,Qs),i.getVertexAttribute("position",h,$s);let d=Qf(i,e,t,a,Zs,Qs,$s,wl);if(d){let p=new z;Zi.getBarycoord(wl,Zs,Qs,$s,p),n&&(i.getVertexAttribute("uv",o,er),i.getVertexAttribute("uv",c,tr),i.getVertexAttribute("uv",h,ar),d.uv=new oe().addScaledVector(er,p.x).addScaledVector(tr,p.y).addScaledVector(ar,p.z)),s&&(i.getVertexAttribute("uv1",o,er),i.getVertexAttribute("uv1",c,tr),i.getVertexAttribute("uv1",h,ar),d.uv1=new oe().addScaledVector(er,p.x).addScaledVector(tr,p.y).addScaledVector(ar,p.z)),r&&(i.getVertexAttribute("normal",o,yl),i.getVertexAttribute("normal",c,Ml),i.getVertexAttribute("normal",h,_l),d.normal=new z().addScaledVector(yl,p.x).addScaledVector(Ml,p.y).addScaledVector(_l,p.z),d.normal.dot(a.direction)>0&&d.normal.multiplyScalar(-1));let u={a:o,b:c,c:h,normal:new z,materialIndex:0};Zi.getNormal(Zs,Qs,$s,u.normal),d.face=u,d.barycoord=p}return d}var es=class extends Vt{constructor(e=null,t=1,a=1,n,s,r,o,c,h=gt,d=gt,p,u){super(null,r,o,c,h,d,n,s,p,u),this.isDataTexture=!0,this.image={data:e,width:t,height:a},this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}};var Ia=class extends Mt{constructor(e,t,a,n=1){super(e,t,a),this.isInstancedBufferAttribute=!0,this.meshPerAttribute=n}copy(e){return super.copy(e),this.meshPerAttribute=e.meshPerAttribute,this}toJSON(){let e=super.toJSON();return e.meshPerAttribute=this.meshPerAttribute,e.isInstancedBufferAttribute=!0,e}},ri=new dt,Sl=new dt,rr=[],Al=new Oa,$f=new dt,ji=new ct,Gi=new za,ts=class extends ct{constructor(e,t,a){super(e,t),this.isInstancedMesh=!0,this.instanceMatrix=new Ia(new Float32Array(a*16),16),this.instanceColor=null,this.morphTexture=null,this.previousMorphTexture=null,this.count=a,this.boundingBox=null,this.boundingSphere=null;for(let n=0;n<a;n++)this.setMatrixAt(n,$f)}computeBoundingBox(){let e=this.geometry,t=this.count;this.boundingBox===null&&(this.boundingBox=new Oa),e.boundingBox===null&&e.computeBoundingBox(),this.boundingBox.makeEmpty();for(let a=0;a<t;a++)this.getMatrixAt(a,ri),Al.copy(e.boundingBox).applyMatrix4(ri),this.boundingBox.union(Al)}computeBoundingSphere(){let e=this.geometry,t=this.count;this.boundingSphere===null&&(this.boundingSphere=new za),e.boundingSphere===null&&e.computeBoundingSphere(),this.boundingSphere.makeEmpty();for(let a=0;a<t;a++)this.getMatrixAt(a,ri),Gi.copy(e.boundingSphere).applyMatrix4(ri),this.boundingSphere.union(Gi)}copy(e,t){return super.copy(e,t),this.instanceMatrix.copy(e.instanceMatrix),this.morphTexture=e.morphTexture!==null?e.morphTexture.clone():null,this.instanceColor=e.instanceColor!==null?e.instanceColor.clone():null,this.count=e.count,this.boundingBox=e.boundingBox!==null?e.boundingBox.clone():null,this.boundingSphere=e.boundingSphere!==null?e.boundingSphere.clone():null,this}getColorAt(e,t){return this.instanceColor===null?t.setRGB(1,1,1):t.fromArray(this.instanceColor.array,e*3)}getMatrixAt(e,t){return t.fromArray(this.instanceMatrix.array,e*16)}getMorphAt(e,t){let a=t.morphTargetInfluences,n=this.morphTexture.source.data.data,s=a.length+1,r=e*s+1;for(let o=0;o<a.length;o++)a[o]=n[r+o]}raycast(e,t){let a=this.matrixWorld,n=this.count;if(ji.geometry=this.geometry,ji.material=this.material,ji.material!==void 0&&(this.boundingSphere===null&&this.computeBoundingSphere(),Gi.copy(this.boundingSphere),Gi.applyMatrix4(a),e.ray.intersectsSphere(Gi)!==!1))for(let s=0;s<n;s++){this.getMatrixAt(s,ri),Sl.multiplyMatrices(a,ri),ji.matrixWorld=Sl,ji.raycast(e,rr);for(let r=0,o=rr.length;r<o;r++){let c=rr[r];c.instanceId=s,c.object=this,t.push(c)}rr.length=0}}setColorAt(e,t){return this.instanceColor===null&&(this.instanceColor=new Ia(new Float32Array(this.instanceMatrix.count*3).fill(1),3)),t.toArray(this.instanceColor.array,e*3),this}setMatrixAt(e,t){return t.toArray(this.instanceMatrix.array,e*16),this}setMorphAt(e,t){let a=t.morphTargetInfluences,n=a.length+1;this.morphTexture===null&&(this.morphTexture=new es(new Float32Array(n*this.count),n,this.count,ro,ha));let s=this.morphTexture.source.data.data,r=0;for(let h=0;h<a.length;h++)r+=a[h];let o=this.geometry.morphTargetsRelative?1:1-r,c=n*e;return s[c]=o,s.set(a,c+1),this}updateMorphTargets(){}dispose(){super.dispose(),this.instanceMatrix.dispose(),this.instanceColor!==null&&this.instanceColor.dispose(),this.morphTexture!==null&&(this.morphTexture.dispose(),this.morphTexture=null),this.previousMorphTexture!==null&&(this.previousMorphTexture.dispose(),this.previousMorphTexture=null)}},Fn=new za,eu=new oe(.5,.5),or=new z,mn=class{constructor(e=new Ta,t=new Ta,a=new Ta,n=new Ta,s=new Ta,r=new Ta){this.planes=[e,t,a,n,s,r]}set(e,t,a,n,s,r){let o=this.planes;return o[0].copy(e),o[1].copy(t),o[2].copy(a),o[3].copy(n),o[4].copy(s),o[5].copy(r),this}copy(e){let t=this.planes;for(let a=0;a<6;a++)t[a].copy(e.planes[a]);return this}setFromProjectionMatrix(e,t=pa,a=!1){let n=this.planes,s=e.elements,r=s[0],o=s[1],c=s[2],h=s[3],d=s[4],p=s[5],u=s[6],l=s[7],b=s[8],g=s[9],f=s[10],m=s[11],M=s[12],w=s[13],x=s[14],y=s[15];if(n[0].setComponents(h-r,l-d,m-b,y-M).normalize(),n[1].setComponents(h+r,l+d,m+b,y+M).normalize(),n[2].setComponents(h+o,l+p,m+g,y+w).normalize(),n[3].setComponents(h-o,l-p,m-g,y-w).normalize(),a)n[4].setComponents(c,u,f,x).normalize(),n[5].setComponents(h-c,l-u,m-f,y-x).normalize();else if(n[4].setComponents(h-c,l-u,m-f,y-x).normalize(),t===pa)n[5].setComponents(h+c,l+u,m+f,y+x).normalize();else if(t===bi)n[5].setComponents(c,u,f,x).normalize();else throw new Error("THREE.Frustum.setFromProjectionMatrix(): Invalid coordinate system: "+t);return this}intersectsObject(e){if(e.boundingSphere!==void 0)e.boundingSphere===null&&e.computeBoundingSphere(),Fn.copy(e.boundingSphere).applyMatrix4(e.matrixWorld);else{let t=e.geometry;t.boundingSphere===null&&t.computeBoundingSphere(),Fn.copy(t.boundingSphere).applyMatrix4(e.matrixWorld)}return this.intersectsSphere(Fn)}intersectsSprite(e){Fn.center.set(0,0,0);let t=eu.distanceTo(e.center);return Fn.radius=.7071067811865476+t,Fn.applyMatrix4(e.matrixWorld),this.intersectsSphere(Fn)}intersectsSphere(e){let t=this.planes,a=e.center,n=-e.radius;for(let s=0;s<6;s++)if(t[s].distanceToPoint(a)<n)return!1;return!0}intersectsBox(e){let t=this.planes;for(let a=0;a<6;a++){let n=t[a];if(or.x=n.normal.x>0?e.max.x:e.min.x,or.y=n.normal.y>0?e.max.y:e.min.y,or.z=n.normal.z>0?e.max.z:e.min.z,n.distanceToPoint(or)<0)return!1}return!0}containsPoint(e){let t=this.planes;for(let a=0;a<6;a++)if(t[a].distanceToPoint(e)<0)return!1;return!0}clone(){return new this.constructor().copy(this)}},El=new dt,Ir=class i{constructor(){this.coordinateSystem=pa,this._frustums=[],this._count=0}setFromArrayCamera(e){let t=e.cameras,a=this._frustums;for(let n=0;n<t.length;n++){let s=t[n];El.multiplyMatrices(s.projectionMatrix,s.matrixWorldInverse),a[n]===void 0&&(a[n]=new mn),a[n].setFromProjectionMatrix(El,s.coordinateSystem,s.reversedDepth)}return this._count=t.length,this}getFrustum(e){return this._frustums[e]}intersectsObject(e){let t=this._frustums;for(let a=0;a<this._count;a++)if(t[a].intersectsObject(e))return!0;return!1}intersectsSprite(e){let t=this._frustums;for(let a=0;a<this._count;a++)if(t[a].intersectsSprite(e))return!0;return!1}intersectsSphere(e){let t=this._frustums;for(let a=0;a<this._count;a++)if(t[a].intersectsSphere(e))return!0;return!1}intersectsBox(e){let t=this._frustums;for(let a=0;a<this._count;a++)if(t[a].intersectsBox(e))return!0;return!1}containsPoint(e){let t=this._frustums;for(let a=0;a<this._count;a++)if(t[a].containsPoint(e))return!0;return!1}copy(e){this.coordinateSystem=e.coordinateSystem;let t=this._frustums,a=e._frustums;for(let n=0;n<e._count;n++)t[n]===void 0&&(t[n]=new mn),t[n].copy(a[n]);return this._count=e._count,this}clone(){return new i().copy(this)}};var as=class extends Vt{constructor(e=[],t=nn,a,n,s,r,o,c,h,d){super(e,t,a,n,s,r,o,c,h,d),this.isCubeTexture=!0,this.flipY=!1}get images(){return this.image}set images(e){this.image=e}},Un=class extends Vt{constructor(e,t,a,n,s,r,o,c,h){super(e,t,a,n,s,r,o,c,h),this.isCanvasTexture=!0,this.needsUpdate=!0}};var Ca=class extends Vt{constructor(e,t,a=ca,n,s,r,o=gt,c=gt,h,d=La,p=1){if(d!==La&&d!==Ga)throw new Error("THREE.DepthTexture: format must be either THREE.DepthFormat or THREE.DepthStencilFormat");let u={width:e,height:t,depth:p};super(u,n,s,r,o,c,d,a,h),this.isDepthTexture=!0,this.flipY=!1,this.generateMipmaps=!1,this.compareFunction=null}copy(e){return super.copy(e),this.source=new mi(Object.assign({},e.image)),this.compareFunction=e.compareFunction,this}toJSON(e){let t=super.toJSON(e);return t.compareFunction=this.compareFunction,t}},ns=class extends Ca{constructor(e,t=ca,a=nn,n,s,r=gt,o=gt,c,h=La){let d={width:e,height:e,depth:1},p=[d,d,d,d,d,d];super(e,e,t,a,n,s,r,o,c,h),this.image=p,this.isCubeDepthTexture=!0,this.isCubeTexture=!0}get images(){return this.image}set images(e){this.image=e}},is=class extends Vt{constructor(e=null){super(),this.sourceTexture=e,this.isExternalTexture=!0}copy(e){return super.copy(e),this.sourceTexture=e.sourceTexture,this}},ga=class i extends It{constructor(e=1,t=1,a=1,n=1,s=1,r=1){super(),this.type="BoxGeometry",this.parameters={width:e,height:t,depth:a,widthSegments:n,heightSegments:s,depthSegments:r};let o=this;n=Math.floor(n),s=Math.floor(s),r=Math.floor(r);let c=[],h=[],d=[],p=[],u=0,l=0;b("z","y","x",-1,-1,a,t,e,r,s,0),b("z","y","x",1,-1,a,t,-e,r,s,1),b("x","z","y",1,1,e,a,t,n,r,2),b("x","z","y",1,-1,e,a,-t,n,r,3),b("x","y","z",1,-1,e,t,a,n,s,4),b("x","y","z",-1,-1,e,t,-a,n,s,5),this.setIndex(c),this.setAttribute("position",new at(h,3)),this.setAttribute("normal",new at(d,3)),this.setAttribute("uv",new at(p,2));function b(g,f,m,M,w,x,y,_,v,S,R){let T=x/v,I=y/S,D=x/2,P=y/2,L=_/2,B=v+1,k=S+1,N=0,G=0,j=new z;for(let W=0;W<k;W++){let te=W*I-P;for(let ce=0;ce<B;ce++){let he=ce*T-D;j[g]=he*M,j[f]=te*w,j[m]=L,h.push(j.x,j.y,j.z),j[g]=0,j[f]=0,j[m]=_>0?1:-1,d.push(j.x,j.y,j.z),p.push(ce/v),p.push(1-W/S),N+=1}}for(let W=0;W<S;W++)for(let te=0;te<v;te++){let ce=u+te+B*W,he=u+te+B*(W+1),X=u+(te+1)+B*(W+1),ne=u+(te+1)+B*W;c.push(ce,he,ne),c.push(he,X,ne),G+=6}o.addGroup(l,G,R),l+=G,u+=N}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.width,e.height,e.depth,e.widthSegments,e.heightSegments,e.depthSegments)}};var en=class i extends It{constructor(e=1,t=1,a=1,n=32,s=1,r=!1,o=0,c=Math.PI*2){super(),this.type="CylinderGeometry",this.parameters={radiusTop:e,radiusBottom:t,height:a,radialSegments:n,heightSegments:s,openEnded:r,thetaStart:o,thetaLength:c};let h=this;n=Math.floor(n),s=Math.floor(s);let d=[],p=[],u=[],l=[],b=0,g=[],f=a/2,m=0;M(),r===!1&&(e>0&&w(!0),t>0&&w(!1)),this.setIndex(d),this.setAttribute("position",new at(p,3)),this.setAttribute("normal",new at(u,3)),this.setAttribute("uv",new at(l,2));function M(){let x=new z,y=new z,_=0,v=(t-e)/a;for(let S=0;S<=s;S++){let R=[],T=S/s,I=T*(t-e)+e;for(let D=0;D<=n;D++){let P=D/n,L=P*c+o,B=Math.sin(L),k=Math.cos(L);y.x=I*B,y.y=-T*a+f,y.z=I*k,p.push(y.x,y.y,y.z),x.set(B,v,k).normalize(),u.push(x.x,x.y,x.z),l.push(P,1-T),R.push(b++)}g.push(R)}for(let S=0;S<n;S++)for(let R=0;R<s;R++){let T=g[R][S],I=g[R+1][S],D=g[R+1][S+1],P=g[R][S+1];(e>0||R!==0)&&(d.push(T,I,P),_+=3),(t>0||R!==s-1)&&(d.push(I,D,P),_+=3)}h.addGroup(m,_,0),m+=_}function w(x){let y=b,_=new oe,v=new z,S=0,R=x===!0?e:t,T=x===!0?1:-1;for(let D=1;D<=n;D++)p.push(0,f*T,0),u.push(0,T,0),l.push(.5,.5),b++;let I=b;for(let D=0;D<=n;D++){let L=D/n*c+o,B=Math.cos(L),k=Math.sin(L);v.x=R*k,v.y=f*T,v.z=R*B,p.push(v.x,v.y,v.z),u.push(0,T,0),_.x=B*.5+.5,_.y=k*.5*T+.5,l.push(_.x,_.y),b++}for(let D=0;D<n;D++){let P=y+D,L=I+D;x===!0?d.push(L,L+1,P):d.push(L+1,L,P),S+=3}h.addGroup(m,S,x===!0?1:2),m+=S}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radiusTop,e.radiusBottom,e.height,e.radialSegments,e.heightSegments,e.openEnded,e.thetaStart,e.thetaLength)}};var ra=class{constructor(){this.type="Curve",this.arcLengthDivisions=200,this.needsUpdate=!1,this.cacheArcLengths=null}getPoint(){je("Curve: .getPoint() not implemented.")}getPointAt(e,t){let a=this.getUtoTmapping(e);return this.getPoint(a,t)}getPoints(e=5){let t=[];for(let a=0;a<=e;a++)t.push(this.getPoint(a/e));return t}getSpacedPoints(e=5){let t=[];for(let a=0;a<=e;a++)t.push(this.getPointAt(a/e));return t}getLength(){let e=this.getLengths();return e[e.length-1]}getLengths(e=this.arcLengthDivisions){if(this.cacheArcLengths&&this.cacheArcLengths.length===e+1&&!this.needsUpdate)return this.cacheArcLengths;this.needsUpdate=!1;let t=[],a,n=this.getPoint(0),s=0;t.push(0);for(let r=1;r<=e;r++)a=this.getPoint(r/e),s+=a.distanceTo(n),t.push(s),n=a;return this.cacheArcLengths=t,t}updateArcLengths(){this.needsUpdate=!0,this.getLengths()}getUtoTmapping(e,t=null){let a=this.getLengths(),n=0,s=a.length,r;t?r=t:r=e*a[s-1];let o=0,c=s-1,h;for(;o<=c;)if(n=Math.floor(o+(c-o)/2),h=a[n]-r,h<0)o=n+1;else if(h>0)c=n-1;else{c=n;break}if(n=c,a[n]===r)return n/(s-1);let d=a[n],u=a[n+1]-d,l=(r-d)/u;return(n+l)/(s-1)}getTangent(e,t){let n=e-1e-4,s=e+1e-4;n<0&&(n=0),s>1&&(s=1);let r=this.getPoint(n),o=this.getPoint(s),c=t||(r.isVector2?new oe:new z);return c.copy(o).sub(r).normalize(),c}getTangentAt(e,t){let a=this.getUtoTmapping(e);return this.getTangent(a,t)}computeFrenetFrames(e,t=!1){let a=new z,n=[],s=[],r=[],o=new z,c=new dt;for(let l=0;l<=e;l++){let b=l/e;n[l]=this.getTangentAt(b,new z)}s[0]=new z,r[0]=new z;let h=Number.MAX_VALUE,d=Math.abs(n[0].x),p=Math.abs(n[0].y),u=Math.abs(n[0].z);d<=h&&(h=d,a.set(1,0,0)),p<=h&&(h=p,a.set(0,1,0)),u<=h&&a.set(0,0,1),o.crossVectors(n[0],a).normalize(),s[0].crossVectors(n[0],o),r[0].crossVectors(n[0],s[0]);for(let l=1;l<=e;l++){if(s[l]=s[l-1].clone(),r[l]=r[l-1].clone(),o.crossVectors(n[l-1],n[l]),o.length()>Number.EPSILON){o.normalize();let b=Math.acos(Qe(n[l-1].dot(n[l]),-1,1));s[l].applyMatrix4(c.makeRotationAxis(o,b))}r[l].crossVectors(n[l],s[l])}if(t===!0){let l=Math.acos(Qe(s[0].dot(s[e]),-1,1));l/=e,n[0].dot(o.crossVectors(s[0],s[e]))>0&&(l=-l);for(let b=1;b<=e;b++)s[b].applyMatrix4(c.makeRotationAxis(n[b],l*b)),r[b].crossVectors(n[b],s[b])}return{tangents:n,normals:s,binormals:r}}clone(){return new this.constructor().copy(this)}copy(e){return this.arcLengthDivisions=e.arcLengthDivisions,this.cacheArcLengths=null,this}toJSON(){let e={metadata:{version:4.7,type:"Curve",generator:"Curve.toJSON"}};return e.arcLengthDivisions=this.arcLengthDivisions,e.type=this.type,e}fromJSON(e){return this.arcLengthDivisions=e.arcLengthDivisions,this.cacheArcLengths=null,this}},vi=class extends ra{constructor(e=0,t=0,a=1,n=1,s=0,r=Math.PI*2,o=!1,c=0){super(),this.isEllipseCurve=!0,this.type="EllipseCurve",this.aX=e,this.aY=t,this.xRadius=a,this.yRadius=n,this.aStartAngle=s,this.aEndAngle=r,this.aClockwise=o,this.aRotation=c}getPoint(e,t=new oe){let a=t,n=Math.PI*2,s=this.aEndAngle-this.aStartAngle,r=Math.abs(s)<Number.EPSILON;for(;s<0;)s+=n;for(;s>n;)s-=n;s<Number.EPSILON&&(r?s=0:s=n),this.aClockwise===!0&&!r&&(s===n?s=-n:s=s-n);let o=this.aStartAngle+e*s,c=this.aX+this.xRadius*Math.cos(o),h=this.aY+this.yRadius*Math.sin(o);if(this.aRotation!==0){let d=Math.cos(this.aRotation),p=Math.sin(this.aRotation),u=c-this.aX,l=h-this.aY;c=u*d-l*p+this.aX,h=u*p+l*d+this.aY}return a.set(c,h)}copy(e){return super.copy(e),this.aX=e.aX,this.aY=e.aY,this.xRadius=e.xRadius,this.yRadius=e.yRadius,this.aStartAngle=e.aStartAngle,this.aEndAngle=e.aEndAngle,this.aClockwise=e.aClockwise,this.aRotation=e.aRotation,this}toJSON(){let e=super.toJSON();return e.aX=this.aX,e.aY=this.aY,e.xRadius=this.xRadius,e.yRadius=this.yRadius,e.aStartAngle=this.aStartAngle,e.aEndAngle=this.aEndAngle,e.aClockwise=this.aClockwise,e.aRotation=this.aRotation,e}fromJSON(e){return super.fromJSON(e),this.aX=e.aX,this.aY=e.aY,this.xRadius=e.xRadius,this.yRadius=e.yRadius,this.aStartAngle=e.aStartAngle,this.aEndAngle=e.aEndAngle,this.aClockwise=e.aClockwise,this.aRotation=e.aRotation,this}},Cr=class extends vi{constructor(e,t,a,n,s,r){super(e,t,a,a,n,s,r),this.isArcCurve=!0,this.type="ArcCurve"}};function Th(){let i=0,e=0,t=0,a=0;function n(s,r,o,c){i=s,e=o,t=-3*s+3*r-2*o-c,a=2*s-2*r+o+c}return{initCatmullRom:function(s,r,o,c,h){n(r,o,h*(o-s),h*(c-r))},initNonuniformCatmullRom:function(s,r,o,c,h,d,p){let u=(r-s)/h-(o-s)/(h+d)+(o-r)/d,l=(o-r)/d-(c-r)/(d+p)+(c-o)/p;u*=d,l*=d,n(r,o,u,l)},calc:function(s){let r=s*s,o=r*s;return i+e*s+t*r+a*o}}}var Tl=new z,Rl=new z,jc=new Th,Gc=new Th,Hc=new Th,kr=class extends ra{constructor(e=[],t=!1,a="centripetal",n=.5){super(),this.isCatmullRomCurve3=!0,this.type="CatmullRomCurve3",this.points=e,this.closed=t,this.curveType=a,this.tension=n}getPoint(e,t=new z){let a=t,n=this.points,s=n.length,r=(s-(this.closed?0:1))*e,o=Math.floor(r),c=r-o;this.closed?o+=o>0?0:(Math.floor(Math.abs(o)/s)+1)*s:c===0&&o===s-1&&(o=s-2,c=1);let h,d;this.closed||o>0?h=n[(o-1)%s]:(Rl.subVectors(n[0],n[1]).add(n[0]),h=Rl);let p=n[o%s],u=n[(o+1)%s];if(this.closed||o+2<s?d=n[(o+2)%s]:(Tl.subVectors(n[s-1],n[s-2]).add(n[s-1]),d=Tl),this.curveType==="centripetal"||this.curveType==="chordal"){let l=this.curveType==="chordal"?.5:.25,b=Math.pow(h.distanceToSquared(p),l),g=Math.pow(p.distanceToSquared(u),l),f=Math.pow(u.distanceToSquared(d),l);g<1e-4&&(g=1),b<1e-4&&(b=g),f<1e-4&&(f=g),jc.initNonuniformCatmullRom(h.x,p.x,u.x,d.x,b,g,f),Gc.initNonuniformCatmullRom(h.y,p.y,u.y,d.y,b,g,f),Hc.initNonuniformCatmullRom(h.z,p.z,u.z,d.z,b,g,f)}else this.curveType==="catmullrom"&&(jc.initCatmullRom(h.x,p.x,u.x,d.x,this.tension),Gc.initCatmullRom(h.y,p.y,u.y,d.y,this.tension),Hc.initCatmullRom(h.z,p.z,u.z,d.z,this.tension));return a.set(jc.calc(c),Gc.calc(c),Hc.calc(c)),a}copy(e){super.copy(e),this.points=[];for(let t=0,a=e.points.length;t<a;t++){let n=e.points[t];this.points.push(n.clone())}return this.closed=e.closed,this.curveType=e.curveType,this.tension=e.tension,this}toJSON(){let e=super.toJSON();e.points=[];for(let t=0,a=this.points.length;t<a;t++){let n=this.points[t];e.points.push(n.toArray())}return e.closed=this.closed,e.curveType=this.curveType,e.tension=this.tension,e}fromJSON(e){super.fromJSON(e),this.points=[];for(let t=0,a=e.points.length;t<a;t++){let n=e.points[t];this.points.push(new z().fromArray(n))}return this.closed=e.closed,this.curveType=e.curveType,this.tension=e.tension,this}};function Il(i,e,t,a,n){let s=(a-e)*.5,r=(n-t)*.5,o=i*i,c=i*o;return(2*t-2*a+s+r)*c+(-3*t+3*a-2*s-r)*o+s*i+t}function tu(i,e){let t=1-i;return t*t*e}function au(i,e){return 2*(1-i)*i*e}function nu(i,e){return i*i*e}function Vi(i,e,t,a){return tu(i,e)+au(i,t)+nu(i,a)}function iu(i,e){let t=1-i;return t*t*t*e}function su(i,e){let t=1-i;return 3*t*t*i*e}function ru(i,e){return 3*(1-i)*i*i*e}function ou(i,e){return i*i*i*e}function Wi(i,e,t,a,n){return iu(i,e)+su(i,t)+ru(i,a)+ou(i,n)}var ss=class extends ra{constructor(e=new oe,t=new oe,a=new oe,n=new oe){super(),this.isCubicBezierCurve=!0,this.type="CubicBezierCurve",this.v0=e,this.v1=t,this.v2=a,this.v3=n}getPoint(e,t=new oe){let a=t,n=this.v0,s=this.v1,r=this.v2,o=this.v3;return a.set(Wi(e,n.x,s.x,r.x,o.x),Wi(e,n.y,s.y,r.y,o.y)),a}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this.v3.copy(e.v3),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e.v3=this.v3.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this.v3.fromArray(e.v3),this}},Pr=class extends ra{constructor(e=new z,t=new z,a=new z,n=new z){super(),this.isCubicBezierCurve3=!0,this.type="CubicBezierCurve3",this.v0=e,this.v1=t,this.v2=a,this.v3=n}getPoint(e,t=new z){let a=t,n=this.v0,s=this.v1,r=this.v2,o=this.v3;return a.set(Wi(e,n.x,s.x,r.x,o.x),Wi(e,n.y,s.y,r.y,o.y),Wi(e,n.z,s.z,r.z,o.z)),a}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this.v3.copy(e.v3),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e.v3=this.v3.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this.v3.fromArray(e.v3),this}},rs=class extends ra{constructor(e=new oe,t=new oe){super(),this.isLineCurve=!0,this.type="LineCurve",this.v1=e,this.v2=t}getPoint(e,t=new oe){let a=t;return e===1?a.copy(this.v2):(a.copy(this.v2).sub(this.v1),a.multiplyScalar(e).add(this.v1)),a}getPointAt(e,t){return this.getPoint(e,t)}getTangent(e,t=new oe){return t.subVectors(this.v2,this.v1).normalize()}getTangentAt(e,t){return this.getTangent(e,t)}copy(e){return super.copy(e),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},Nr=class extends ra{constructor(e=new z,t=new z){super(),this.isLineCurve3=!0,this.type="LineCurve3",this.v1=e,this.v2=t}getPoint(e,t=new z){let a=t;return e===1?a.copy(this.v2):(a.copy(this.v2).sub(this.v1),a.multiplyScalar(e).add(this.v1)),a}getPointAt(e,t){return this.getPoint(e,t)}getTangent(e,t=new z){return t.subVectors(this.v2,this.v1).normalize()}getTangentAt(e,t){return this.getTangent(e,t)}copy(e){return super.copy(e),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},os=class extends ra{constructor(e=new oe,t=new oe,a=new oe){super(),this.isQuadraticBezierCurve=!0,this.type="QuadraticBezierCurve",this.v0=e,this.v1=t,this.v2=a}getPoint(e,t=new oe){let a=t,n=this.v0,s=this.v1,r=this.v2;return a.set(Vi(e,n.x,s.x,r.x),Vi(e,n.y,s.y,r.y)),a}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},Fr=class extends ra{constructor(e=new z,t=new z,a=new z){super(),this.isQuadraticBezierCurve3=!0,this.type="QuadraticBezierCurve3",this.v0=e,this.v1=t,this.v2=a}getPoint(e,t=new z){let a=t,n=this.v0,s=this.v1,r=this.v2;return a.set(Vi(e,n.x,s.x,r.x),Vi(e,n.y,s.y,r.y),Vi(e,n.z,s.z,r.z)),a}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},cs=class extends ra{constructor(e=[]){super(),this.isSplineCurve=!0,this.type="SplineCurve",this.points=e}getPoint(e,t=new oe){let a=t,n=this.points,s=(n.length-1)*e,r=Math.floor(s),o=s-r,c=n[r===0?r:r-1],h=n[r],d=n[r>n.length-2?n.length-1:r+1],p=n[r>n.length-3?n.length-1:r+2];return a.set(Il(o,c.x,h.x,d.x,p.x),Il(o,c.y,h.y,d.y,p.y)),a}copy(e){super.copy(e),this.points=[];for(let t=0,a=e.points.length;t<a;t++){let n=e.points[t];this.points.push(n.clone())}return this}toJSON(){let e=super.toJSON();e.points=[];for(let t=0,a=this.points.length;t<a;t++){let n=this.points[t];e.points.push(n.toArray())}return e}fromJSON(e){super.fromJSON(e),this.points=[];for(let t=0,a=e.points.length;t<a;t++){let n=e.points[t];this.points.push(new oe().fromArray(n))}return this}},Kc=Object.freeze({__proto__:null,ArcCurve:Cr,CatmullRomCurve3:kr,CubicBezierCurve:ss,CubicBezierCurve3:Pr,EllipseCurve:vi,LineCurve:rs,LineCurve3:Nr,QuadraticBezierCurve:os,QuadraticBezierCurve3:Fr,SplineCurve:cs}),Dr=class extends ra{constructor(){super(),this.type="CurvePath",this.curves=[],this.autoClose=!1,this.cacheLengths=null}add(e){this.curves.push(e)}closePath(){let e=this.curves[0].getPoint(0),t=this.curves[this.curves.length-1].getPoint(1);if(!e.equals(t)){let a=e.isVector2===!0?"LineCurve":"LineCurve3";this.curves.push(new Kc[a](t,e))}return this}getPoint(e,t){let a=e*this.getLength(),n=this.getCurveLengths(),s=0;for(;s<n.length;){if(n[s]>=a){let r=n[s]-a,o=this.curves[s],c=o.getLength(),h=c===0?0:1-r/c;return o.getPointAt(h,t)}s++}return null}getLength(){let e=this.getCurveLengths();return e[e.length-1]}updateArcLengths(){this.needsUpdate=!0,this.cacheLengths=null,this.getCurveLengths()}getCurveLengths(){if(this.cacheLengths&&this.cacheLengths.length===this.curves.length)return this.cacheLengths;let e=[],t=0;for(let a=0,n=this.curves.length;a<n;a++)t+=this.curves[a].getLength(),e.push(t);return this.cacheLengths=e,e}getSpacedPoints(e=40){let t=[];for(let a=0;a<=e;a++)t.push(this.getPoint(a/e));return this.autoClose&&t.push(t[0]),t}getPoints(e=12){let t=[],a;for(let n=0,s=this.curves;n<s.length;n++){let r=s[n],o=r.isEllipseCurve?e*2:r.isLineCurve||r.isLineCurve3?1:r.isSplineCurve?e*r.points.length:e,c=r.getPoints(o);for(let h=0;h<c.length;h++){let d=c[h];a&&a.equals(d)||(t.push(d),a=d)}}return this.autoClose&&t.length>1&&!t[t.length-1].equals(t[0])&&t.push(t[0]),t}copy(e){super.copy(e),this.curves=[];for(let t=0,a=e.curves.length;t<a;t++){let n=e.curves[t];this.curves.push(n.clone())}return this.autoClose=e.autoClose,this.cacheLengths=null,this}toJSON(){let e=super.toJSON();e.autoClose=this.autoClose,e.curves=[];for(let t=0,a=this.curves.length;t<a;t++){let n=this.curves[t];e.curves.push(n.toJSON())}return e}fromJSON(e){super.fromJSON(e),this.autoClose=e.autoClose,this.curves=[];for(let t=0,a=e.curves.length;t<a;t++){let n=e.curves[t];this.curves.push(new Kc[n.type]().fromJSON(n))}return this.cacheLengths=null,this}},On=class extends Dr{constructor(e){super(),this.type="Path",this.currentPoint=new oe,e&&this.setFromPoints(e)}setFromPoints(e){this.moveTo(e[0].x,e[0].y);for(let t=1,a=e.length;t<a;t++)this.lineTo(e[t].x,e[t].y);return this}moveTo(e,t){return this.currentPoint.set(e,t),this}lineTo(e,t){let a=new rs(this.currentPoint.clone(),new oe(e,t));return this.curves.push(a),this.currentPoint.set(e,t),this}quadraticCurveTo(e,t,a,n){let s=new os(this.currentPoint.clone(),new oe(e,t),new oe(a,n));return this.curves.push(s),this.currentPoint.set(a,n),this}bezierCurveTo(e,t,a,n,s,r){let o=new ss(this.currentPoint.clone(),new oe(e,t),new oe(a,n),new oe(s,r));return this.curves.push(o),this.currentPoint.set(s,r),this}splineThru(e){let t=[this.currentPoint.clone()].concat(e),a=new cs(t);return this.curves.push(a),this.currentPoint.copy(e[e.length-1]),this}arc(e,t,a,n,s,r){let o=this.currentPoint.x,c=this.currentPoint.y;return this.absarc(e+o,t+c,a,n,s,r),this}absarc(e,t,a,n,s,r){return this.absellipse(e,t,a,a,n,s,r),this}ellipse(e,t,a,n,s,r,o,c){let h=this.currentPoint.x,d=this.currentPoint.y;return this.absellipse(e+h,t+d,a,n,s,r,o,c),this}absellipse(e,t,a,n,s,r,o,c){let h=new vi(e,t,a,n,s,r,o,c);if(this.curves.length>0){let p=h.getPoint(0);p.equals(this.currentPoint)||this.lineTo(p.x,p.y)}this.curves.push(h);let d=h.getPoint(1);return this.currentPoint.copy(d),this}copy(e){return super.copy(e),this.currentPoint.copy(e.currentPoint),this}toJSON(){let e=super.toJSON();return e.currentPoint=this.currentPoint.toArray(),e}fromJSON(e){return super.fromJSON(e),this.currentPoint.fromArray(e.currentPoint),this}},yi=class extends On{constructor(e){super(e),this.uuid=Ii(),this.type="Shape",this.holes=[]}getPointsHoles(e){let t=[];for(let a=0,n=this.holes.length;a<n;a++)t[a]=this.holes[a].getPoints(e);return t}extractPoints(e){return{shape:this.getPoints(e),holes:this.getPointsHoles(e)}}copy(e){super.copy(e),this.holes=[];for(let t=0,a=e.holes.length;t<a;t++){let n=e.holes[t];this.holes.push(n.clone())}return this}toJSON(){let e=super.toJSON();e.uuid=this.uuid,e.holes=[];for(let t=0,a=this.holes.length;t<a;t++){let n=this.holes[t];e.holes.push(n.toJSON())}return e}fromJSON(e){super.fromJSON(e),this.uuid=e.uuid,this.holes=[];for(let t=0,a=e.holes.length;t<a;t++){let n=e.holes[t];this.holes.push(new On().fromJSON(n))}return this}};function cu(i,e,t=2){let a=e&&e.length,n=a?e[0]*t:i.length,s=vd(i,0,n,t,!0),r=[];if(!s||s.next===s.prev)return r;let o,c,h;if(a&&(s=uu(i,e,s,t)),i.length>80*t){o=i[0],c=i[1];let d=o,p=c;for(let u=t;u<n;u+=t){let l=i[u],b=i[u+1];l<o&&(o=l),b<c&&(c=b),l>d&&(d=l),b>p&&(p=b)}h=Math.max(d-o,p-c),h=h!==0?32767/h:0}return hs(s,r,t,o,c,h,0),r}function vd(i,e,t,a,n){let s;if(n===Su(i,e,t,a)>0)for(let r=e;r<t;r+=a)s=Cl(r/a|0,i[r],i[r+1],s);else for(let r=t-a;r>=e;r-=a)s=Cl(r/a|0,i[r],i[r+1],s);return s&&Mi(s,s.next)&&(ds(s),s=s.next),s}function zn(i,e){if(!i)return i;e||(e=i);let t=i,a;do if(a=!1,!t.steiner&&(Mi(t,t.next)||wt(t.prev,t,t.next)===0)){if(ds(t),t=e=t.prev,t===t.next)break;a=!0}else t=t.next;while(a||t!==e);return e}function hs(i,e,t,a,n,s,r){if(!i)return;!r&&s&&xu(i,a,n,s);let o=i;for(;i.prev!==i.next;){let c=i.prev,h=i.next;if(s?lu(i,a,n,s):hu(i)){e.push(c.i,i.i,h.i),ds(i),i=h.next,o=h.next;continue}if(i=h,i===o){r?r===1?(i=du(zn(i),e),hs(i,e,t,a,n,s,2)):r===2&&fu(i,e,t,a,n,s):hs(zn(i),e,t,a,n,s,1);break}}}function hu(i){let e=i.prev,t=i,a=i.next;if(wt(e,t,a)>=0)return!1;let n=e.x,s=t.x,r=a.x,o=e.y,c=t.y,h=a.y,d=Math.min(n,s,r),p=Math.min(o,c,h),u=Math.max(n,s,r),l=Math.max(o,c,h),b=a.next;for(;b!==e;){if(b.x>=d&&b.x<=u&&b.y>=p&&b.y<=l&&Hi(n,o,s,c,r,h,b.x,b.y)&&wt(b.prev,b,b.next)>=0)return!1;b=b.next}return!0}function lu(i,e,t,a){let n=i.prev,s=i,r=i.next;if(wt(n,s,r)>=0)return!1;let o=n.x,c=s.x,h=r.x,d=n.y,p=s.y,u=r.y,l=Math.min(o,c,h),b=Math.min(d,p,u),g=Math.max(o,c,h),f=Math.max(d,p,u),m=Yc(l,b,e,t,a),M=Yc(g,f,e,t,a),w=i.prevZ,x=i.nextZ;for(;w&&w.z>=m&&x&&x.z<=M;){if(w.x>=l&&w.x<=g&&w.y>=b&&w.y<=f&&w!==n&&w!==r&&Hi(o,d,c,p,h,u,w.x,w.y)&&wt(w.prev,w,w.next)>=0||(w=w.prevZ,x.x>=l&&x.x<=g&&x.y>=b&&x.y<=f&&x!==n&&x!==r&&Hi(o,d,c,p,h,u,x.x,x.y)&&wt(x.prev,x,x.next)>=0))return!1;x=x.nextZ}for(;w&&w.z>=m;){if(w.x>=l&&w.x<=g&&w.y>=b&&w.y<=f&&w!==n&&w!==r&&Hi(o,d,c,p,h,u,w.x,w.y)&&wt(w.prev,w,w.next)>=0)return!1;w=w.prevZ}for(;x&&x.z<=M;){if(x.x>=l&&x.x<=g&&x.y>=b&&x.y<=f&&x!==n&&x!==r&&Hi(o,d,c,p,h,u,x.x,x.y)&&wt(x.prev,x,x.next)>=0)return!1;x=x.nextZ}return!0}function du(i,e){let t=i;do{let a=t.prev,n=t.next.next;!Mi(a,n)&&Md(a,t,t.next,n)&&ls(a,n)&&ls(n,a)&&(e.push(a.i,t.i,n.i),ds(t),ds(t.next),t=i=n),t=t.next}while(t!==i);return zn(t)}function fu(i,e,t,a,n,s){let r=i;do{let o=r.next.next;for(;o!==r.prev;){if(r.i!==o.i&&Mu(r,o)){let c=_d(r,o);r=zn(r,r.next),c=zn(c,c.next),hs(r,e,t,a,n,s,0),hs(c,e,t,a,n,s,0);return}o=o.next}r=r.next}while(r!==i)}function uu(i,e,t,a){let n=[];for(let s=0,r=e.length;s<r;s++){let o=e[s]*a,c=s<r-1?e[s+1]*a:i.length,h=vd(i,o,c,a,!1);h===h.next&&(h.steiner=!0),n.push(yu(h))}n.sort(bu);for(let s=0;s<n.length;s++)t=pu(n[s],t);return t}function bu(i,e){let t=i.x-e.x;if(t===0&&(t=i.y-e.y,t===0)){let a=(i.next.y-i.y)/(i.next.x-i.x),n=(e.next.y-e.y)/(e.next.x-e.x);t=a-n}return t}function pu(i,e){let t=mu(i,e);if(!t)return e;let a=_d(t,i);return zn(a,a.next),zn(t,t.next)}function mu(i,e){let t=e,a=i.x,n=i.y,s=-1/0,r;if(Mi(i,t))return t;do{if(Mi(i,t.next))return t.next;if(n<=t.y&&n>=t.next.y&&t.next.y!==t.y){let p=t.x+(n-t.y)*(t.next.x-t.x)/(t.next.y-t.y);if(p<=a&&p>s&&(s=p,r=t.x<t.next.x?t:t.next,p===a))return r}t=t.next}while(t!==e);if(!r)return null;let o=r,c=r.x,h=r.y,d=1/0;t=r;do{if(a>=t.x&&t.x>=c&&a!==t.x&&yd(n<h?a:s,n,c,h,n<h?s:a,n,t.x,t.y)){let p=Math.abs(n-t.y)/(a-t.x);ls(t,i)&&(p<d||p===d&&(t.x>r.x||t.x===r.x&&gu(r,t)))&&(r=t,d=p)}t=t.next}while(t!==o);return r}function gu(i,e){return wt(i.prev,i,e.prev)<0&&wt(e.next,i,i.next)<0}function xu(i,e,t,a){let n=i;do n.z===0&&(n.z=Yc(n.x,n.y,e,t,a)),n.prevZ=n.prev,n.nextZ=n.next,n=n.next;while(n!==i);n.prevZ.nextZ=null,n.prevZ=null,vu(n)}function vu(i){let e,t=1;do{let a=i,n;i=null;let s=null;for(e=0;a;){e++;let r=a,o=0;for(let h=0;h<t&&(o++,r=r.nextZ,!!r);h++);let c=t;for(;o>0||c>0&&r;)o!==0&&(c===0||!r||a.z<=r.z)?(n=a,a=a.nextZ,o--):(n=r,r=r.nextZ,c--),s?s.nextZ=n:i=n,n.prevZ=s,s=n;a=r}s.nextZ=null,t*=2}while(e>1);return i}function Yc(i,e,t,a,n){return i=(i-t)*n|0,e=(e-a)*n|0,i=(i|i<<8)&16711935,i=(i|i<<4)&252645135,i=(i|i<<2)&858993459,i=(i|i<<1)&1431655765,e=(e|e<<8)&16711935,e=(e|e<<4)&252645135,e=(e|e<<2)&858993459,e=(e|e<<1)&1431655765,i|e<<1}function yu(i){let e=i,t=i;do(e.x<t.x||e.x===t.x&&e.y<t.y)&&(t=e),e=e.next;while(e!==i);return t}function yd(i,e,t,a,n,s,r,o){return(n-r)*(e-o)>=(i-r)*(s-o)&&(i-r)*(a-o)>=(t-r)*(e-o)&&(t-r)*(s-o)>=(n-r)*(a-o)}function Hi(i,e,t,a,n,s,r,o){return!(i===r&&e===o)&&yd(i,e,t,a,n,s,r,o)}function Mu(i,e){return i.next.i!==e.i&&i.prev.i!==e.i&&!_u(i,e)&&(ls(i,e)&&ls(e,i)&&wu(i,e)&&(wt(i.prev,i,e.prev)||wt(i,e.prev,e))||Mi(i,e)&&wt(i.prev,i,i.next)>0&&wt(e.prev,e,e.next)>0)}function wt(i,e,t){return(e.y-i.y)*(t.x-e.x)-(e.x-i.x)*(t.y-e.y)}function Mi(i,e){return i.x===e.x&&i.y===e.y}function Md(i,e,t,a){let n=hr(wt(i,e,t)),s=hr(wt(i,e,a)),r=hr(wt(t,a,i)),o=hr(wt(t,a,e));return!!(n!==s&&r!==o||n===0&&cr(i,t,e)||s===0&&cr(i,a,e)||r===0&&cr(t,i,a)||o===0&&cr(t,e,a))}function cr(i,e,t){return e.x<=Math.max(i.x,t.x)&&e.x>=Math.min(i.x,t.x)&&e.y<=Math.max(i.y,t.y)&&e.y>=Math.min(i.y,t.y)}function hr(i){return i>0?1:i<0?-1:0}function _u(i,e){let t=i;do{if(t.i!==i.i&&t.next.i!==i.i&&t.i!==e.i&&t.next.i!==e.i&&Md(t,t.next,i,e))return!0;t=t.next}while(t!==i);return!1}function ls(i,e){return wt(i.prev,i,i.next)<0?wt(i,e,i.next)>=0&&wt(i,i.prev,e)>=0:wt(i,e,i.prev)<0||wt(i,i.next,e)<0}function wu(i,e){let t=i,a=!1,n=(i.x+e.x)/2,s=(i.y+e.y)/2;do t.y>s!=t.next.y>s&&t.next.y!==t.y&&n<(t.next.x-t.x)*(s-t.y)/(t.next.y-t.y)+t.x&&(a=!a),t=t.next;while(t!==i);return a}function _d(i,e){let t=Zc(i.i,i.x,i.y),a=Zc(e.i,e.x,e.y),n=i.next,s=e.prev;return i.next=e,e.prev=i,t.next=n,n.prev=t,a.next=t,t.prev=a,s.next=a,a.prev=s,a}function Cl(i,e,t,a){let n=Zc(i,e,t);return a?(n.next=a.next,n.prev=a,a.next.prev=n,a.next=n):(n.prev=n,n.next=n),n}function ds(i){i.next.prev=i.prev,i.prev.next=i.next,i.prevZ&&(i.prevZ.nextZ=i.nextZ),i.nextZ&&(i.nextZ.prevZ=i.prevZ)}function Zc(i,e,t){return{i,x:e,y:t,prev:null,next:null,z:0,prevZ:null,nextZ:null,steiner:!1}}function Su(i,e,t,a){let n=0;for(let s=e,r=t-a;s<t;s+=a)n+=(i[r]-i[s])*(i[s+1]+i[r+1]),r=s;return n}var Qc=class{static triangulate(e,t,a=2){return cu(e,t,a)}},Dn=class i{static area(e){let t=e.length,a=0;for(let n=t-1,s=0;s<t;n=s++)a+=e[n].x*e[s].y-e[s].x*e[n].y;return a*.5}static isClockWise(e){return i.area(e)<0}static triangulateShape(e,t){let a=[],n=[],s=[];kl(e),Pl(a,e);let r=e.length;t.forEach(kl);for(let c=0;c<t.length;c++)n.push(r),r+=t[c].length,Pl(a,t[c]);let o=Qc.triangulate(a,n);for(let c=0;c<o.length;c+=3)s.push(o.slice(c,c+3));return s}};function kl(i){let e=i.length;e>2&&i[e-1].equals(i[0])&&i.pop()}function Pl(i,e){for(let t=0;t<e.length;t++)i.push(e[t].x),i.push(e[t].y)}var fs=class i extends It{constructor(e=new yi([new oe(.5,.5),new oe(-.5,.5),new oe(-.5,-.5),new oe(.5,-.5)]),t={}){super(),this.type="ExtrudeGeometry",this.parameters={shapes:e,options:t},e=Array.isArray(e)?e:[e];let a=this,n=[],s=[];for(let o=0,c=e.length;o<c;o++){let h=e[o];r(h)}this.setAttribute("position",new at(n,3)),this.setAttribute("uv",new at(s,2)),this.computeVertexNormals();function r(o){let c=[],h=t.curveSegments!==void 0?t.curveSegments:12,d=t.steps!==void 0?t.steps:1,p=t.depth!==void 0?t.depth:1,u=t.bevelEnabled!==void 0?t.bevelEnabled:!0,l=t.bevelThickness!==void 0?t.bevelThickness:.2,b=t.bevelSize!==void 0?t.bevelSize:l-.1,g=t.bevelOffset!==void 0?t.bevelOffset:0,f=t.bevelSegments!==void 0?t.bevelSegments:3,m=t.extrudePath,M=t.UVGenerator!==void 0?t.UVGenerator:Au,w,x=!1,y,_,v,S;if(m){w=m.getSpacedPoints(d),x=!0,u=!1;let ae=m.isCatmullRomCurve3?m.closed:!1;y=m.computeFrenetFrames(d,ae),_=new z,v=new z,S=new z}u||(f=0,l=0,b=0,g=0);let R=o.extractPoints(h),T=R.shape,I=R.holes;!Dn.isClockWise(T)&&(T=T.reverse());for(let ae=0,me=I.length;ae<me;ae++){let fe=I[ae];Dn.isClockWise(fe)&&(I[ae]=fe.reverse())}function P(ae){let fe=10000000000000001e-36,Re=ae[0];for(let Me=1;Me<=ae.length;Me++){let Xe=Me%ae.length,De=ae[Xe],$e=De.x-Re.x,nt=De.y-Re.y,lt=$e*$e+nt*nt,O=Math.max(Math.abs(De.x),Math.abs(De.y),Math.abs(Re.x),Math.abs(Re.y)),Et=fe*O*O;if(lt<=Et){ae.splice(Xe,1),Me--;continue}Re=De}}P(T),I.forEach(P);let L=I.length,B=T;for(let ae=0;ae<L;ae++){let me=I[ae];T=T.concat(me)}function k(ae,me,fe){return me||ze("ExtrudeGeometry: vec does not exist"),ae.clone().addScaledVector(me,fe)}let N=T.length;function G(ae,me,fe){let Re,Me,Xe,De=ae.x-me.x,$e=ae.y-me.y,nt=fe.x-ae.x,lt=fe.y-ae.y,O=De*De+$e*$e,Et=De*lt-$e*nt;if(Math.abs(Et)>Number.EPSILON){let et=Math.sqrt(O),bt=Math.sqrt(nt*nt+lt*lt),be=me.x-$e/et,St=me.y+De/et,Oe=fe.x-lt/bt,Ve=fe.y+nt/bt,C=((Oe-be)*lt-(Ve-St)*nt)/(De*lt-$e*nt);Re=be+De*C-ae.x,Me=St+$e*C-ae.y;let A=Re*Re+Me*Me;if(A<=2)return new oe(Re,Me);Xe=Math.sqrt(A/2)}else{let et=!1;De>Number.EPSILON?nt>Number.EPSILON&&(et=!0):De<-Number.EPSILON?nt<-Number.EPSILON&&(et=!0):Math.sign($e)===Math.sign(lt)&&(et=!0),et?(Re=-$e,Me=De,Xe=Math.sqrt(O)):(Re=De,Me=$e,Xe=Math.sqrt(O/2))}return new oe(Re/Xe,Me/Xe)}let j=[];for(let ae=0,me=B.length,fe=me-1,Re=ae+1;ae<me;ae++,fe++,Re++)fe===me&&(fe=0),Re===me&&(Re=0),j[ae]=G(B[ae],B[fe],B[Re]);let W=[],te,ce=j.concat();for(let ae=0,me=L;ae<me;ae++){let fe=I[ae];te=[];for(let Re=0,Me=fe.length,Xe=Me-1,De=Re+1;Re<Me;Re++,Xe++,De++)Xe===Me&&(Xe=0),De===Me&&(De=0),te[Re]=G(fe[Re],fe[Xe],fe[De]);W.push(te),ce=ce.concat(te)}let he;if(f===0)he=Dn.triangulateShape(B,I);else{let ae=[],me=[];for(let fe=0;fe<f;fe++){let Re=fe/f,Me=l*Math.cos(Re*Math.PI/2),Xe=b*Math.sin(Re*Math.PI/2)+g;for(let De=0,$e=B.length;De<$e;De++){let nt=k(B[De],j[De],Xe);ue(nt.x,nt.y,-Me),Re===0&&ae.push(nt)}for(let De=0,$e=L;De<$e;De++){let nt=I[De];te=W[De];let lt=[];for(let O=0,Et=nt.length;O<Et;O++){let et=k(nt[O],te[O],Xe);ue(et.x,et.y,-Me),Re===0&&lt.push(et)}Re===0&&me.push(lt)}}he=Dn.triangulateShape(ae,me)}let X=he.length,ne=b+g;for(let ae=0;ae<N;ae++){let me=u?k(T[ae],ce[ae],ne):T[ae];x?(v.copy(y.normals[0]).multiplyScalar(me.x),_.copy(y.binormals[0]).multiplyScalar(me.y),S.copy(w[0]).add(v).add(_),ue(S.x,S.y,S.z)):ue(me.x,me.y,0)}for(let ae=1;ae<=d;ae++)for(let me=0;me<N;me++){let fe=u?k(T[me],ce[me],ne):T[me];x?(v.copy(y.normals[ae]).multiplyScalar(fe.x),_.copy(y.binormals[ae]).multiplyScalar(fe.y),S.copy(w[ae]).add(v).add(_),ue(S.x,S.y,S.z)):ue(fe.x,fe.y,p/d*ae)}for(let ae=f-1;ae>=0;ae--){let me=ae/f,fe=l*Math.cos(me*Math.PI/2),Re=b*Math.sin(me*Math.PI/2)+g;for(let Me=0,Xe=B.length;Me<Xe;Me++){let De=k(B[Me],j[Me],Re);ue(De.x,De.y,p+fe)}for(let Me=0,Xe=I.length;Me<Xe;Me++){let De=I[Me];te=W[Me];for(let $e=0,nt=De.length;$e<nt;$e++){let lt=k(De[$e],te[$e],Re);x?ue(lt.x,lt.y+w[d-1].y,w[d-1].x+fe):ue(lt.x,lt.y,p+fe)}}}K(),le();function K(){let ae=n.length/3;if(u){let me=0,fe=N*me;for(let Re=0;Re<X;Re++){let Me=he[Re];Ue(Me[2]+fe,Me[1]+fe,Me[0]+fe)}me=d+f*2,fe=N*me;for(let Re=0;Re<X;Re++){let Me=he[Re];Ue(Me[0]+fe,Me[1]+fe,Me[2]+fe)}}else{for(let me=0;me<X;me++){let fe=he[me];Ue(fe[2],fe[1],fe[0])}for(let me=0;me<X;me++){let fe=he[me];Ue(fe[0]+N*d,fe[1]+N*d,fe[2]+N*d)}}a.addGroup(ae,n.length/3-ae,0)}function le(){let ae=n.length/3,me=0;$(B,me),me+=B.length;for(let fe=0,Re=I.length;fe<Re;fe++){let Me=I[fe];$(Me,me),me+=Me.length}a.addGroup(ae,n.length/3-ae,1)}function $(ae,me){let fe=ae.length;for(;--fe>=0;){let Re=fe,Me=fe-1;Me<0&&(Me=ae.length-1);for(let Xe=0,De=d+f*2;Xe<De;Xe++){let $e=N*Xe,nt=N*(Xe+1),lt=me+Re+$e,O=me+Me+$e,Et=me+Me+nt,et=me+Re+nt;Ie(lt,O,Et,et)}}}function ue(ae,me,fe){c.push(ae),c.push(me),c.push(fe)}function Ue(ae,me,fe){Ke(ae),Ke(me),Ke(fe);let Re=n.length/3,Me=M.generateTopUV(a,n,Re-3,Re-2,Re-1);ot(Me[0]),ot(Me[1]),ot(Me[2])}function Ie(ae,me,fe,Re){Ke(ae),Ke(me),Ke(Re),Ke(me),Ke(fe),Ke(Re);let Me=n.length/3,Xe=M.generateSideWallUV(a,n,Me-6,Me-3,Me-2,Me-1);ot(Xe[0]),ot(Xe[1]),ot(Xe[3]),ot(Xe[1]),ot(Xe[2]),ot(Xe[3])}function Ke(ae){n.push(c[ae*3+0]),n.push(c[ae*3+1]),n.push(c[ae*3+2])}function ot(ae){s.push(ae.x),s.push(ae.y)}}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}toJSON(){let e=super.toJSON(),t=this.parameters.shapes,a=this.parameters.options;return Eu(t,a,e)}static fromJSON(e,t){let a=[];for(let s=0,r=e.shapes.length;s<r;s++){let o=t[e.shapes[s]];a.push(o)}let n=e.options.extrudePath;return n!==void 0&&(e.options.extrudePath=new Kc[n.type]().fromJSON(n)),new i(a,e.options)}},Au={generateTopUV:function(i,e,t,a,n){let s=e[t*3],r=e[t*3+1],o=e[a*3],c=e[a*3+1],h=e[n*3],d=e[n*3+1];return[new oe(s,r),new oe(o,c),new oe(h,d)]},generateSideWallUV:function(i,e,t,a,n,s){let r=e[t*3],o=e[t*3+1],c=e[t*3+2],h=e[a*3],d=e[a*3+1],p=e[a*3+2],u=e[n*3],l=e[n*3+1],b=e[n*3+2],g=e[s*3],f=e[s*3+1],m=e[s*3+2];return Math.abs(o-d)<Math.abs(r-h)?[new oe(r,1-c),new oe(h,1-p),new oe(u,1-b),new oe(g,1-m)]:[new oe(o,1-c),new oe(d,1-p),new oe(l,1-b),new oe(f,1-m)]}};function Eu(i,e,t){if(t.shapes=[],Array.isArray(i))for(let a=0,n=i.length;a<n;a++){let s=i[a];t.shapes.push(s.uuid)}else t.shapes.push(i.uuid);return t.options=Object.assign({},e),e.extrudePath!==void 0&&(t.options.extrudePath=e.extrudePath.toJSON()),t}var us=class i extends It{constructor(e=[new oe(0,-.5),new oe(.5,0),new oe(0,.5)],t=12,a=0,n=Math.PI*2){super(),this.type="LatheGeometry",this.parameters={points:e,segments:t,phiStart:a,phiLength:n},t=Math.floor(t),n=Qe(n,0,Math.PI*2);let s=[],r=[],o=[],c=[],h=[],d=1/t,p=new z,u=new oe,l=new z,b=new z,g=new z,f=0,m=0;for(let M=0;M<=e.length-1;M++)switch(M){case 0:f=e[M+1].x-e[M].x,m=e[M+1].y-e[M].y,l.x=m*1,l.y=-f,l.z=m*0,g.copy(l),l.normalize(),c.push(l.x,l.y,l.z);break;case e.length-1:g.normalize(),c.push(g.x,g.y,g.z);break;default:f=e[M+1].x-e[M].x,m=e[M+1].y-e[M].y,l.x=m*1,l.y=-f,l.z=m*0,b.copy(l),l.x+=g.x,l.y+=g.y,l.z+=g.z,l.normalize(),c.push(l.x,l.y,l.z),g.copy(b)}for(let M=0;M<=t;M++){let w=a+M*d*n,x=Math.sin(w),y=Math.cos(w);for(let _=0;_<=e.length-1;_++){p.x=e[_].x*x,p.y=e[_].y,p.z=e[_].x*y,r.push(p.x,p.y,p.z),u.x=M/t,u.y=_/(e.length-1),o.push(u.x,u.y);let v=c[3*_+0]*x,S=c[3*_+1],R=c[3*_+0]*y;h.push(v,S,R)}}for(let M=0;M<t;M++)for(let w=0;w<e.length-1;w++){let x=w+M*e.length,y=x,_=x+e.length,v=x+e.length+1,S=x+1;s.push(y,_,S),s.push(v,S,_)}this.setIndex(s),this.setAttribute("position",new at(r,3)),this.setAttribute("uv",new at(o,2)),this.setAttribute("normal",new at(h,3))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.points,e.segments,e.phiStart,e.phiLength)}};var tn=class i extends It{constructor(e=1,t=1,a=1,n=1){super(),this.type="PlaneGeometry",this.parameters={width:e,height:t,widthSegments:a,heightSegments:n};let s=e/2,r=t/2,o=Math.floor(a),c=Math.floor(n),h=o+1,d=c+1,p=e/o,u=t/c,l=[],b=[],g=[],f=[];for(let m=0;m<d;m++){let M=m*u-r;for(let w=0;w<h;w++){let x=w*p-s;b.push(x,-M,0),g.push(0,0,1),f.push(w/o),f.push(1-m/c)}}for(let m=0;m<c;m++)for(let M=0;M<o;M++){let w=M+h*m,x=M+h*(m+1),y=M+1+h*(m+1),_=M+1+h*m;l.push(w,x,_),l.push(x,y,_)}this.setIndex(l),this.setAttribute("position",new at(b,3)),this.setAttribute("normal",new at(g,3)),this.setAttribute("uv",new at(f,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.width,e.height,e.widthSegments,e.heightSegments)}};var Ba=class i extends It{constructor(e=1,t=.4,a=12,n=48,s=Math.PI*2,r=0,o=Math.PI*2){super(),this.type="TorusGeometry",this.parameters={radius:e,tube:t,radialSegments:a,tubularSegments:n,arc:s,thetaStart:r,thetaLength:o},a=Math.floor(a),n=Math.floor(n);let c=[],h=[],d=[],p=[],u=new z,l=new z,b=new z;for(let g=0;g<=a;g++){let f=r+g/a*o;for(let m=0;m<=n;m++){let M=m/n*s;l.x=(e+t*Math.cos(f))*Math.cos(M),l.y=(e+t*Math.cos(f))*Math.sin(M),l.z=t*Math.sin(f),h.push(l.x,l.y,l.z),u.x=e*Math.cos(M),u.y=e*Math.sin(M),b.subVectors(l,u).normalize(),d.push(b.x,b.y,b.z),p.push(m/n),p.push(g/a)}}for(let g=1;g<=a;g++)for(let f=1;f<=n;f++){let m=(n+1)*g+f-1,M=(n+1)*(g-1)+f-1,w=(n+1)*(g-1)+f,x=(n+1)*g+f;c.push(m,M,x),c.push(M,w,x)}this.setIndex(c),this.setAttribute("position",new at(h,3)),this.setAttribute("normal",new at(d,3)),this.setAttribute("uv",new at(p,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radius,e.tube,e.radialSegments,e.tubularSegments,e.arc,e.thetaStart,e.thetaLength)}};function Vn(i){let e={};for(let t in i){e[t]={};for(let a in i[t]){let n=i[t][a];if(Nl(n))n.isRenderTargetTexture?(je("UniformsUtils: Textures of render targets cannot be cloned via cloneUniforms() or mergeUniforms()."),e[t][a]=null):e[t][a]=n.clone();else if(Array.isArray(n))if(Nl(n[0])){let s=[];for(let r=0,o=n.length;r<o;r++)s[r]=n[r].clone();e[t][a]=s}else e[t][a]=n.slice();else e[t][a]=n}}return e}function Yt(i){let e={};for(let t=0;t<i.length;t++){let a=Vn(i[t]);for(let n in a)e[n]=a[n]}return e}function Nl(i){return i&&(i.isColor||i.isMatrix3||i.isMatrix4||i.isVector2||i.isVector3||i.isVector4||i.isTexture||i.isQuaternion)}function Tu(i){let e=[];for(let t=0;t<i.length;t++)e.push(i[t].clone());return e}function Rh(i){let e=i.getRenderTarget();return e===null?i.outputColorSpace:e.isXRRenderTarget===!0?e.texture.colorSpace:st.workingColorSpace}var wd={clone:Vn,merge:Yt},Ru=`void main() {
	gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
}`,Iu=`void main() {
	gl_FragColor = vec4( 1.0, 0.0, 0.0, 1.0 );
}`,$t=class extends pn{constructor(e){super(),this.isShaderMaterial=!0,this.type="ShaderMaterial",this.defines={},this.uniforms={},this.uniformsGroups=[],this.vertexShader=Ru,this.fragmentShader=Iu,this.linewidth=1,this.wireframe=!1,this.wireframeLinewidth=1,this.fog=!1,this.lights=!1,this.clipping=!1,this.forceSinglePass=!0,this.extensions={clipCullDistance:!1,multiDraw:!1},this.defaultAttributeValues={color:[1,1,1],uv:[0,0],uv1:[0,0]},this.index0AttributeName=void 0,this.uniformsNeedUpdate=!1,this.glslVersion=null,e!==void 0&&this.setValues(e)}copy(e){return super.copy(e),this.fragmentShader=e.fragmentShader,this.vertexShader=e.vertexShader,this.uniforms=Vn(e.uniforms),this.uniformsGroups=Tu(e.uniformsGroups),this.defines=Object.assign({},e.defines),this.linewidth=e.linewidth,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.fog=e.fog,this.lights=e.lights,this.clipping=e.clipping,this.extensions=Object.assign({},e.extensions),this.glslVersion=e.glslVersion,this.defaultAttributeValues=Object.assign({},e.defaultAttributeValues),this.index0AttributeName=e.index0AttributeName,this.uniformsNeedUpdate=e.uniformsNeedUpdate,this}toJSON(e){let t=super.toJSON(e);t.glslVersion=this.glslVersion,t.uniforms={};for(let n in this.uniforms){let r=this.uniforms[n].value;r&&r.isTexture?t.uniforms[n]={type:"t",value:r.toJSON(e).uuid}:r&&r.isColor?t.uniforms[n]={type:"c",value:r.getHex()}:r&&r.isVector2?t.uniforms[n]={type:"v2",value:r.toArray()}:r&&r.isVector3?t.uniforms[n]={type:"v3",value:r.toArray()}:r&&r.isVector4?t.uniforms[n]={type:"v4",value:r.toArray()}:r&&r.isMatrix3?t.uniforms[n]={type:"m3",value:r.toArray()}:r&&r.isMatrix4?t.uniforms[n]={type:"m4",value:r.toArray()}:t.uniforms[n]={value:r}}Object.keys(this.defines).length>0&&(t.defines=this.defines),t.vertexShader=this.vertexShader,t.fragmentShader=this.fragmentShader,t.lights=this.lights,t.clipping=this.clipping;let a={};for(let n in this.extensions)this.extensions[n]===!0&&(a[n]=!0);return Object.keys(a).length>0&&(t.extensions=a),t}fromJSON(e,t){if(super.fromJSON(e,t),e.uniforms!==void 0)for(let a in e.uniforms){let n=e.uniforms[a];switch(this.uniforms[a]={},n.type){case"t":this.uniforms[a].value=t[n.value]||null;break;case"c":this.uniforms[a].value=new Ge().setHex(n.value);break;case"v2":this.uniforms[a].value=new oe().fromArray(n.value);break;case"v3":this.uniforms[a].value=new z().fromArray(n.value);break;case"v4":this.uniforms[a].value=new rt().fromArray(n.value);break;case"m3":this.uniforms[a].value=new We().fromArray(n.value);break;case"m4":this.uniforms[a].value=new dt().fromArray(n.value);break;default:this.uniforms[a].value=n.value}}if(e.defines!==void 0&&(this.defines=e.defines),e.vertexShader!==void 0&&(this.vertexShader=e.vertexShader),e.fragmentShader!==void 0&&(this.fragmentShader=e.fragmentShader),e.glslVersion!==void 0&&(this.glslVersion=e.glslVersion),e.extensions!==void 0)for(let a in e.extensions)this.extensions[a]=e.extensions[a];return e.lights!==void 0&&(this.lights=e.lights),e.clipping!==void 0&&(this.clipping=e.clipping),this}},Lr=class extends $t{constructor(e){super(e),this.isRawShaderMaterial=!0,this.type="RawShaderMaterial"}},Ur=class extends pn{constructor(e){super(),this.isMeshStandardMaterial=!0,this.type="MeshStandardMaterial",this.defines={STANDARD:""},this.color=new Ge(16777215),this.roughness=1,this.metalness=0,this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.emissive=new Ge(0),this.emissiveIntensity=1,this.emissiveMap=null,this.bumpMap=null,this.bumpScale=1,this.normalMap=null,this.normalMapType=jo,this.normalScale=new oe(1,1),this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.roughnessMap=null,this.metalnessMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new Ra,this.envMapIntensity=1,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.flatShading=!1,this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.defines={STANDARD:""},this.color.copy(e.color),this.roughness=e.roughness,this.metalness=e.metalness,this.map=e.map,this.lightMap=e.lightMap,this.lightMapIntensity=e.lightMapIntensity,this.aoMap=e.aoMap,this.aoMapIntensity=e.aoMapIntensity,this.emissive.copy(e.emissive),this.emissiveMap=e.emissiveMap,this.emissiveIntensity=e.emissiveIntensity,this.bumpMap=e.bumpMap,this.bumpScale=e.bumpScale,this.normalMap=e.normalMap,this.normalMapType=e.normalMapType,this.normalScale.copy(e.normalScale),this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this.roughnessMap=e.roughnessMap,this.metalnessMap=e.metalnessMap,this.alphaMap=e.alphaMap,this.envMap=e.envMap,this.envMapRotation.copy(e.envMapRotation),this.envMapIntensity=e.envMapIntensity,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.wireframeLinecap=e.wireframeLinecap,this.wireframeLinejoin=e.wireframeLinejoin,this.flatShading=e.flatShading,this.fog=e.fog,this}},Ct=class extends Ur{constructor(e){super(),this.isMeshPhysicalMaterial=!0,this.defines={STANDARD:"",PHYSICAL:""},this.type="MeshPhysicalMaterial",this.anisotropyRotation=0,this.anisotropyMap=null,this.clearcoatMap=null,this.clearcoatRoughness=0,this.clearcoatRoughnessMap=null,this.clearcoatNormalScale=new oe(1,1),this.clearcoatNormalMap=null,this.diffuseRoughnessMap=null,this.ior=1.5,this.iridescenceMap=null,this.iridescenceIOR=1.3,this.iridescenceThicknessMinimum=100,this.iridescenceThicknessMaximum=400,this.iridescenceThicknessMap=null,this.sheenColor=new Ge(0),this.sheenColorMap=null,this.sheenRoughness=1,this.sheenRoughnessMap=null,this.transmissionMap=null,this.thickness=0,this.thicknessMap=null,this.attenuationDistance=1/0,this.attenuationColor=new Ge(1,1,1),this.specularIntensity=1,this.specularIntensityMap=null,this.specularColor=new Ge(1,1,1),this.specularColorMap=null,this._anisotropy=0,this._clearcoat=0,this._diffuseRoughness=0,this._dispersion=0,this._iridescence=0,this._retroreflectivity=0,this._sheen=0,this._transmission=0,this.setValues(e)}get anisotropy(){return this._anisotropy}set anisotropy(e){this._anisotropy>0!=e>0&&this.version++,this._anisotropy=e}get clearcoat(){return this._clearcoat}set clearcoat(e){this._clearcoat>0!=e>0&&this.version++,this._clearcoat=e}get diffuseRoughness(){return this._diffuseRoughness}set diffuseRoughness(e){this._diffuseRoughness>0!=e>0&&this.version++,this._diffuseRoughness=e}get iridescence(){return this._iridescence}set iridescence(e){this._iridescence>0!=e>0&&this.version++,this._iridescence=e}get dispersion(){return this._dispersion}set dispersion(e){this._dispersion>0!=e>0&&this.version++,this._dispersion=e}get reflectivity(){return Qe(2.5*(this.ior-1)/(this.ior+1),0,1)}set reflectivity(e){this.ior=(1+.4*e)/(1-.4*e)}get retroreflectivity(){return this._retroreflectivity}set retroreflectivity(e){this._retroreflectivity>0!=e>0&&this.version++,this._retroreflectivity=e}get sheen(){return this._sheen}set sheen(e){this._sheen>0!=e>0&&this.version++,this._sheen=e}get transmission(){return this._transmission}set transmission(e){this._transmission>0!=e>0&&this.version++,this._transmission=e}get iridescenceThicknessRange(){return ma('MeshPhysicalMaterial: The "iridescenceThicknessRange" property has been replaced by "iridescenceThicknessMinimum" and "iridescenceThicknessMaximum".'),[this.iridescenceThicknessMinimum,this.iridescenceThicknessMaximum]}set iridescenceThicknessRange(e){ma('MeshPhysicalMaterial: The "iridescenceThicknessRange" property has been replaced by "iridescenceThicknessMinimum" and "iridescenceThicknessMaximum".'),this.iridescenceThicknessMinimum=e[0],this.iridescenceThicknessMaximum=e[1]}copy(e){return super.copy(e),this.defines={STANDARD:"",PHYSICAL:""},this.anisotropy=e.anisotropy,this.anisotropyRotation=e.anisotropyRotation,this.anisotropyMap=e.anisotropyMap,this.clearcoat=e.clearcoat,this.clearcoatMap=e.clearcoatMap,this.clearcoatRoughness=e.clearcoatRoughness,this.clearcoatRoughnessMap=e.clearcoatRoughnessMap,this.clearcoatNormalMap=e.clearcoatNormalMap,this.clearcoatNormalScale.copy(e.clearcoatNormalScale),this.diffuseRoughness=e.diffuseRoughness,this.diffuseRoughnessMap=e.diffuseRoughnessMap,this.dispersion=e.dispersion,this.ior=e.ior,this.iridescence=e.iridescence,this.iridescenceMap=e.iridescenceMap,this.iridescenceIOR=e.iridescenceIOR,this.iridescenceThicknessMinimum=e.iridescenceThicknessMinimum,this.iridescenceThicknessMaximum=e.iridescenceThicknessMaximum,this.iridescenceThicknessMap=e.iridescenceThicknessMap,this.retroreflectivity=e.retroreflectivity,this.sheen=e.sheen,this.sheenColor.copy(e.sheenColor),this.sheenColorMap=e.sheenColorMap,this.sheenRoughness=e.sheenRoughness,this.sheenRoughnessMap=e.sheenRoughnessMap,this.transmission=e.transmission,this.transmissionMap=e.transmissionMap,this.thickness=e.thickness,this.thicknessMap=e.thicknessMap,this.attenuationDistance=e.attenuationDistance,this.attenuationColor.copy(e.attenuationColor),this.specularIntensity=e.specularIntensity,this.specularIntensityMap=e.specularIntensityMap,this.specularColor.copy(e.specularColor),this.specularColorMap=e.specularColorMap,this}};var Or=class extends pn{constructor(e){super(),this.isMeshDepthMaterial=!0,this.type="MeshDepthMaterial",this.depthPacking=sd,this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.wireframe=!1,this.wireframeLinewidth=1,this.setValues(e)}copy(e){return super.copy(e),this.depthPacking=e.depthPacking,this.map=e.map,this.alphaMap=e.alphaMap,this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this}},zr=class extends pn{constructor(e){super(),this.isMeshDistanceMaterial=!0,this.type="MeshDistanceMaterial",this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.setValues(e)}copy(e){return super.copy(e),this.map=e.map,this.alphaMap=e.alphaMap,this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this}};function oi(i,e){return!i||i.constructor===e?i:typeof e.BYTES_PER_ELEMENT=="number"?new e(i):Array.prototype.slice.call(i)}function lr(i){return i!==void 0&&i.inTangents!==void 0&&i.outTangents!==void 0}var gn=class{constructor(e,t,a,n){this.parameterPositions=e,this._cachedIndex=0,this.resultBuffer=n!==void 0?n:new t.constructor(a),this.sampleValues=t,this.valueSize=a,this.settings=null,this.DefaultSettings_={}}evaluate(e){let t=this.parameterPositions,a=this._cachedIndex,n=t[a],s=t[a-1];a:{e:{let r;t:{n:if(!(e<n)){for(let o=a+2;;){if(n===void 0){if(e<s)break n;return a=t.length,this._cachedIndex=a,this.copySampleValue_(a-1)}if(a===o)break;if(s=n,n=t[++a],e<n)break e}r=t.length;break t}if(!(e>=s)){let o=t[1];e<o&&(a=2,s=o);for(let c=a-2;;){if(s===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(a===c)break;if(n=s,s=t[--a-1],e>=s)break e}r=a,a=0;break t}break a}for(;a<r;){let o=a+r>>>1;e<t[o]?r=o:a=o+1}if(n=t[a],s=t[a-1],s===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(n===void 0)return a=t.length,this._cachedIndex=a,this.copySampleValue_(a-1)}this._cachedIndex=a,this.intervalChanged_(a,s,n)}return this.interpolate_(a,s,e,n)}getSettings_(){return this.settings||this.DefaultSettings_}copySampleValue_(e){let t=this.resultBuffer,a=this.sampleValues,n=this.valueSize,s=e*n;for(let r=0;r!==n;++r)t[r]=a[s+r];return t}interpolate_(){throw new Error("THREE.Interpolant: Call to abstract method.")}intervalChanged_(){}},Br=class extends gn{constructor(e,t,a,n){super(e,t,a,n),this._weightPrev=-0,this._offsetPrev=-0,this._weightNext=-0,this._offsetNext=-0,this.DefaultSettings_={endingStart:qc,endingEnd:qc}}intervalChanged_(e,t,a){let n=this.parameterPositions,s=e-2,r=e+1,o=n[s],c=n[r];if(o===void 0)switch(this.getSettings_().endingStart){case Xc:s=e,o=2*t-a;break;case Jc:s=n.length-2,o=t+n[s]-n[s+1];break;default:s=e,o=a}if(c===void 0)switch(this.getSettings_().endingEnd){case Xc:r=e,c=2*a-t;break;case Jc:r=1,c=a+n[1]-n[0];break;default:r=e-1,c=t}let h=(a-t)*.5,d=this.valueSize;this._weightPrev=h/(t-o),this._weightNext=h/(c-a),this._offsetPrev=s*d,this._offsetNext=r*d}interpolate_(e,t,a,n){let s=this.resultBuffer,r=this.sampleValues,o=this.valueSize,c=e*o,h=c-o,d=this._offsetPrev,p=this._offsetNext,u=this._weightPrev,l=this._weightNext,b=(a-t)/(n-t),g=b*b,f=g*b,m=-u*f+2*u*g-u*b,M=(1+u)*f+(-1.5-2*u)*g+(-.5+u)*b+1,w=(-1-l)*f+(1.5+l)*g+.5*b,x=l*f-l*g;for(let y=0;y!==o;++y)s[y]=m*r[d+y]+M*r[h+y]+w*r[c+y]+x*r[p+y];return s}},jr=class extends gn{constructor(e,t,a,n){super(e,t,a,n)}interpolate_(e,t,a,n){let s=this.resultBuffer,r=this.sampleValues,o=this.valueSize,c=e*o,h=c-o,d=(a-t)/(n-t),p=1-d;for(let u=0;u!==o;++u)s[u]=r[h+u]*p+r[c+u]*d;return s}},Gr=class extends gn{constructor(e,t,a,n){super(e,t,a,n)}interpolate_(e){return this.copySampleValue_(e-1)}},Hr=class extends gn{interpolate_(e,t,a,n){let s=this.resultBuffer,r=this.sampleValues,o=this.valueSize,c=e*o,h=c-o,d=this.inTangents,p=this.outTangents;if(!d||!p){let b=(a-t)/(n-t),g=1-b;for(let f=0;f!==o;++f)s[f]=r[h+f]*g+r[c+f]*b;return s}let u=o*2,l=e-1;for(let b=0;b!==o;++b){let g=r[h+b],f=r[c+b],m=l*u+b*2,M=p[m],w=p[m+1],x=e*u+b*2,y=d[x],_=d[x+1],v=ku(a,t,M,y,n);s[b]=Sd(v,g,w,_,f)}return s}};function Sd(i,e,t,a,n){let s=1-i;return s*s*s*e+3*s*s*i*t+3*s*i*i*a+i*i*i*n}function Cu(i,e,t,a,n){let s=1-i;return 3*s*s*(t-e)+6*s*i*(a-t)+3*i*i*(n-a)}function ku(i,e,t,a,n){let s=(i-e)/(n-e);for(let r=0;r<8;r++){let o=Sd(s,e,t,a,n)-i;if(Math.abs(o)<1e-10)break;let c=Cu(s,e,t,a,n);if(Math.abs(c)<1e-10)break;s=Math.max(0,Math.min(1,s-o/c))}return s}var oa=class{constructor(e,t,a,n){if(e===void 0)throw new Error("THREE.KeyframeTrack: track name is undefined");if(t===void 0||t.length===0)throw new Error("THREE.KeyframeTrack: no keyframes in track named "+e);this.name=e,this.times=oi(t,this.TimeBufferType),this.values=oi(a,this.ValueBufferType),this.setInterpolation(n||this.DefaultInterpolation)}static toJSON(e){let t=e.constructor,a;if(t.toJSON!==this.toJSON)a=t.toJSON(e);else{a={name:e.name,times:oi(e.times,Array),values:oi(e.values,Array)};let n=e.getInterpolation();n!==e.DefaultInterpolation&&(a.interpolation=n),lr(e.settings)&&(a.settings={inTangents:oi(e.settings.inTangents,Array),outTangents:oi(e.settings.outTangents,Array)})}return a.type=e.ValueTypeName,a}InterpolantFactoryMethodDiscrete(e){return new Gr(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodLinear(e){return new jr(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodSmooth(e){return new Br(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodBezier(e){let t=new Hr(this.times,this.values,this.getValueSize(),e);return this.settings&&(t.inTangents=this.settings.inTangents,t.outTangents=this.settings.outTangents),t}setInterpolation(e){let t;switch(e){case qi:t=this.InterpolantFactoryMethodDiscrete;break;case wr:t=this.InterpolantFactoryMethodLinear;break;case br:t=this.InterpolantFactoryMethodSmooth;break;case Wc:t=this.InterpolantFactoryMethodBezier;break}if(t===void 0){let a="unsupported interpolation for "+this.ValueTypeName+" keyframe track named "+this.name;if(this.createInterpolant===void 0)if(e!==this.DefaultInterpolation)this.setInterpolation(this.DefaultInterpolation);else throw new Error(a);return je("KeyframeTrack:",a),this}return this.createInterpolant=t,this}getInterpolation(){switch(this.createInterpolant){case this.InterpolantFactoryMethodDiscrete:return qi;case this.InterpolantFactoryMethodLinear:return wr;case this.InterpolantFactoryMethodSmooth:return br;case this.InterpolantFactoryMethodBezier:return Wc}}getValueSize(){return this.values.length/this.times.length}shift(e){if(e!==0){let t=this.times;for(let a=0,n=t.length;a!==n;++a)t[a]+=e;lr(this.settings)&&(Fl(this.settings.inTangents,e),Fl(this.settings.outTangents,e))}return this}scale(e){if(e!==1){let t=this.times;for(let a=0,n=t.length;a!==n;++a)t[a]*=e;lr(this.settings)&&(Dl(this.settings.inTangents,e),Dl(this.settings.outTangents,e))}return this}trim(e,t){let a=this.times,n=a.length,s=0,r=n-1;for(;s!==n&&a[s]<e;)++s;for(;r!==-1&&a[r]>t;)--r;if(++r,s!==0||r!==n){s>=r&&(r=Math.max(r,1),s=r-1);let o=this.getValueSize();this.times=a.slice(s,r),this.values=this.values.slice(s*o,r*o)}return this}validate(){let e=!0,t=this.getValueSize();t-Math.floor(t)!==0&&(ze("KeyframeTrack: Invalid value size in track.",this),e=!1);let a=this.times,n=this.values,s=a.length;s===0&&(ze("KeyframeTrack: Track is empty.",this),e=!1);let r=null;for(let o=0;o!==s;o++){let c=a[o];if(typeof c=="number"&&isNaN(c)){ze("KeyframeTrack: Time is not a valid number.",this,o,c),e=!1;break}if(r!==null&&r>c){ze("KeyframeTrack: Out of order keys.",this,o,c,r),e=!1;break}r=c}if(n!==void 0&&kf(n))for(let o=0,c=n.length;o!==c;++o){let h=n[o];if(isNaN(h)){ze("KeyframeTrack: Value is not a valid number.",this,o,h),e=!1;break}}return e}optimize(){let e=this.times.slice(),t=this.values.slice(),a=this.getValueSize(),n=this.getInterpolation()===br,s=e.length-1,r=1;for(let o=1;o<s;++o){let c=!1,h=e[o],d=e[o+1];if(h!==d&&(o!==1||h!==e[0]))if(n)c=!0;else{let p=o*a,u=p-a,l=p+a;for(let b=0;b!==a;++b){let g=t[p+b];if(g!==t[u+b]||g!==t[l+b]){c=!0;break}}}if(c){if(o!==r){e[r]=e[o];let p=o*a,u=r*a;for(let l=0;l!==a;++l)t[u+l]=t[p+l]}++r}}if(s>0){e[r]=e[s];for(let o=s*a,c=r*a,h=0;h!==a;++h)t[c+h]=t[o+h];++r}return r!==e.length?(this.times=e.slice(0,r),this.values=t.slice(0,r*a)):(this.times=e,this.values=t),this}clone(){let e=this.times.slice(),t=this.values.slice(),a=this.constructor,n=new a(this.name,e,t);return n.createInterpolant=this.createInterpolant,lr(this.settings)&&(n.settings={inTangents:this.settings.inTangents.slice(),outTangents:this.settings.outTangents.slice()}),n}};function Fl(i,e){for(let t=0,a=i.length;t!==a;t+=2)i[t]+=e}function Dl(i,e){for(let t=0,a=i.length;t!==a;t+=2)i[t]*=e}oa.prototype.ValueTypeName="";oa.prototype.TimeBufferType=Float32Array;oa.prototype.ValueBufferType=Float32Array;oa.prototype.DefaultInterpolation=wr;var xn=class extends oa{constructor(e,t,a){super(e,t,a)}};xn.prototype.ValueTypeName="bool";xn.prototype.ValueBufferType=Array;xn.prototype.DefaultInterpolation=qi;xn.prototype.InterpolantFactoryMethodLinear=void 0;xn.prototype.InterpolantFactoryMethodSmooth=void 0;var Vr=class extends oa{constructor(e,t,a,n){super(e,t,a,n)}};Vr.prototype.ValueTypeName="color";var Wr=class extends oa{constructor(e,t,a,n){super(e,t,a,n)}};Wr.prototype.ValueTypeName="number";var qr=class extends gn{constructor(e,t,a,n){super(e,t,a,n)}interpolate_(e,t,a,n){let s=this.resultBuffer,r=this.sampleValues,o=this.valueSize,c=(a-t)/(n-t),h=e*o;for(let d=h+o;h!==d;h+=4)zt.slerpFlat(s,0,r,h-o,r,h,c);return s}},bs=class extends oa{constructor(e,t,a,n){super(e,t,a,n)}InterpolantFactoryMethodLinear(e){return new qr(this.times,this.values,this.getValueSize(),e)}};bs.prototype.ValueTypeName="quaternion";bs.prototype.InterpolantFactoryMethodSmooth=void 0;var vn=class extends oa{constructor(e,t,a){super(e,t,a)}};vn.prototype.ValueTypeName="string";vn.prototype.ValueBufferType=Array;vn.prototype.DefaultInterpolation=qi;vn.prototype.InterpolantFactoryMethodLinear=void 0;vn.prototype.InterpolantFactoryMethodSmooth=void 0;var Xr=class extends oa{constructor(e,t,a,n){super(e,t,a,n)}};Xr.prototype.ValueTypeName="vector";var Jr=class{constructor(e,t,a){let n=this,s=!1,r=0,o=0,c,h=[];this.onStart=void 0,this.onLoad=e,this.onProgress=t,this.onError=a,this._abortController=null,this.itemStart=function(d){o++,s===!1&&n.onStart!==void 0&&n.onStart(d,r,o),s=!0},this.itemEnd=function(d){r++,n.onProgress!==void 0&&n.onProgress(d,r,o),r===o&&(s=!1,n.onLoad!==void 0&&n.onLoad())},this.itemError=function(d){n.onError!==void 0&&n.onError(d)},this.resolveURL=function(d){return d=d.normalize("NFC"),c?c(d):d},this.setURLModifier=function(d){return c=d,this},this.addHandler=function(d,p){return h.push(d,p),this},this.removeHandler=function(d){let p=h.indexOf(d);return p!==-1&&h.splice(p,2),this},this.getHandler=function(d){for(let p=0,u=h.length;p<u;p+=2){let l=h[p],b=h[p+1];if(l.global&&(l.lastIndex=0),l.test(d))return b}return null},this.abort=function(){return this.abortController.abort(),this._abortController=null,this}}get abortController(){return this._abortController||(this._abortController=new AbortController),this._abortController}},Ad=new Jr,Kr=class{constructor(e){this.manager=e!==void 0?e:Ad,this.crossOrigin="anonymous",this.withCredentials=!1,this.path="",this.resourcePath="",this.requestHeader={},this.priority="auto",this.cache="default",typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}load(){}loadAsync(e,t){let a=this;return new Promise(function(n,s){a.load(e,n,t,s)})}parse(){}setCrossOrigin(e){return this.crossOrigin=e,this}setWithCredentials(e){return this.withCredentials=e,this}setPath(e){return this.path=e,this}setResourcePath(e){return this.resourcePath=e,this}setRequestHeader(e){return this.requestHeader=e,this}setPriority(e){return this.priority=e,this}setCache(e){return this.cache=e,this}abort(){return this}};Kr.DEFAULT_MATERIAL_NAME="__DEFAULT";var Yr=class extends Nt{static registerNode(e){this.prototype._lightNode=e}constructor(e,t=1){super(),this.isLight=!0,this.type="Light",this.color=new Ge(e),this.intensity=t}copy(e,t){return super.copy(e,t),this.color.copy(e.color),this.intensity=e.intensity,this}toJSON(e){let t=super.toJSON(e);return t.object.color=this.color.getHex(),t.object.intensity=this.intensity,t}};var Vc=new dt,Ll=new z,Ul=new z,Zr=class{constructor(e){this.camera=e,this.intensity=1,this.bias=0,this.biasNode=null,this.filterNode=null,this.shadowNode=null,this.normalBias=0,this.radius=1,this.blurSamples=8,this.mapSize=new oe(512,512),this.mapType=ta,this.map=null,this.mapPass=null,this.matrix=new dt,this.autoUpdate=!0,this.needsUpdate=!1,this._frustum=new mn,this._frameExtents=new oe(1,1),this._viewportCount=1,this._viewports=[new rt(0,0,1,1)]}getViewportCount(){return this._viewportCount}getCamera(){return this.camera}getFrustum(){return this._frustum}updateMatrices(e){let t=this.camera;Ll.setFromMatrixPosition(e.matrixWorld),t.position.copy(Ll),Ul.setFromMatrixPosition(e.target.matrixWorld),t.lookAt(Ul),t.updateMatrixWorld(),this._updateMatrix(t,this.matrix,this._frustum)}_updateMatrix(e,t,a,n){Vc.multiplyMatrices(e.projectionMatrix,e.matrixWorldInverse),a.setFromProjectionMatrix(Vc,e.coordinateSystem,e.reversedDepth);let s=this._frameExtents,r=n?n.z/s.x:1,o=n?n.w/s.y:1,c=n?n.x/s.x:0,h=n?n.y/s.y:0;e.coordinateSystem===bi||e.reversedDepth?t.set(.5*r,0,0,.5*r+c,0,.5*o,0,.5*o+h,0,0,1,0,0,0,0,1):t.set(.5*r,0,0,.5*r+c,0,.5*o,0,.5*o+h,0,0,.5,.5,0,0,0,1),t.multiply(Vc)}getViewport(e){return this._viewports[e]}getFrameExtents(){return this._frameExtents}dispose(){this.map&&this.map.dispose(),this.mapPass&&this.mapPass.dispose()}copy(e){return this.camera=e.camera.clone(),this.intensity=e.intensity,this.bias=e.bias,this.radius=e.radius,this.autoUpdate=e.autoUpdate,this.needsUpdate=e.needsUpdate,this.normalBias=e.normalBias,this.blurSamples=e.blurSamples,this.mapSize.copy(e.mapSize),this.mapType=e.mapType,this.biasNode=e.biasNode,this.filterNode=e.filterNode,this}clone(){return new this.constructor().copy(this)}toJSON(){let e={};return e.intensity=this.intensity,e.bias=this.bias,e.normalBias=this.normalBias,e.radius=this.radius,e.autoUpdate=this.autoUpdate,e.blurSamples=this.blurSamples,e.mapSize=this.mapSize.toArray(),e.mapType=this.mapType,e.camera=this.camera.toJSON(!1).object,delete e.camera.matrix,e}},dr=new z,fr=new zt,Fa=new z,Bn=class extends Nt{constructor(){super(),this.isCamera=!0,this.type="Camera",this.matrixWorldInverse=new dt,this.projectionMatrix=new dt,this.projectionMatrixInverse=new dt,this.coordinateSystem=pa,this._reversedDepth=!1}get reversedDepth(){return this._reversedDepth}copy(e,t){return super.copy(e,t),this.matrixWorldInverse.copy(e.matrixWorldInverse),this.projectionMatrix.copy(e.projectionMatrix),this.projectionMatrixInverse.copy(e.projectionMatrixInverse),this.coordinateSystem=e.coordinateSystem,this}getWorldDirection(e){return super.getWorldDirection(e).negate()}updateMatrixWorld(e){super.updateMatrixWorld(e),this.matrixWorld.decompose(dr,fr,Fa),Fa.x===1&&Fa.y===1&&Fa.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(dr,fr,Fa.set(1,1,1)).invert()}updateWorldMatrix(e,t,a=!1){let n=super.updateWorldMatrix(e,t,a);return this.matrixWorld.decompose(dr,fr,Fa),Fa.x===1&&Fa.y===1&&Fa.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(dr,fr,Fa.set(1,1,1)).invert(),n}clone(){return new this.constructor().copy(this)}},bn=new z,Ol=new oe,zl=new oe,Qt=class extends Bn{constructor(e=50,t=1,a=.1,n=2e3){super(),this.isPerspectiveCamera=!0,this.type="PerspectiveCamera",this.fov=e,this.zoom=1,this.near=a,this.far=n,this.focus=10,this.aspect=t,this.view=null,this.filmGauge=35,this.filmOffset=0,this.updateProjectionMatrix()}copy(e,t){return super.copy(e,t),this.fov=e.fov,this.zoom=e.zoom,this.near=e.near,this.far=e.far,this.focus=e.focus,this.aspect=e.aspect,this.view=e.view===null?null:Object.assign({},e.view),this.filmGauge=e.filmGauge,this.filmOffset=e.filmOffset,this}setFocalLength(e){let t=.5*this.getFilmHeight()/e;this.fov=Sr*2*Math.atan(t),this.updateProjectionMatrix()}getFocalLength(){let e=Math.tan(xc*.5*this.fov);return .5*this.getFilmHeight()/e}getEffectiveFOV(){return Sr*2*Math.atan(Math.tan(xc*.5*this.fov)/this.zoom)}getFilmWidth(){return this.filmGauge*Math.min(this.aspect,1)}getFilmHeight(){return this.filmGauge/Math.max(this.aspect,1)}getViewBounds(e,t,a){bn.set(-1,-1,.5).applyMatrix4(this.projectionMatrixInverse),t.set(bn.x,bn.y).multiplyScalar(-e/bn.z),bn.set(1,1,.5).applyMatrix4(this.projectionMatrixInverse),a.set(bn.x,bn.y).multiplyScalar(-e/bn.z)}getViewSize(e,t){return this.getViewBounds(e,Ol,zl),t.subVectors(zl,Ol)}setViewOffset(e,t,a,n,s,r){this.aspect=e/t,this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=e,this.view.fullHeight=t,this.view.offsetX=a,this.view.offsetY=n,this.view.width=s,this.view.height=r,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let e=this.near,t=e*Math.tan(xc*.5*this.fov)/this.zoom,a=2*t,n=this.aspect*a,s=-.5*n,r=this.view;if(this.view!==null&&this.view.enabled){let c=r.fullWidth,h=r.fullHeight;s+=r.offsetX*n/c,t-=r.offsetY*a/h,n*=r.width/c,a*=r.height/h}let o=this.filmOffset;o!==0&&(s+=e*o/this.getFilmWidth()),this.projectionMatrix.makePerspective(s,s+n,t,t-a,e,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(e){let t=super.toJSON(e);return t.object.fov=this.fov,t.object.zoom=this.zoom,t.object.near=this.near,t.object.far=this.far,t.object.focus=this.focus,t.object.aspect=this.aspect,this.view!==null&&(t.object.view=Object.assign({},this.view)),t.object.filmGauge=this.filmGauge,t.object.filmOffset=this.filmOffset,t}};var jn=class extends Bn{constructor(e=-1,t=1,a=1,n=-1,s=.1,r=2e3){super(),this.isOrthographicCamera=!0,this.type="OrthographicCamera",this.zoom=1,this.view=null,this.left=e,this.right=t,this.top=a,this.bottom=n,this.near=s,this.far=r,this.updateProjectionMatrix()}copy(e,t){return super.copy(e,t),this.left=e.left,this.right=e.right,this.top=e.top,this.bottom=e.bottom,this.near=e.near,this.far=e.far,this.zoom=e.zoom,this.view=e.view===null?null:Object.assign({},e.view),this}setViewOffset(e,t,a,n,s,r){this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=e,this.view.fullHeight=t,this.view.offsetX=a,this.view.offsetY=n,this.view.width=s,this.view.height=r,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let e=(this.right-this.left)/(2*this.zoom),t=(this.top-this.bottom)/(2*this.zoom),a=(this.right+this.left)/2,n=(this.top+this.bottom)/2,s=a-e,r=a+e,o=n+t,c=n-t;if(this.view!==null&&this.view.enabled){let h=(this.right-this.left)/this.view.fullWidth/this.zoom,d=(this.top-this.bottom)/this.view.fullHeight/this.zoom;s+=h*this.view.offsetX,r=s+h*this.view.width,o-=d*this.view.offsetY,c=o-d*this.view.height}this.projectionMatrix.makeOrthographic(s,r,o,c,this.near,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(e){let t=super.toJSON(e);return t.object.zoom=this.zoom,t.object.left=this.left,t.object.right=this.right,t.object.top=this.top,t.object.bottom=this.bottom,t.object.near=this.near,t.object.far=this.far,this.view!==null&&(t.object.view=Object.assign({},this.view)),t}},$c=class extends Zr{constructor(){super(new jn(-5,5,5,-5,.5,500)),this.isDirectionalLightShadow=!0}},ps=class extends Yr{constructor(e,t){super(e,t),this.isDirectionalLight=!0,this.type="DirectionalLight",this.position.copy(Nt.DEFAULT_UP),this.updateMatrix(),this.target=new Nt,this.shadow=new $c}dispose(){super.dispose(),this.shadow.dispose()}copy(e,t){return super.copy(e,t),this.target=e.target.clone(),this.shadow=e.shadow.clone(),this}toJSON(e){let t=super.toJSON(e);return t.object.shadow=this.shadow.toJSON(),t.object.target=this.target.uuid,t}};var _i=class extends It{constructor(){super(),this.isInstancedBufferGeometry=!0,this.type="InstancedBufferGeometry",this.instanceCount=1/0}copy(e){return super.copy(e),this.instanceCount=e.instanceCount,this}toJSON(){let e=super.toJSON();return e.instanceCount=this.instanceCount,e.isInstancedBufferGeometry=!0,e}};var ci=-90,hi=1,wi=class extends Nt{constructor(e,t,a){super(),this.type="CubeCamera",this.renderTarget=a,this.coordinateSystem=null,this.activeMipmapLevel=0;let n=new Qt(ci,hi,e,t);n.layers=this.layers,this.add(n);let s=new Qt(ci,hi,e,t);s.layers=this.layers,this.add(s);let r=new Qt(ci,hi,e,t);r.layers=this.layers,this.add(r);let o=new Qt(ci,hi,e,t);o.layers=this.layers,this.add(o);let c=new Qt(ci,hi,e,t);c.layers=this.layers,this.add(c);let h=new Qt(ci,hi,e,t);h.layers=this.layers,this.add(h)}updateCoordinateSystem(){let e=this.coordinateSystem,t=this.children.concat(),[a,n,s,r,o,c]=t;for(let h of t)this.remove(h);if(e===pa)a.up.set(0,1,0),a.lookAt(1,0,0),n.up.set(0,1,0),n.lookAt(-1,0,0),s.up.set(0,0,-1),s.lookAt(0,1,0),r.up.set(0,0,1),r.lookAt(0,-1,0),o.up.set(0,1,0),o.lookAt(0,0,1),c.up.set(0,1,0),c.lookAt(0,0,-1);else if(e===bi)a.up.set(0,-1,0),a.lookAt(-1,0,0),n.up.set(0,-1,0),n.lookAt(1,0,0),s.up.set(0,0,1),s.lookAt(0,1,0),r.up.set(0,0,-1),r.lookAt(0,-1,0),o.up.set(0,-1,0),o.lookAt(0,0,1),c.up.set(0,-1,0),c.lookAt(0,0,-1);else throw new Error("THREE.CubeCamera.updateCoordinateSystem(): Invalid coordinate system: "+e);for(let h of t)this.add(h),h.updateMatrixWorld()}update(e,t){this.parent===null&&this.updateMatrixWorld();let{renderTarget:a,activeMipmapLevel:n}=this;this.coordinateSystem!==e.coordinateSystem&&(this.coordinateSystem=e.coordinateSystem,this.updateCoordinateSystem());let[s,r,o,c,h,d]=this.children,p=e.getRenderTarget(),u=e.getActiveCubeFace(),l=e.getActiveMipmapLevel(),b=e.xr.enabled;e.xr.enabled=!1;let g=a.texture.mipmapsAutoUpdate;a.texture.mipmapsAutoUpdate=!1;let f=!1;e.isWebGLRenderer===!0?f=e.state.buffers.depth.getReversed():f=e.reversedDepthBuffer,e.setRenderTarget(a,0,n),f&&e.autoClear===!1&&e.clearDepth(),e.render(t,s),e.setRenderTarget(a,1,n),f&&e.autoClear===!1&&e.clearDepth(),e.render(t,r),e.setRenderTarget(a,2,n),f&&e.autoClear===!1&&e.clearDepth(),e.render(t,o),e.setRenderTarget(a,3,n),f&&e.autoClear===!1&&e.clearDepth(),e.render(t,c),e.setRenderTarget(a,4,n),f&&e.autoClear===!1&&e.clearDepth(),e.render(t,h),a.texture.mipmapsAutoUpdate=g,e.setRenderTarget(a,5,n),f&&e.autoClear===!1&&e.clearDepth(),e.render(t,d),e.setRenderTarget(p,u,l),e.xr.enabled=b,a.texture.needsPMREMUpdate=!0}},Qr=class extends Qt{constructor(e=[]){super(),this.isArrayCamera=!0,this.isMultiViewCamera=!1,this.cameras=e,this.perCameraFrustumCulled=!1}};var Ih="\\[\\]\\.:\\/",Pu=new RegExp("["+Ih+"]","g"),Ch="[^"+Ih+"]",Nu="[^"+Ih.replace("\\.","")+"]",Fu=/((?:WC+[\/:])*)/.source.replace("WC",Ch),Du=/(WCOD+)?/.source.replace("WCOD",Nu),Lu=/(?:\.(WC+)(?:\[(.+)\])?)?/.source.replace("WC",Ch),Uu=/\.(WC+)(?:\[(.+)\])?/.source.replace("WC",Ch),Ou=new RegExp("^"+Fu+Du+Lu+Uu+"$"),zu=["material","materials","bones","map"],ur=["__proto__","constructor","prototype"],eh=class{constructor(e,t,a){let n=a||yt.parseTrackName(t);this._targetGroup=e,this._bindings=e.subscribe_(t,n)}getValue(e,t){this.bind();let a=this._targetGroup.nCachedObjects_,n=this._bindings[a];n!==void 0&&n.getValue(e,t)}setValue(e,t){let a=this._bindings;for(let n=this._targetGroup.nCachedObjects_,s=a.length;n!==s;++n)a[n].setValue(e,t)}bind(){let e=this._bindings;for(let t=this._targetGroup.nCachedObjects_,a=e.length;t!==a;++t)e[t].bind()}unbind(){let e=this._bindings;for(let t=this._targetGroup.nCachedObjects_,a=e.length;t!==a;++t)e[t].unbind()}},yt=class i{constructor(e,t,a){this.path=t,this.parsedPath=a||i.parseTrackName(t),this.node=i.findNode(e,this.parsedPath.nodeName),this.rootNode=e,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}static create(e,t,a){return e&&e.isAnimationObjectGroup?new i.Composite(e,t,a):new i(e,t,a)}static sanitizeNodeName(e){return e.replace(/\s/g,"_").replace(Pu,"")}static parseTrackName(e){let t=Ou.exec(e);if(t===null)throw new Error("THREE.PropertyBinding: Cannot parse trackName: "+e);let a={nodeName:t[2],objectName:t[3],objectIndex:t[4],propertyName:t[5],propertyIndex:t[6]},n=a.nodeName&&a.nodeName.lastIndexOf(".");if(n!==void 0&&n!==-1){let s=a.nodeName.substring(n+1);zu.indexOf(s)!==-1&&(a.nodeName=a.nodeName.substring(0,n),a.objectName=s)}if(a.propertyName===null||a.propertyName.length===0)throw new Error("THREE.PropertyBinding: can not parse propertyName from trackName: "+e);return a}static findNode(e,t){if(t===void 0||t===""||t==="."||t===-1||t===e.name||t===e.uuid)return e;if(e.skeleton){let a=e.skeleton.getBoneByName(t);if(a!==void 0)return a}if(e.children){let a=function(s){for(let r=0;r<s.length;r++){let o=s[r];if(o.name===t||o.uuid===t)return o;let c=a(o.children);if(c)return c}return null},n=a(e.children);if(n)return n}return null}_getValue_unavailable(){}_setValue_unavailable(){}_getValue_direct(e,t){e[t]=this.targetObject[this.propertyName]}_getValue_array(e,t){let a=this.resolvedProperty;for(let n=0,s=a.length;n!==s;++n)e[t++]=a[n]}_getValue_arrayElement(e,t){e[t]=this.resolvedProperty[this.propertyIndex]}_getValue_toArray(e,t){this.resolvedProperty.toArray(e,t)}_setValue_direct(e,t){this.targetObject[this.propertyName]=e[t]}_setValue_direct_setNeedsUpdate(e,t){this.targetObject[this.propertyName]=e[t],this.targetObject.needsUpdate=!0}_setValue_direct_setMatrixWorldNeedsUpdate(e,t){this.targetObject[this.propertyName]=e[t],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_array(e,t){let a=this.resolvedProperty;for(let n=0,s=a.length;n!==s;++n)a[n]=e[t++]}_setValue_array_setNeedsUpdate(e,t){let a=this.resolvedProperty;for(let n=0,s=a.length;n!==s;++n)a[n]=e[t++];this.targetObject.needsUpdate=!0}_setValue_array_setMatrixWorldNeedsUpdate(e,t){let a=this.resolvedProperty;for(let n=0,s=a.length;n!==s;++n)a[n]=e[t++];this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_arrayElement(e,t){this.resolvedProperty[this.propertyIndex]=e[t]}_setValue_arrayElement_setNeedsUpdate(e,t){this.resolvedProperty[this.propertyIndex]=e[t],this.targetObject.needsUpdate=!0}_setValue_arrayElement_setMatrixWorldNeedsUpdate(e,t){this.resolvedProperty[this.propertyIndex]=e[t],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_fromArray(e,t){this.resolvedProperty.fromArray(e,t)}_setValue_fromArray_setNeedsUpdate(e,t){this.resolvedProperty.fromArray(e,t),this.targetObject.needsUpdate=!0}_setValue_fromArray_setMatrixWorldNeedsUpdate(e,t){this.resolvedProperty.fromArray(e,t),this.targetObject.matrixWorldNeedsUpdate=!0}_getValue_unbound(e,t){this.bind(),this.getValue(e,t)}_setValue_unbound(e,t){this.bind(),this.setValue(e,t)}bind(){let e=this.node,t=this.parsedPath,a=t.objectName,n=t.propertyName,s=t.propertyIndex;if(e||(e=i.findNode(this.rootNode,t.nodeName),this.node=e),this.getValue=this._getValue_unavailable,this.setValue=this._setValue_unavailable,!e){je("PropertyBinding: No target node found for track: "+this.path+".");return}if(ur.includes(a)||ur.includes(t.objectIndex)||ur.includes(n)||ur.includes(s)){ze("PropertyBinding: Can not bind to unsafe property for track: "+this.path+".");return}if(a){let h=t.objectIndex;switch(a){case"materials":if(!e.material){ze("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!e.material.materials){ze("PropertyBinding: Can not bind to material.materials as node.material does not have a materials array.",this);return}e=e.material.materials;break;case"bones":if(!e.skeleton){ze("PropertyBinding: Can not bind to bones as node does not have a skeleton.",this);return}e=e.skeleton.bones;for(let d=0;d<e.length;d++)if(e[d].name===h){h=d;break}break;case"map":if("map"in e){e=e.map;break}if(!e.material){ze("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!e.material.map){ze("PropertyBinding: Can not bind to material.map as node.material does not have a map.",this);return}e=e.material.map;break;default:if(e[a]===void 0){ze("PropertyBinding: Can not bind to objectName of node undefined.",this);return}e=e[a]}if(h!==void 0){if(e[h]===void 0){ze("PropertyBinding: Trying to bind to objectIndex of objectName, but is undefined.",this,e);return}e=e[h]}}let r=e[n];if(r===void 0){let h=t.nodeName;ze("PropertyBinding: Trying to update property for track: "+h+"."+n+" but it wasn't found.",e);return}let o=this.Versioning.None;this.targetObject=e,e.isMaterial===!0?o=this.Versioning.NeedsUpdate:e.isObject3D===!0&&(o=this.Versioning.MatrixWorldNeedsUpdate);let c=this.BindingType.Direct;if(s!==void 0){if(n==="morphTargetInfluences"){if(!e.geometry){ze("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.",this);return}if(!e.geometry.morphAttributes){ze("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.morphAttributes.",this);return}e.morphTargetDictionary[s]!==void 0&&(s=e.morphTargetDictionary[s])}if(r[s]===void 0){ze("PropertyBinding: Trying to update property index for track: "+this.path+" but it wasn't found.",e);return}c=this.BindingType.ArrayElement,this.resolvedProperty=r,this.propertyIndex=s}else r.fromArray!==void 0&&r.toArray!==void 0?(c=this.BindingType.HasFromToArray,this.resolvedProperty=r):Array.isArray(r)?(c=this.BindingType.EntireArray,this.resolvedProperty=r):this.propertyName=n;this.getValue=this.GetterByBindingType[c],this.setValue=this.SetterByBindingTypeAndVersioning[c][o]}unbind(){this.node=null,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}};yt.Composite=eh;yt.prototype.BindingType={Direct:0,EntireArray:1,ArrayElement:2,HasFromToArray:3};yt.prototype.Versioning={None:0,NeedsUpdate:1,MatrixWorldNeedsUpdate:2};yt.prototype.GetterByBindingType=[yt.prototype._getValue_direct,yt.prototype._getValue_array,yt.prototype._getValue_arrayElement,yt.prototype._getValue_toArray];yt.prototype.SetterByBindingTypeAndVersioning=[[yt.prototype._setValue_direct,yt.prototype._setValue_direct_setNeedsUpdate,yt.prototype._setValue_direct_setMatrixWorldNeedsUpdate],[yt.prototype._setValue_array,yt.prototype._setValue_array_setNeedsUpdate,yt.prototype._setValue_array_setMatrixWorldNeedsUpdate],[yt.prototype._setValue_arrayElement,yt.prototype._setValue_arrayElement_setNeedsUpdate,yt.prototype._setValue_arrayElement_setMatrixWorldNeedsUpdate],[yt.prototype._setValue_fromArray,yt.prototype._setValue_fromArray_setNeedsUpdate,yt.prototype._setValue_fromArray_setMatrixWorldNeedsUpdate]];var sx=new Float32Array(1);var th=class{static{this.prototype.isMatrix2=!0}constructor(e,t,a,n){this.elements=[1,0,0,1],e!==void 0&&this.set(e,t,a,n)}identity(){return this.set(1,0,0,1),this}fromArray(e,t=0){for(let a=0;a<4;a++)this.elements[a]=e[a+t];return this}set(e,t,a,n){let s=this.elements;return s[0]=e,s[2]=t,s[1]=a,s[3]=n,this}};function kh(i,e,t,a){let n=Bu(a);switch(t){case Mh:return i*e;case ro:return i*e/n.components*n.byteLength;case oo:return i*e/n.components*n.byteLength;case wn:return i*e*2/n.components*n.byteLength;case co:return i*e*2/n.components*n.byteLength;case _h:return i*e*3/n.components*n.byteLength;case da:return i*e*4/n.components*n.byteLength;case ho:return i*e*4/n.components*n.byteLength;case vs:case ys:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*8;case Ms:case _s:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*16;case fo:case bo:return Math.max(i,16)*Math.max(e,8)/4;case lo:case uo:return Math.max(i,8)*Math.max(e,8)/2;case po:case mo:case xo:case vo:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*8;case go:case ws:case yo:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*16;case Mo:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*16;case _o:return Math.floor((i+4)/5)*Math.floor((e+3)/4)*16;case wo:return Math.floor((i+4)/5)*Math.floor((e+4)/5)*16;case So:return Math.floor((i+5)/6)*Math.floor((e+4)/5)*16;case Ao:return Math.floor((i+5)/6)*Math.floor((e+5)/6)*16;case Eo:return Math.floor((i+7)/8)*Math.floor((e+4)/5)*16;case To:return Math.floor((i+7)/8)*Math.floor((e+5)/6)*16;case Ro:return Math.floor((i+7)/8)*Math.floor((e+7)/8)*16;case Io:return Math.floor((i+9)/10)*Math.floor((e+4)/5)*16;case Co:return Math.floor((i+9)/10)*Math.floor((e+5)/6)*16;case ko:return Math.floor((i+9)/10)*Math.floor((e+7)/8)*16;case Po:return Math.floor((i+9)/10)*Math.floor((e+9)/10)*16;case No:return Math.floor((i+11)/12)*Math.floor((e+9)/10)*16;case Fo:return Math.floor((i+11)/12)*Math.floor((e+11)/12)*16;case Do:case Lo:case Uo:return Math.ceil(i/4)*Math.ceil(e/4)*16;case Oo:case zo:return Math.ceil(i/4)*Math.ceil(e/4)*8;case Ss:case Bo:return Math.ceil(i/4)*Math.ceil(e/4)*16}throw new Error(`Unable to determine texture byte length for ${t} format.`)}function Bu(i){switch(i){case ta:case gh:return{byteLength:1,components:1};case Ti:case xh:case la:return{byteLength:2,components:1};case io:case so:return{byteLength:2,components:4};case ca:case no:case ha:return{byteLength:4,components:1};case vh:case yh:return{byteLength:4,components:3}}throw new Error(`THREE.TextureUtils: Unknown texture type ${i}.`)}typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("register",{detail:{revision:"188"}}));typeof window<"u"&&(window.__THREE__?je("WARNING: Multiple instances of Three.js being imported."):window.__THREE__="188");function Xd(){let i=null,e=!1,t=null,a=null;function n(s,r){a=i.requestAnimationFrame(n),t(s,r)}return{start:function(){e!==!0&&t!==null&&i!==null&&(a=i.requestAnimationFrame(n),e=!0)},stop:function(){i!==null&&i.cancelAnimationFrame(a),e=!1},setAnimationLoop:function(s){t=s},setContext:function(s){i=s}}}function Gu(i){let e=new WeakMap;function t(c,h){let d=c.array,p=c.usage,u=d.byteLength,l=i.createBuffer();i.bindBuffer(h,l),i.bufferData(h,d,p),c.onUploadCallback();let b;if(d instanceof Float32Array)b=i.FLOAT;else if(typeof Float16Array<"u"&&d instanceof Float16Array)b=i.HALF_FLOAT;else if(d instanceof Uint16Array)b=i.UNSIGNED_SHORT;else if(d instanceof Int16Array)b=i.SHORT;else if(d instanceof Uint32Array)b=i.UNSIGNED_INT;else if(d instanceof Int32Array)b=i.INT;else if(d instanceof Int8Array)b=i.BYTE;else if(d instanceof Uint8Array)b=i.UNSIGNED_BYTE;else if(d instanceof Uint8ClampedArray)b=i.UNSIGNED_BYTE;else throw new Error("THREE.WebGLAttributes: Unsupported buffer data format: "+d);return{buffer:l,type:b,bytesPerElement:d.BYTES_PER_ELEMENT,version:c.version,size:u}}function a(c,h,d){let p=h.array,u=h.updateRanges;if(i.bindBuffer(d,c),u.length===0)i.bufferSubData(d,0,p);else{u.sort(n);let l=0;for(let b=1;b<u.length;b++){let g=u[l],f=u[b];f.start<=g.start+g.count+1?g.count=Math.max(g.count,f.start+f.count-g.start):(++l,u[l]=f)}u.length=l+1;for(let b=0,g=u.length;b<g;b++){let f=u[b];i.bufferSubData(d,f.start*p.BYTES_PER_ELEMENT,p,f.start,f.count)}h.clearUpdateRanges()}h.onUploadCallback()}function n(c,h){return c.start-h.start}function s(c){return c.isInterleavedBufferAttribute&&(c=c.data),e.get(c)}function r(c){c.isInterleavedBufferAttribute&&(c=c.data);let h=e.get(c);h&&(i.deleteBuffer(h.buffer),e.delete(c))}function o(c,h){if(c.isInterleavedBufferAttribute&&(c=c.data),c.isGLBufferAttribute){let p=e.get(c);(!p||p.version<c.version)&&e.set(c,{buffer:c.buffer,type:c.type,bytesPerElement:c.elementSize,version:c.version});return}let d=e.get(c);if(d===void 0)e.set(c,t(c,h));else if(d.version<c.version){if(d.size!==c.array.byteLength)throw new Error("THREE.WebGLAttributes: The size of the buffer attribute's array buffer does not match the original size. Resizing buffer attributes is not supported.");a(d.buffer,c,h),d.version=c.version}}return{get:s,remove:r,update:o}}var Hu=`#ifdef USE_ALPHAHASH
	if ( diffuseColor.a < getAlphaHashThreshold( vPosition ) ) discard;
#endif`,Vu=`#ifdef USE_ALPHAHASH
	const float ALPHA_HASH_SCALE = 0.05;
	float hash2D( vec2 value ) {
		return fract( 1.0e4 * sin( 17.0 * value.x + 0.1 * value.y ) * ( 0.1 + abs( sin( 13.0 * value.y + value.x ) ) ) );
	}
	float hash3D( vec3 value ) {
		return hash2D( vec2( hash2D( value.xy ), value.z ) );
	}
	float getAlphaHashThreshold( vec3 position ) {
		float maxDeriv = max(
			length( dFdx( position.xyz ) ),
			length( dFdy( position.xyz ) )
		);
		float pixScale = 1.0 / ( ALPHA_HASH_SCALE * maxDeriv );
		vec2 pixScales = vec2(
			exp2( floor( log2( pixScale ) ) ),
			exp2( ceil( log2( pixScale ) ) )
		);
		vec2 alpha = vec2(
			hash3D( floor( pixScales.x * position.xyz ) ),
			hash3D( floor( pixScales.y * position.xyz ) )
		);
		float lerpFactor = fract( log2( pixScale ) );
		float x = ( 1.0 - lerpFactor ) * alpha.x + lerpFactor * alpha.y;
		float a = min( lerpFactor, 1.0 - lerpFactor );
		vec3 cases = vec3(
			x * x / ( 2.0 * a * ( 1.0 - a ) ),
			( x - 0.5 * a ) / ( 1.0 - a ),
			1.0 - ( ( 1.0 - x ) * ( 1.0 - x ) / ( 2.0 * a * ( 1.0 - a ) ) )
		);
		float threshold = ( x < ( 1.0 - a ) )
			? ( ( x < a ) ? cases.x : cases.y )
			: cases.z;
		return clamp( threshold , 1.0e-6, 1.0 );
	}
#endif`,Wu=`#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, vAlphaMapUv ).g;
#endif`,qu=`#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,Xu=`#ifdef USE_ALPHATEST
	#ifdef ALPHA_TO_COVERAGE
	diffuseColor.a = smoothstep( alphaTest, alphaTest + fwidth( diffuseColor.a ), diffuseColor.a );
	if ( diffuseColor.a == 0.0 ) discard;
	#else
	if ( diffuseColor.a < alphaTest ) discard;
	#endif
#endif`,Ju=`#ifdef USE_ALPHATEST
	uniform float alphaTest;
#endif`,Ku=`#ifdef USE_AOMAP
	float ambientOcclusion = ( texture2D( aoMap, vAoMapUv ).r - 1.0 ) * aoMapIntensity + 1.0;
	#if defined( STANDARD )
		reflectedLight.indirectDiffuse *= computeMultiBounceOcclusion( ambientOcclusion, material.diffuseContribution );
	#else
		reflectedLight.indirectDiffuse *= ambientOcclusion;
	#endif
	#if defined( USE_CLEARCOAT ) 
		clearcoatSpecularIndirect *= computeSpecularOcclusion( saturate( dot( geometryClearcoatNormal, geometryViewDir ) ), ambientOcclusion, material.clearcoatRoughness );
	#endif
	#if defined( USE_SHEEN ) 
		sheenSpecularIndirect *= ambientOcclusion;
	#endif
	#if defined( STANDARD )
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		float specularOcclusion = computeSpecularOcclusion( dotNV, ambientOcclusion, material.roughness );
		reflectedLight.indirectSpecular *= computeMultiBounceOcclusion( specularOcclusion, material.specularColorBlended );
	#endif
#endif`,Yu=`#ifdef USE_AOMAP
	uniform sampler2D aoMap;
	uniform float aoMapIntensity;
#endif`,Zu=`#ifdef USE_BATCHING
	#if ! defined( GL_ANGLE_multi_draw )
	#define gl_DrawID _gl_DrawID
	uniform int _gl_DrawID;
	#endif
	uniform highp sampler2D batchingTexture;
	uniform highp usampler2D batchingIdTexture;
	mat4 getBatchingMatrix( const in float i ) {
		int size = textureSize( batchingTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( batchingTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( batchingTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( batchingTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( batchingTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
	float getIndirectIndex( const in int i ) {
		int size = textureSize( batchingIdTexture, 0 ).x;
		int x = i % size;
		int y = i / size;
		return float( texelFetch( batchingIdTexture, ivec2( x, y ), 0 ).r );
	}
#endif
#ifdef USE_BATCHING_COLOR
	uniform sampler2D batchingColorTexture;
	vec4 getBatchingColor( const in float i ) {
		int size = textureSize( batchingColorTexture, 0 ).x;
		int j = int( i );
		int x = j % size;
		int y = j / size;
		return texelFetch( batchingColorTexture, ivec2( x, y ), 0 );
	}
#endif`,Qu=`#ifdef USE_BATCHING
	mat4 batchingMatrix = getBatchingMatrix( getIndirectIndex( gl_DrawID ) );
#endif`,$u=`vec3 transformed = vec3( position );
#ifdef USE_ALPHAHASH
	vPosition = vec3( position );
#endif`,eb=`vec3 objectNormal = vec3( normal );
#ifdef USE_TANGENT
	vec3 objectTangent = vec3( tangent.xyz );
#endif`,tb=`float G_BlinnPhong_Implicit( ) {
	return 0.25;
}
float D_BlinnPhong( const in float shininess, const in float dotNH ) {
	return RECIPROCAL_PI * ( shininess * 0.5 + 1.0 ) * pow( dotNH, shininess );
}
vec3 BRDF_BlinnPhong( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 specularColor, const in float shininess ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( specularColor, 1.0, dotVH );
	float G = G_BlinnPhong_Implicit( );
	float D = D_BlinnPhong( shininess, dotNH );
	return F * ( G * D );
} // validated`,ab=`#ifdef USE_IRIDESCENCE
	const mat3 XYZ_TO_REC709 = mat3(
		 3.2404542, -0.9692660,  0.0556434,
		-1.5371385,  1.8760108, -0.2040259,
		-0.4985314,  0.0415560,  1.0572252
	);
	vec3 Fresnel0ToIor( vec3 fresnel0 ) {
		vec3 sqrtF0 = sqrt( fresnel0 );
		return ( vec3( 1.0 ) + sqrtF0 ) / ( vec3( 1.0 ) - sqrtF0 );
	}
	vec3 IorToFresnel0( vec3 transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - vec3( incidentIor ) ) / ( transmittedIor + vec3( incidentIor ) ) );
	}
	float IorToFresnel0( float transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - incidentIor ) / ( transmittedIor + incidentIor ));
	}
	vec3 evalSensitivity( float OPD, vec3 shift ) {
		float phase = 2.0 * PI * OPD * 1.0e-9;
		vec3 val = vec3( 5.4856e-13, 4.4201e-13, 5.2481e-13 );
		vec3 pos = vec3( 1.6810e+06, 1.7953e+06, 2.2084e+06 );
		vec3 var = vec3( 4.3278e+09, 9.3046e+09, 6.6121e+09 );
		vec3 xyz = val * sqrt( 2.0 * PI * var ) * cos( pos * phase + shift ) * exp( - pow2( phase ) * var );
		xyz.x += 9.7470e-14 * sqrt( 2.0 * PI * 4.5282e+09 ) * cos( 2.2399e+06 * phase + shift[ 0 ] ) * exp( - 4.5282e+09 * pow2( phase ) );
		xyz /= 1.0685e-7;
		vec3 rgb = XYZ_TO_REC709 * xyz;
		return rgb;
	}
	vec3 evalIridescence( float outsideIOR, float eta2, float cosTheta1, float thinFilmThickness, vec3 baseF0 ) {
		vec3 I;
		float iridescenceIOR = mix( outsideIOR, eta2, smoothstep( 0.0, 0.03, thinFilmThickness ) );
		float sinTheta2Sq = pow2( outsideIOR / iridescenceIOR ) * ( 1.0 - pow2( cosTheta1 ) );
		float cosTheta2Sq = 1.0 - sinTheta2Sq;
		if ( cosTheta2Sq < 0.0 ) {
			return vec3( 1.0 );
		}
		float cosTheta2 = sqrt( cosTheta2Sq );
		float R0 = IorToFresnel0( iridescenceIOR, outsideIOR );
		float R12 = F_Schlick( R0, 1.0, cosTheta1 );
		float T121 = 1.0 - R12;
		float phi12 = 0.0;
		if ( iridescenceIOR < outsideIOR ) phi12 = PI;
		float phi21 = PI - phi12;
		vec3 baseIOR = Fresnel0ToIor( clamp( baseF0, 0.0, 0.9999 ) );		vec3 R1 = IorToFresnel0( baseIOR, iridescenceIOR );
		vec3 R23 = F_Schlick( R1, 1.0, cosTheta2 );
		vec3 phi23 = vec3( 0.0 );
		if ( baseIOR[ 0 ] < iridescenceIOR ) phi23[ 0 ] = PI;
		if ( baseIOR[ 1 ] < iridescenceIOR ) phi23[ 1 ] = PI;
		if ( baseIOR[ 2 ] < iridescenceIOR ) phi23[ 2 ] = PI;
		float OPD = 2.0 * iridescenceIOR * thinFilmThickness * cosTheta2;
		vec3 phi = vec3( phi21 ) + phi23;
		vec3 R123 = clamp( R12 * R23, 1e-5, 0.9999 );
		vec3 r123 = sqrt( R123 );
		vec3 Rs = pow2( T121 ) * R23 / ( vec3( 1.0 ) - R123 );
		vec3 C0 = R12 + Rs;
		I = C0;
		vec3 Cm = Rs - T121;
		for ( int m = 1; m <= 2; ++ m ) {
			Cm *= r123;
			vec3 Sm = 2.0 * evalSensitivity( float( m ) * OPD, float( m ) * phi );
			I += Cm * Sm;
		}
		return max( I, vec3( 0.0 ) );
	}
#endif`,nb=`#ifdef USE_BUMPMAP
	uniform sampler2D bumpMap;
	uniform float bumpScale;
	vec2 dHdxy_fwd() {
		vec2 dSTdx = dFdx( vBumpMapUv );
		vec2 dSTdy = dFdy( vBumpMapUv );
		float Hll = bumpScale * texture2D( bumpMap, vBumpMapUv ).x;
		float dBx = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdx ).x - Hll;
		float dBy = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdy ).x - Hll;
		return vec2( dBx, dBy );
	}
	vec3 perturbNormalArb( vec3 surf_pos, vec3 surf_norm, vec2 dHdxy, float faceDirection ) {
		vec3 vSigmaX = normalize( dFdx( surf_pos.xyz ) );
		vec3 vSigmaY = normalize( dFdy( surf_pos.xyz ) );
		vec3 vN = surf_norm;
		vec3 R1 = cross( vSigmaY, vN );
		vec3 R2 = cross( vN, vSigmaX );
		float fDet = dot( vSigmaX, R1 ) * faceDirection;
		vec3 vGrad = sign( fDet ) * ( dHdxy.x * R1 + dHdxy.y * R2 );
		return normalize( abs( fDet ) * surf_norm - vGrad );
	}
#endif`,ib=`#if NUM_CLIPPING_PLANES > 0
	vec4 plane;
	#ifdef ALPHA_TO_COVERAGE
		float distanceToPlane, distanceGradient;
		float clipOpacity = 1.0;
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
			distanceGradient = fwidth( distanceToPlane ) / 2.0;
			clipOpacity *= smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			if ( clipOpacity == 0.0 ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			float unionClipOpacity = 1.0;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
				distanceGradient = fwidth( distanceToPlane ) / 2.0;
				unionClipOpacity *= 1.0 - smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			}
			#pragma unroll_loop_end
			clipOpacity *= 1.0 - unionClipOpacity;
		#endif
		diffuseColor.a *= clipOpacity;
		if ( diffuseColor.a == 0.0 ) discard;
	#else
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			if ( dot( vClipPosition, plane.xyz ) > plane.w ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			bool clipped = true;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				clipped = ( dot( vClipPosition, plane.xyz ) > plane.w ) && clipped;
			}
			#pragma unroll_loop_end
			if ( clipped ) discard;
		#endif
	#endif
#endif`,sb=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
	uniform vec4 clippingPlanes[ NUM_CLIPPING_PLANES ];
#endif`,rb=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
#endif`,ob=`#if NUM_CLIPPING_PLANES > 0
	vClipPosition = - mvPosition.xyz;
#endif`,cb=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )
	diffuseColor *= vColor;
#endif`,hb=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#endif`,lb=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	varying vec4 vColor;
#endif`,db=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	vColor = vec4( 1.0 );
#endif
#ifdef USE_COLOR_ALPHA
	vColor *= color;
#elif defined( USE_COLOR )
	vColor.rgb *= color;
#endif
#ifdef USE_INSTANCING_COLOR
	vColor.rgb *= instanceColor.rgb;
#endif
#ifdef USE_BATCHING_COLOR
	vColor *= getBatchingColor( getIndirectIndex( gl_DrawID ) );
#endif`,fb=`#define PI 3.141592653589793
#define PI2 6.283185307179586
#define PI_HALF 1.5707963267948966
#define RECIPROCAL_PI 0.3183098861837907
#define RECIPROCAL_PI2 0.15915494309189535
#define EPSILON 1e-6
#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
#define whiteComplement( a ) ( 1.0 - saturate( a ) )
float pow2( const in float x ) { return x*x; }
vec3 pow2( const in vec3 x ) { return x*x; }
float pow3( const in float x ) { return x*x*x; }
float pow4( const in float x ) { float x2 = x*x; return x2*x2; }
float max3( const in vec3 v ) { return max( max( v.x, v.y ), v.z ); }
float average( const in vec3 v ) { return dot( v, vec3( 0.3333333 ) ); }
highp float rand( const in vec2 uv ) {
	const highp float a = 12.9898, b = 78.233, c = 43758.5453;
	highp float dt = dot( uv.xy, vec2( a,b ) ), sn = mod( dt, PI );
	return fract( sin( sn ) * c );
}
#ifdef HIGH_PRECISION
	float precisionSafeLength( vec3 v ) { return length( v ); }
#else
	float precisionSafeLength( vec3 v ) {
		float maxComponent = max3( abs( v ) );
		return length( v / maxComponent ) * maxComponent;
	}
#endif
struct IncidentLight {
	vec3 color;
	vec3 direction;
	bool visible;
};
struct ReflectedLight {
	vec3 directDiffuse;
	vec3 directSpecular;
	vec3 indirectDiffuse;
	vec3 indirectSpecular;
};
#ifdef USE_ALPHAHASH
	varying vec3 vPosition;
#endif
vec3 transformDirection( in vec3 dir, in mat4 matrix ) {
	return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );
}
#define inverseTransformDirection transformDirectionByInverseViewMatrix
vec3 transformNormalByInverseViewMatrix( in vec3 normal, in mat4 viewMatrix ) {
	return normalize( ( vec4( normal, 0.0 ) * viewMatrix ).xyz );
}
vec3 transformDirectionByInverseViewMatrix( in vec3 dir, in mat4 viewMatrix ) {
	return normalize( ( vec4( dir, 0.0 ) * viewMatrix ).xyz );
}
bool isPerspectiveMatrix( mat4 m ) {
	return m[ 2 ][ 3 ] == - 1.0;
}
vec2 equirectUv( in vec3 dir ) {
	float u = atan( dir.z, dir.x ) * RECIPROCAL_PI2 + 0.5;
	float v = asin( clamp( dir.y, - 1.0, 1.0 ) ) * RECIPROCAL_PI + 0.5;
	return vec2( u, v );
}
vec3 BRDF_Lambert( const in vec3 diffuseColor ) {
	return RECIPROCAL_PI * diffuseColor;
}
vec3 F_Schlick( const in vec3 f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
}
float F_Schlick( const in float f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
} // validated`,ub=`vec3 transformedNormal = objectNormal;
#ifdef USE_TANGENT
	vec3 transformedTangent = objectTangent;
#endif
#ifdef USE_BATCHING
	mat3 bm = mat3( batchingMatrix );
	transformedNormal /= vec3( dot( bm[ 0 ], bm[ 0 ] ), dot( bm[ 1 ], bm[ 1 ] ), dot( bm[ 2 ], bm[ 2 ] ) );
	transformedNormal = bm * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = bm * transformedTangent;
	#endif
#endif
#ifdef USE_INSTANCING
	mat3 im = mat3( instanceMatrix );
	transformedNormal /= vec3( dot( im[ 0 ], im[ 0 ] ), dot( im[ 1 ], im[ 1 ] ), dot( im[ 2 ], im[ 2 ] ) );
	transformedNormal = im * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = im * transformedTangent;
	#endif
#endif
transformedNormal = normalMatrix * transformedNormal;
#ifdef FLIP_SIDED
	transformedNormal = - transformedNormal;
#endif
#ifdef USE_TANGENT
	transformedTangent = ( modelViewMatrix * vec4( transformedTangent, 0.0 ) ).xyz;
#endif`,bb=`#ifdef USE_DISPLACEMENTMAP
	uniform sampler2D displacementMap;
	uniform float displacementScale;
	uniform float displacementBias;
#endif`,pb=`#ifdef USE_DISPLACEMENTMAP
	transformed += normalize( objectNormal ) * ( texture2D( displacementMap, vDisplacementMapUv ).x * displacementScale + displacementBias );
#endif`,mb=`#ifdef USE_EMISSIVEMAP
	vec4 emissiveColor = texture2D( emissiveMap, vEmissiveMapUv );
	#ifdef DECODE_VIDEO_TEXTURE_EMISSIVE
		emissiveColor = sRGBTransferEOTF( emissiveColor );
	#endif
	totalEmissiveRadiance *= emissiveColor.rgb;
#endif`,gb=`#ifdef USE_EMISSIVEMAP
	uniform sampler2D emissiveMap;
#endif`,xb="gl_FragColor = linearToOutputTexel( gl_FragColor );",vb=`vec4 LinearTransferOETF( in vec4 value ) {
	return value;
}
vec4 sRGBTransferEOTF( in vec4 value ) {
	return vec4( mix( pow( value.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), value.rgb * 0.0773993808, vec3( lessThanEqual( value.rgb, vec3( 0.04045 ) ) ) ), value.a );
}
vec4 sRGBTransferOETF( in vec4 value ) {
	return vec4( mix( pow( value.rgb, vec3( 0.41666 ) ) * 1.055 - vec3( 0.055 ), value.rgb * 12.92, vec3( lessThanEqual( value.rgb, vec3( 0.0031308 ) ) ) ), value.a );
}`,yb=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vec3 cameraToFrag;
		if ( isOrthographic ) {
			cameraToFrag = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToFrag = normalize( vWorldPosition - cameraPosition );
		}
		vec3 worldNormal = transformNormalByInverseViewMatrix( normal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vec3 reflectVec = reflect( cameraToFrag, worldNormal );
		#else
			vec3 reflectVec = refract( cameraToFrag, worldNormal, refractionRatio );
		#endif
	#else
		vec3 reflectVec = vReflect;
	#endif
	#ifdef ENVMAP_TYPE_CUBE
		vec4 envColor = textureCube( envMap, envMapRotation * reflectVec );
		#ifdef ENVMAP_BLENDING_MULTIPLY
			outgoingLight = mix( outgoingLight, outgoingLight * envColor.xyz, specularStrength * reflectivity );
		#elif defined( ENVMAP_BLENDING_MIX )
			outgoingLight = mix( outgoingLight, envColor.xyz, specularStrength * reflectivity );
		#elif defined( ENVMAP_BLENDING_ADD )
			outgoingLight += envColor.xyz * specularStrength * reflectivity;
		#endif
	#endif
#endif`,Mb=`#ifdef USE_ENVMAP
	uniform float envMapIntensity;
	uniform mat3 envMapRotation;
	uniform samplerCube envMap;
	#ifdef ENVMAP_TYPE_PMREM
		float roughnessToMip( const in float roughness ) {
			float r = clamp( roughness, 0.0, 1.0 );
			return ENVMAP_MAX_LOD * r * ( 2.0 - r );
		}
	#endif
#endif`,_b=`#ifdef USE_ENVMAP
	uniform float reflectivity;
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		varying vec3 vWorldPosition;
		uniform float refractionRatio;
	#else
		varying vec3 vReflect;
	#endif
#endif`,wb=`#ifdef USE_ENVMAP
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		
		varying vec3 vWorldPosition;
	#else
		varying vec3 vReflect;
		uniform float refractionRatio;
	#endif
#endif`,Sb=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vWorldPosition = worldPosition.xyz;
	#else
		vec3 cameraToVertex;
		if ( isOrthographic ) {
			cameraToVertex = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToVertex = normalize( worldPosition.xyz - cameraPosition );
		}
		vec3 worldNormal = transformNormalByInverseViewMatrix( transformedNormal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vReflect = reflect( cameraToVertex, worldNormal );
		#else
			vReflect = refract( cameraToVertex, worldNormal, refractionRatio );
		#endif
	#endif
#endif`,Ab=`#ifdef USE_FOG
	vFogDepth = - mvPosition.z;
#endif`,Eb=`#ifdef USE_FOG
	varying float vFogDepth;
#endif`,Tb=`#ifdef USE_FOG
	#ifdef FOG_EXP2
		float fogFactor = 1.0 - exp( - fogDensity * fogDensity * vFogDepth * vFogDepth );
	#else
		float fogFactor = smoothstep( fogNear, fogFar, vFogDepth );
	#endif
	gl_FragColor.rgb = mix( gl_FragColor.rgb, fogColor, fogFactor );
#endif`,Rb=`#ifdef USE_FOG
	uniform vec3 fogColor;
	varying float vFogDepth;
	#ifdef FOG_EXP2
		uniform float fogDensity;
	#else
		uniform float fogNear;
		uniform float fogFar;
	#endif
#endif`,Ib=`#ifdef USE_GRADIENTMAP
	uniform sampler2D gradientMap;
#endif
vec3 getGradientIrradiance( vec3 normal, vec3 lightDirection ) {
	float dotNL = dot( normal, lightDirection );
	vec2 coord = vec2( dotNL * 0.5 + 0.5, 0.0 );
	#ifdef USE_GRADIENTMAP
		return vec3( textureLod( gradientMap, coord, 0.0 ).r );
	#else
		vec2 fw = fwidth( coord ) * 0.5;
		return mix( vec3( 0.7 ), vec3( 1.0 ), smoothstep( 0.7 - fw.x, 0.7 + fw.x, coord.x ) );
	#endif
}`,Cb=`#ifdef USE_LIGHTMAP
	uniform sampler2D lightMap;
	uniform float lightMapIntensity;
#endif`,kb=`LambertMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularStrength = specularStrength;`,Pb=`varying vec3 vViewPosition;
struct LambertMaterial {
	vec3 diffuseColor;
	float specularStrength;
};
void RE_Direct_Lambert( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Lambert( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Lambert
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Lambert`,Nb=`uniform bool receiveShadow;
uniform vec3 ambientLightColor;
vec3 getAmbientLightIrradiance( const in vec3 ambientLightColor ) {
	vec3 irradiance = ambientLightColor;
	return irradiance;
}
float getDistanceAttenuation( const in float lightDistance, const in float cutoffDistance, const in float decayExponent ) {
	float distanceFalloff = 1.0 / max( pow( lightDistance, decayExponent ), 0.01 );
	if ( cutoffDistance > 0.0 ) {
		distanceFalloff *= pow2( saturate( 1.0 - pow4( lightDistance / cutoffDistance ) ) );
	}
	return distanceFalloff;
}
float getSpotAttenuation( const in float coneCosine, const in float penumbraCosine, const in float angleCosine ) {
	return smoothstep( coneCosine, penumbraCosine, angleCosine );
}
#if NUM_SUN_LIGHTS > 0
	struct SunLight {
		vec3 direction;
		vec3 color;
	};
	uniform SunLight sunLights[ NUM_SUN_LIGHTS ];
	void getSunLightInfo( const in SunLight sunLight, out IncidentLight light ) {
		light.color = sunLight.color;
		light.direction = sunLight.direction;
		light.visible = true;
	}
#endif
#if NUM_DIR_LIGHTS > 0
	struct DirectionalLight {
		vec3 direction;
		vec3 color;
	};
	uniform DirectionalLight directionalLights[ NUM_DIR_LIGHTS ];
	void getDirectionalLightInfo( const in DirectionalLight directionalLight, out IncidentLight light ) {
		light.color = directionalLight.color;
		light.direction = directionalLight.direction;
		light.visible = true;
	}
#endif
#if NUM_POINT_LIGHTS > 0
	struct PointLight {
		vec3 position;
		vec3 color;
		float distance;
		float decay;
	};
	uniform PointLight pointLights[ NUM_POINT_LIGHTS ];
	void getPointLightInfo( const in PointLight pointLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = pointLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float lightDistance = length( lVector );
		light.color = pointLight.color;
		light.color *= getDistanceAttenuation( lightDistance, pointLight.distance, pointLight.decay );
		light.visible = ( light.color != vec3( 0.0 ) );
	}
#endif
#if NUM_SPOT_LIGHTS > 0
	struct SpotLight {
		vec3 position;
		vec3 direction;
		vec3 color;
		float distance;
		float decay;
		float coneCos;
		float penumbraCos;
	};
	uniform SpotLight spotLights[ NUM_SPOT_LIGHTS ];
	void getSpotLightInfo( const in SpotLight spotLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = spotLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float angleCos = dot( light.direction, spotLight.direction );
		float spotAttenuation = getSpotAttenuation( spotLight.coneCos, spotLight.penumbraCos, angleCos );
		if ( spotAttenuation > 0.0 ) {
			float lightDistance = length( lVector );
			light.color = spotLight.color * spotAttenuation;
			light.color *= getDistanceAttenuation( lightDistance, spotLight.distance, spotLight.decay );
			light.visible = ( light.color != vec3( 0.0 ) );
		} else {
			light.color = vec3( 0.0 );
			light.visible = false;
		}
	}
#endif
#if NUM_RECT_AREA_LIGHTS > 0
	struct RectAreaLight {
		vec3 color;
		vec3 position;
		vec3 halfWidth;
		vec3 halfHeight;
	};
	uniform sampler2D ltc_1;	uniform sampler2D ltc_2;
	uniform RectAreaLight rectAreaLights[ NUM_RECT_AREA_LIGHTS ];
#endif
#if NUM_HEMI_LIGHTS > 0
	struct HemisphereLight {
		vec3 direction;
		vec3 skyColor;
		vec3 groundColor;
	};
	uniform HemisphereLight hemisphereLights[ NUM_HEMI_LIGHTS ];
	vec3 getHemisphereLightIrradiance( const in HemisphereLight hemiLight, const in vec3 normal ) {
		float dotNL = dot( normal, hemiLight.direction );
		float hemiDiffuseWeight = 0.5 * dotNL + 0.5;
		vec3 irradiance = mix( hemiLight.groundColor, hemiLight.skyColor, hemiDiffuseWeight );
		return irradiance;
	}
	vec3 getHemisphereLightRadiance( const in HemisphereLight hemiLight, const in vec3 radianceVec, const in float roughness ) {
		float alpha = pow2( roughness );
		float t = 2.0 * alpha / ( 1.0 + alpha );
		float dotRL = dot( radianceVec, hemiLight.direction );
		float pixelHalfWidth = 0.5 * length( vec2( dFdx( dotRL ), dFdy( dotRL ) ) );
		float lobeWidth2 = pow2( t ) * ( 1.0 - pow2( dotRL ) );
		float upper = sqrt( pow2( dotRL + pixelHalfWidth ) + lobeWidth2 );
		float lower = sqrt( pow2( dotRL - pixelHalfWidth ) + lobeWidth2 );
		float hemiSpecularWeight = saturate( dotRL / max( upper + lower, 2e-4 ) + 0.5 );
		return mix( hemiLight.groundColor, hemiLight.skyColor, hemiSpecularWeight ) * RECIPROCAL_PI;
	}
#endif
vec3 getIndirectLightRadiance( const in vec3 lookupVec, const in vec3 lookupNormal, const in float roughness ) {
	vec3 radiance = getAmbientLightIrradiance( ambientLightColor ) * RECIPROCAL_PI;
	#if ( NUM_HEMI_LIGHTS > 0 )
		vec3 radianceVec = normalize( mix( lookupVec, lookupNormal, pow4( roughness ) ) );
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {
			radiance += getHemisphereLightRadiance( hemisphereLights[ i ], radianceVec, roughness );
		}
		#pragma unroll_loop_end
	#endif
	return radiance;
}
#include <lightprobes_pars_fragment>`,Fb=`#ifdef USE_ANISOTROPY
	vec3 getAnisotropyBentNormal( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
		vec3 bentNormal = cross( bitangent, viewDir );
		bentNormal = normalize( cross( bentNormal, bitangent ) );
		return normalize( mix( bentNormal, normal, pow2( pow2( 1.0 - anisotropy * ( 1.0 - roughness ) ) ) ) );
	}
#endif
#ifdef USE_ENVMAP
	vec3 getIBLIrradiance( const in vec3 normal ) {
		#ifdef ENVMAP_TYPE_PMREM
			vec3 worldNormal = transformNormalByInverseViewMatrix( normal, viewMatrix );
			vec4 envMapColor = textureLod( envMap, envMapRotation * worldNormal, ENVMAP_MAX_LOD );
			return PI * envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	vec3 getIBLRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {
		#ifdef ENVMAP_TYPE_PMREM
			vec3 reflectVec = reflect( - viewDir, normal );
			reflectVec = normalize( mix( reflectVec, normal, pow4( roughness ) ) );
			reflectVec = transformDirectionByInverseViewMatrix( reflectVec, viewMatrix );
			vec4 envMapColor = textureLod( envMap, envMapRotation * reflectVec, roughnessToMip( roughness ) );
			return envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	#ifdef USE_RETROREFLECTION
		vec3 getIBLRetroRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {
			#ifdef ENVMAP_TYPE_PMREM
				vec3 retroVec = normalize( mix( viewDir, normal, pow4( roughness ) ) );
				retroVec = transformDirectionByInverseViewMatrix( retroVec, viewMatrix );
				vec4 envMapColor = textureLod( envMap, envMapRotation * retroVec, roughnessToMip( roughness ) );
				return envMapColor.rgb * envMapIntensity;
			#else
				return vec3( 0.0 );
			#endif
		}
	#endif
	#ifdef USE_ANISOTROPY
		vec3 getIBLAnisotropyRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
			#ifdef ENVMAP_TYPE_PMREM
				return getIBLRadiance( viewDir, getAnisotropyBentNormal( viewDir, normal, roughness, bitangent, anisotropy ), roughness );
			#else
				return vec3( 0.0 );
			#endif
		}
		#ifdef USE_RETROREFLECTION
			vec3 getIBLAnisotropyRetroRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
				#ifdef ENVMAP_TYPE_PMREM
					return getIBLRetroRadiance( viewDir, getAnisotropyBentNormal( viewDir, normal, roughness, bitangent, anisotropy ), roughness );
				#else
					return vec3( 0.0 );
				#endif
			}
		#endif
	#endif
#endif`,Db=`ToonMaterial material;
material.diffuseColor = diffuseColor.rgb;`,Lb=`varying vec3 vViewPosition;
struct ToonMaterial {
	vec3 diffuseColor;
};
void RE_Direct_Toon( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	vec3 irradiance = getGradientIrradiance( geometryNormal, directLight.direction ) * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Toon( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Toon
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Toon`,Ub=`BlinnPhongMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularColor = specular;
material.specularShininess = shininess;
material.specularStrength = specularStrength;`,Ob=`varying vec3 vViewPosition;
struct BlinnPhongMaterial {
	vec3 diffuseColor;
	vec3 specularColor;
	float specularShininess;
	float specularStrength;
};
void RE_Direct_BlinnPhong( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
	reflectedLight.directSpecular += irradiance * BRDF_BlinnPhong( directLight.direction, geometryViewDir, geometryNormal, material.specularColor, material.specularShininess ) * material.specularStrength;
}
void RE_IndirectDiffuse_BlinnPhong( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_BlinnPhong
#define RE_IndirectDiffuse		RE_IndirectDiffuse_BlinnPhong`,zb=`PhysicalMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.diffuseContribution = diffuseColor.rgb * ( 1.0 - metalnessFactor );
material.metalness = metalnessFactor;
vec3 dxy = max( abs( dFdx( nonPerturbedNormal ) ), abs( dFdy( nonPerturbedNormal ) ) );
float geometryRoughness = max( max( dxy.x, dxy.y ), dxy.z );
material.roughness = max( roughnessFactor, 0.045 );
material.roughness += geometryRoughness;
material.roughness = min( material.roughness, 1.0 );
#ifdef USE_DIFFUSE_ROUGHNESS
	float diffuseRoughnessFactor = diffuseRoughness;
	#ifdef USE_DIFFUSE_ROUGHNESSMAP
		diffuseRoughnessFactor *= texture2D( diffuseRoughnessMap, vDiffuseRoughnessMapUv ).r;
	#endif
	material.diffuseRoughness = saturate( diffuseRoughnessFactor );
#endif
#ifdef IOR
	material.ior = ior;
	#ifdef USE_SPECULAR
		float specularIntensityFactor = specularIntensity;
		vec3 specularColorFactor = specularColor;
		#ifdef USE_SPECULAR_COLORMAP
			specularColorFactor *= texture2D( specularColorMap, vSpecularColorMapUv ).rgb;
		#endif
		#ifdef USE_SPECULAR_INTENSITYMAP
			specularIntensityFactor *= texture2D( specularIntensityMap, vSpecularIntensityMapUv ).a;
		#endif
		material.specularF90 = mix( specularIntensityFactor, 1.0, metalnessFactor );
	#else
		float specularIntensityFactor = 1.0;
		vec3 specularColorFactor = vec3( 1.0 );
		material.specularF90 = 1.0;
	#endif
	material.specularColor = min( pow2( ( material.ior - 1.0 ) / ( material.ior + 1.0 ) ) * specularColorFactor, vec3( 1.0 ) ) * specularIntensityFactor;
	material.specularColorBlended = mix( material.specularColor, diffuseColor.rgb, metalnessFactor );
#else
	material.specularColor = vec3( 0.04 );
	material.specularColorBlended = mix( material.specularColor, diffuseColor.rgb, metalnessFactor );
	material.specularF90 = 1.0;
#endif
#ifdef USE_CLEARCOAT
	material.clearcoat = clearcoat;
	material.clearcoatRoughness = clearcoatRoughness;
	material.clearcoatF0 = vec3( 0.04 );
	material.clearcoatF90 = 1.0;
	#ifdef USE_CLEARCOATMAP
		material.clearcoat *= texture2D( clearcoatMap, vClearcoatMapUv ).x;
	#endif
	#ifdef USE_CLEARCOAT_ROUGHNESSMAP
		material.clearcoatRoughness *= texture2D( clearcoatRoughnessMap, vClearcoatRoughnessMapUv ).y;
	#endif
	material.clearcoat = saturate( material.clearcoat );	material.clearcoatRoughness = max( material.clearcoatRoughness, 0.045 );
	material.clearcoatRoughness += geometryRoughness;
	material.clearcoatRoughness = min( material.clearcoatRoughness, 1.0 );
#endif
#ifdef USE_DISPERSION
	material.dispersion = dispersion;
#endif
#ifdef USE_RETROREFLECTION
	material.retroreflectivity = retroreflectivity;
#endif
#ifdef USE_IRIDESCENCE
	material.iridescence = iridescence;
	material.iridescenceIOR = iridescenceIOR;
	#ifdef USE_IRIDESCENCEMAP
		material.iridescence *= texture2D( iridescenceMap, vIridescenceMapUv ).r;
	#endif
	#ifdef USE_IRIDESCENCE_THICKNESSMAP
		material.iridescenceThickness = (iridescenceThicknessMaximum - iridescenceThicknessMinimum) * texture2D( iridescenceThicknessMap, vIridescenceThicknessMapUv ).g + iridescenceThicknessMinimum;
	#else
		material.iridescenceThickness = iridescenceThicknessMaximum;
	#endif
#endif
#ifdef USE_SHEEN
	material.sheenColor = sheenColor;
	#ifdef USE_SHEEN_COLORMAP
		material.sheenColor *= texture2D( sheenColorMap, vSheenColorMapUv ).rgb;
	#endif
	material.sheenRoughness = clamp( sheenRoughness, 0.0001, 1.0 );
	#ifdef USE_SHEEN_ROUGHNESSMAP
		material.sheenRoughness *= texture2D( sheenRoughnessMap, vSheenRoughnessMapUv ).a;
	#endif
#endif
#ifdef USE_ANISOTROPY
	#ifdef USE_ANISOTROPYMAP
		mat2 anisotropyMat = mat2( anisotropyVector.x, anisotropyVector.y, - anisotropyVector.y, anisotropyVector.x );
		vec3 anisotropyPolar = texture2D( anisotropyMap, vAnisotropyMapUv ).rgb;
		vec2 anisotropyV = anisotropyMat * normalize( 2.0 * anisotropyPolar.rg - vec2( 1.0 ) ) * anisotropyPolar.b;
	#else
		vec2 anisotropyV = anisotropyVector;
	#endif
	material.anisotropy = length( anisotropyV );
	if( material.anisotropy == 0.0 ) {
		anisotropyV = vec2( 1.0, 0.0 );
	} else {
		anisotropyV /= material.anisotropy;
		material.anisotropy = saturate( material.anisotropy );
	}
	material.alphaT = mix( pow2( material.roughness ), 1.0, pow2( material.anisotropy ) );
	material.anisotropyT = tbn[ 0 ] * anisotropyV.x + tbn[ 1 ] * anisotropyV.y;
	material.anisotropyB = tbn[ 1 ] * anisotropyV.x - tbn[ 0 ] * anisotropyV.y;
#endif`,Bb=`uniform sampler2D dfgLUT;
struct PhysicalMaterial {
	vec3 diffuseColor;
	vec3 diffuseContribution;
	vec3 specularColor;
	vec3 specularColorBlended;
	float roughness;
	float metalness;
	float specularF90;
	float dispersion;
	vec2 dfg;
	vec3 multiScatteringCompensation;
	#ifdef USE_DIFFUSE_ROUGHNESS
		float diffuseRoughness;
	#endif
	#ifdef USE_RETROREFLECTION
		float retroreflectivity;
	#endif
	#ifdef USE_CLEARCOAT
		float clearcoat;
		float clearcoatRoughness;
		vec3 clearcoatF0;
		float clearcoatF90;
	#endif
	#ifdef USE_IRIDESCENCE
		float iridescence;
		float iridescenceIOR;
		float iridescenceThickness;
		vec3 iridescenceFresnel;
		vec3 iridescenceF0Dielectric;
		vec3 iridescenceF0Metallic;
	#endif
	#ifdef USE_SHEEN
		vec3 sheenColor;
		float sheenRoughness;
	#endif
	#ifdef IOR
		float ior;
	#endif
	#ifdef USE_TRANSMISSION
		float transmission;
		float transmissionAlpha;
		float thickness;
		float attenuationDistance;
		vec3 attenuationColor;
	#endif
	#ifdef USE_ANISOTROPY
		float anisotropy;
		float alphaT;
		vec3 anisotropyT;
		vec3 anisotropyB;
	#endif
};
vec3 clearcoatSpecularDirect = vec3( 0.0 );
vec3 clearcoatSpecularIndirect = vec3( 0.0 );
vec3 sheenSpecularDirect = vec3( 0.0 );
vec3 sheenSpecularIndirect = vec3(0.0 );
vec3 Schlick_to_F0( const in vec3 f, const in float f90, const in float dotVH ) {
    float x = clamp( 1.0 - dotVH, 0.0, 1.0 );
    float x2 = x * x;
    float x5 = clamp( x * x2 * x2, 0.0, 0.9999 );
    return ( f - vec3( f90 ) * x5 ) / ( 1.0 - x5 );
}
#ifdef USE_DIFFUSE_ROUGHNESS
	const float EON_EPSILON = 1e-7;
	float FON_DirectionalAlbedo( const in float mu, const in float roughness, const in float A ) {
		float muComp = 1.0 - mu;
		float gOverPi = muComp * ( 0.0571085289 + muComp * ( 0.491881867 + muComp * ( - 0.332181442 + muComp * 0.0714429953 ) ) );
		return A * ( 1.0 + roughness * gOverPi );
	}
	vec3 BRDF_EON( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 diffuseColor, const in float roughness ) {
		vec3 rho = saturate( diffuseColor );
		if ( roughness <= EON_EPSILON ) return BRDF_Lambert( rho );
		float dotNL = saturate( dot( normal, lightDir ) );
		float dotNV = saturate( dot( normal, viewDir ) );
		float s = dot( lightDir, viewDir ) - dotNL * dotNV;
		float sOverT = ( s > 0.0 ) ? s / max( max( dotNL, dotNV ), EON_EPSILON ) : s;
		float A = 1.0 / ( 1.0 + ( 0.5 - 2.0 / ( 3.0 * PI ) ) * roughness );
		vec3 singleScatter = rho * RECIPROCAL_PI * A * ( 1.0 + roughness * sOverT );
		float averageAlbedo = A * ( 1.0 + ( 2.0 / 3.0 - 28.0 / ( 15.0 * PI ) ) * roughness );
		float albedoV = FON_DirectionalAlbedo( dotNV, roughness, A );
		float albedoL = FON_DirectionalAlbedo( dotNL, roughness, A );
		vec3 rhoMultiScatter = rho * rho * averageAlbedo / max( vec3( EON_EPSILON ), vec3( 1.0 ) - rho * ( 1.0 - averageAlbedo ) );
		vec3 multiScatter = rhoMultiScatter * RECIPROCAL_PI
			* max( EON_EPSILON, 1.0 - albedoV )
			* max( EON_EPSILON, 1.0 - albedoL )
			/ max( EON_EPSILON, 1.0 - averageAlbedo );
		return singleScatter + multiScatter;
	}
	vec3 EON_DirectionalAlbedo( const in vec3 diffuseColor, const in float roughness, const in float dotNV ) {
		vec3 rho = saturate( diffuseColor );
		if ( roughness <= EON_EPSILON ) return rho;
		float A = 1.0 / ( 1.0 + ( 0.5 - 2.0 / ( 3.0 * PI ) ) * roughness );
		float directionalAlbedo = FON_DirectionalAlbedo( dotNV, roughness, A );
		float averageAlbedo = A * ( 1.0 + ( 2.0 / 3.0 - 28.0 / ( 15.0 * PI ) ) * roughness );
		vec3 rhoMultiScatter = rho * rho * averageAlbedo / max( vec3( EON_EPSILON ), vec3( 1.0 ) - rho * ( 1.0 - averageAlbedo ) );
		return rho * directionalAlbedo + rhoMultiScatter * ( 1.0 - directionalAlbedo );
	}
#endif
float V_GGX_SmithCorrelated( const in float alpha, const in float dotNL, const in float dotNV ) {
	float a2 = pow2( alpha );
	float gv = dotNL * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNV ) );
	float gl = dotNV * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNL ) );
	return 0.5 / max( gv + gl, EPSILON );
}
float D_GGX( const in float alpha, const in float dotNH ) {
	float a2 = pow2( alpha );
	float denom = pow2( dotNH ) * ( a2 - 1.0 ) + 1.0;
	return RECIPROCAL_PI * a2 / pow2( denom );
}
#ifdef USE_ANISOTROPY
	float V_GGX_SmithCorrelated_Anisotropic( const in float alphaT, const in float alphaB, const in float dotTV, const in float dotBV, const in float dotTL, const in float dotBL, const in float dotNV, const in float dotNL ) {
		float gv = dotNL * length( vec3( alphaT * dotTV, alphaB * dotBV, dotNV ) );
		float gl = dotNV * length( vec3( alphaT * dotTL, alphaB * dotBL, dotNL ) );
		return 0.5 / max( gv + gl, EPSILON );
	}
	float D_GGX_Anisotropic( const in float alphaT, const in float alphaB, const in float dotNH, const in float dotTH, const in float dotBH ) {
		float a2 = alphaT * alphaB;
		highp vec3 v = vec3( alphaB * dotTH, alphaT * dotBH, a2 * dotNH );
		highp float v2 = dot( v, v );
		float w2 = a2 / v2;
		return RECIPROCAL_PI * a2 * pow2 ( w2 );
	}
#endif
#ifdef USE_CLEARCOAT
	vec3 BRDF_GGX_Clearcoat( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material) {
		vec3 f0 = material.clearcoatF0;
		float f90 = material.clearcoatF90;
		float roughness = max( material.clearcoatRoughness, 0.045 );
		float alpha = pow2( roughness );
		vec3 halfDir = normalize( lightDir + viewDir );
		float dotNL = saturate( dot( normal, lightDir ) );
		float dotNV = saturate( dot( normal, viewDir ) );
		float dotNH = saturate( dot( normal, halfDir ) );
		float dotVH = saturate( dot( viewDir, halfDir ) );
		vec3 F = F_Schlick( f0, f90, dotVH );
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
		return F * ( V * D );
	}
#endif
vec3 BRDF_GGX( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material ) {
	vec3 f0 = material.specularColorBlended;
	float f90 = material.specularF90;
	float roughness = max( material.roughness, 0.045 );
	float alpha = pow2( roughness );
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( f0, f90, dotVH );
	#ifdef USE_IRIDESCENCE
		F = mix( F, material.iridescenceFresnel, material.iridescence );
	#endif
	#ifdef USE_ANISOTROPY
		float dotTL = dot( material.anisotropyT, lightDir );
		float dotTV = dot( material.anisotropyT, viewDir );
		float dotTH = dot( material.anisotropyT, halfDir );
		float dotBL = dot( material.anisotropyB, lightDir );
		float dotBV = dot( material.anisotropyB, viewDir );
		float dotBH = dot( material.anisotropyB, halfDir );
		float alphaT = max( material.alphaT, alpha );
		float V = V_GGX_SmithCorrelated_Anisotropic( alphaT, alpha, dotTV, dotBV, dotTL, dotBL, dotNV, dotNL );
		float D = D_GGX_Anisotropic( alphaT, alpha, dotNH, dotTH, dotBH );
	#else
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
	#endif
	return F * ( V * D );
}
vec2 LTC_Uv( const in vec3 N, const in vec3 V, const in float roughness ) {
	const float LUT_SIZE = 64.0;
	const float LUT_SCALE = ( LUT_SIZE - 1.0 ) / LUT_SIZE;
	const float LUT_BIAS = 0.5 / LUT_SIZE;
	float dotNV = saturate( dot( N, V ) );
	vec2 uv = vec2( roughness, sqrt( 1.0 - dotNV ) );
	uv = uv * LUT_SCALE + LUT_BIAS;
	return uv;
}
float LTC_ClippedSphereFormFactor( const in vec3 f ) {
	float l = length( f );
	return max( ( l * l + f.z ) / ( l + 1.0 ), 0.0 );
}
vec3 LTC_EdgeVectorFormFactor( const in vec3 v1, const in vec3 v2 ) {
	float x = dot( v1, v2 );
	float y = abs( x );
	float a = 0.8543985 + ( 0.4965155 + 0.0145206 * y ) * y;
	float b = 3.4175940 + ( 4.1616724 + y ) * y;
	float v = a / b;
	float theta_sintheta = ( x > 0.0 ) ? v : 0.5 * inversesqrt( max( 1.0 - x * x, 1e-7 ) ) - v;
	return cross( v1, v2 ) * theta_sintheta;
}
vec3 LTC_Evaluate( const in vec3 N, const in vec3 V, const in vec3 P, const in mat3 mInv, const in vec3 rectCoords[ 4 ] ) {
	vec3 v1 = rectCoords[ 1 ] - rectCoords[ 0 ];
	vec3 v2 = rectCoords[ 3 ] - rectCoords[ 0 ];
	vec3 lightNormal = cross( v1, v2 );
	if( dot( lightNormal, P - rectCoords[ 0 ] ) < 0.0 ) return vec3( 0.0 );
	vec3 T1, T2;
	T1 = normalize( V - N * dot( V, N ) );
	T2 = - cross( N, T1 );
	mat3 mat = mInv * transpose( mat3( T1, T2, N ) );
	vec3 coords[ 4 ];
	coords[ 0 ] = mat * ( rectCoords[ 0 ] - P );
	coords[ 1 ] = mat * ( rectCoords[ 1 ] - P );
	coords[ 2 ] = mat * ( rectCoords[ 2 ] - P );
	coords[ 3 ] = mat * ( rectCoords[ 3 ] - P );
	coords[ 0 ] = normalize( coords[ 0 ] );
	coords[ 1 ] = normalize( coords[ 1 ] );
	coords[ 2 ] = normalize( coords[ 2 ] );
	coords[ 3 ] = normalize( coords[ 3 ] );
	vec3 vectorFormFactor = vec3( 0.0 );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 0 ], coords[ 1 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 1 ], coords[ 2 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 2 ], coords[ 3 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 3 ], coords[ 0 ] );
	float result = LTC_ClippedSphereFormFactor( vectorFormFactor );
	return vec3( result );
}
#if defined( USE_SHEEN )
float D_Charlie( float roughness, float dotNH ) {
	float alpha = pow2( roughness );
	float invAlpha = 1.0 / alpha;
	float cos2h = dotNH * dotNH;
	float sin2h = max( 1.0 - cos2h, 0.0078125 );
	return ( 2.0 + invAlpha ) * pow( sin2h, invAlpha * 0.5 ) / ( 2.0 * PI );
}
float V_Neubelt( float dotNV, float dotNL ) {
	return saturate( 1.0 / ( 4.0 * ( dotNL + dotNV - dotNL * dotNV ) ) );
}
vec3 BRDF_Sheen( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, vec3 sheenColor, const in float sheenRoughness ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float D = D_Charlie( sheenRoughness, dotNH );
	float V = V_Neubelt( dotNV, dotNL );
	return sheenColor * ( D * V );
}
#endif
float IBLSheenBRDF( const in vec3 normal, const in vec3 viewDir, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	float r2 = roughness * roughness;
	float rInv = 1.0 / ( roughness + 0.1 );
	float a = -1.9362 + 1.0678 * roughness + 0.4573 * r2 - 0.8469 * rInv;
	float b = -0.6014 + 0.5538 * roughness - 0.4670 * r2 - 0.1255 * rInv;
	float DG = exp( a * dotNV + b );
	return saturate( DG );
}
vec3 EnvironmentBRDF( const in vec3 normal, const in vec3 viewDir, const in vec3 specularColor, const in float specularF90, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	vec2 fab = textureLod( dfgLUT, vec2( roughness, dotNV ), 0.0 ).rg;
	return specularColor * fab.x + specularF90 * fab.y;
}
#ifdef USE_IRIDESCENCE
void computeMultiscatteringIridescence( const in vec2 fab, const in vec3 specularColor, const in float specularF90, const in float iridescence, const in vec3 iridescenceF0, inout vec3 singleScatter, inout vec3 multiScatter ) {
#else
void computeMultiscattering( const in vec2 fab, const in vec3 specularColor, const in float specularF90, inout vec3 singleScatter, inout vec3 multiScatter ) {
#endif
	#ifdef USE_IRIDESCENCE
		vec3 Fr = mix( specularColor, iridescenceF0, iridescence );
	#else
		vec3 Fr = specularColor;
	#endif
	vec3 FssEss = Fr * fab.x + specularF90 * fab.y;
	float Ess = fab.x + fab.y;
	float Ems = 1.0 - Ess;
	vec3 Favg = Fr + ( 1.0 - Fr ) * 0.047619;	vec3 Fms = FssEss * Favg / ( 1.0 - Ems * Favg );
	singleScatter += FssEss;
	multiScatter += Fms * Ems;
}
#if NUM_RECT_AREA_LIGHTS > 0
	void RE_Direct_RectArea_Physical( const in RectAreaLight rectAreaLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
		vec3 normal = geometryNormal;
		vec3 viewDir = geometryViewDir;
		vec3 position = geometryPosition;
		vec3 lightPos = rectAreaLight.position;
		vec3 halfWidth = rectAreaLight.halfWidth;
		vec3 halfHeight = rectAreaLight.halfHeight;
		vec3 lightColor = rectAreaLight.color;
		float roughness = material.roughness;
		vec3 rectCoords[ 4 ];
		rectCoords[ 0 ] = lightPos + halfWidth - halfHeight;		rectCoords[ 1 ] = lightPos - halfWidth - halfHeight;
		rectCoords[ 2 ] = lightPos - halfWidth + halfHeight;
		rectCoords[ 3 ] = lightPos + halfWidth + halfHeight;
		vec2 uv = LTC_Uv( normal, viewDir, roughness );
		vec4 t1 = textureLod( ltc_1, uv, 0.0 );
		vec4 t2 = textureLod( ltc_2, uv, 0.0 );
		mat3 mInv = mat3(
			vec3( t1.x, 0, t1.y ),
			vec3(    0, 1,    0 ),
			vec3( t1.z, 0, t1.w )
		);
		vec3 fresnel = ( material.specularColorBlended * t2.x + ( material.specularF90 - material.specularColorBlended ) * t2.y );
		reflectedLight.directSpecular += lightColor * fresnel * LTC_Evaluate( normal, viewDir, position, mInv, rectCoords );
		reflectedLight.directDiffuse += lightColor * material.diffuseContribution * LTC_Evaluate( normal, viewDir, position, mat3( 1.0 ), rectCoords );
		#ifdef USE_CLEARCOAT
			vec3 Ncc = geometryClearcoatNormal;
			vec2 uvClearcoat = LTC_Uv( Ncc, viewDir, material.clearcoatRoughness );
			vec4 t1Clearcoat = textureLod( ltc_1, uvClearcoat, 0.0 );
			vec4 t2Clearcoat = textureLod( ltc_2, uvClearcoat, 0.0 );
			mat3 mInvClearcoat = mat3(
				vec3( t1Clearcoat.x, 0, t1Clearcoat.y ),
				vec3(             0, 1,             0 ),
				vec3( t1Clearcoat.z, 0, t1Clearcoat.w )
			);
			vec3 fresnelClearcoat = material.clearcoatF0 * t2Clearcoat.x + ( material.clearcoatF90 - material.clearcoatF0 ) * t2Clearcoat.y;
			clearcoatSpecularDirect += lightColor * fresnelClearcoat * LTC_Evaluate( Ncc, viewDir, position, mInvClearcoat, rectCoords );
		#endif
	}
#endif
void RE_Direct_Physical( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	#ifdef USE_CLEARCOAT
		float dotNLcc = saturate( dot( geometryClearcoatNormal, directLight.direction ) );
		vec3 ccIrradiance = dotNLcc * directLight.color;
		clearcoatSpecularDirect += ccIrradiance * BRDF_GGX_Clearcoat( directLight.direction, geometryViewDir, geometryClearcoatNormal, material );
	#endif
	#ifdef USE_SHEEN
 
 		sheenSpecularDirect += irradiance * BRDF_Sheen( directLight.direction, geometryViewDir, geometryNormal, material.sheenColor, material.sheenRoughness );
 
 		float sheenAlbedoV = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
 		float sheenAlbedoL = IBLSheenBRDF( geometryNormal, directLight.direction, material.sheenRoughness );
 
 		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * max( sheenAlbedoV, sheenAlbedoL );
 
 		irradiance *= sheenEnergyComp;
 
 	#endif
	vec3 specularBRDF = BRDF_GGX( directLight.direction, geometryViewDir, geometryNormal, material );
	#ifdef USE_RETROREFLECTION
		vec3 retroViewDir = reflect( - geometryViewDir, geometryNormal );
		vec3 retroSpecularBRDF = BRDF_GGX( directLight.direction, retroViewDir, geometryNormal, material );
		specularBRDF = mix( specularBRDF, retroSpecularBRDF, saturate( material.retroreflectivity ) );
	#endif
	reflectedLight.directSpecular += irradiance * specularBRDF * material.multiScatteringCompensation;
	vec3 halfDir = normalize( directLight.direction + geometryViewDir );
	float dotVH = saturate( dot( geometryViewDir, halfDir ) );
	vec3 F = F_Schlick( material.specularColor, material.specularF90, dotVH );
	#ifdef USE_RETROREFLECTION
		vec3 retroHalfDir = normalize( directLight.direction + retroViewDir );
		float dotRetroVH = saturate( dot( retroViewDir, retroHalfDir ) );
		vec3 retroF = F_Schlick( material.specularColor, material.specularF90, dotRetroVH );
		F = mix( F, retroF, saturate( material.retroreflectivity ) );
	#endif
	#ifdef USE_DIFFUSE_ROUGHNESS
		vec3 diffuseBRDF = BRDF_EON( directLight.direction, geometryViewDir, geometryNormal, material.diffuseColor, material.diffuseRoughness ) * ( 1.0 - material.metalness );
	#else
		vec3 diffuseBRDF = BRDF_Lambert( material.diffuseContribution );
	#endif
	reflectedLight.directDiffuse += irradiance * diffuseBRDF * ( 1.0 - F );
}
void RE_IndirectDiffuse_Physical( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	vec3 singleScattering = vec3( 0.0 );
	vec3 multiScattering = vec3( 0.0 );
	#ifdef USE_IRIDESCENCE
		computeMultiscatteringIridescence( material.dfg, material.specularColor, material.specularF90, material.iridescence, material.iridescenceF0Dielectric, singleScattering, multiScattering );
	#else
		computeMultiscattering( material.dfg, material.specularColor, material.specularF90, singleScattering, multiScattering );
	#endif
	#ifdef USE_DIFFUSE_ROUGHNESS
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		vec3 diffuseAlbedo = EON_DirectionalAlbedo( material.diffuseColor, material.diffuseRoughness, dotNV ) * ( 1.0 - material.metalness );
		vec3 diffuse = irradiance * RECIPROCAL_PI * diffuseAlbedo * ( 1.0 - singleScattering - multiScattering );
	#else
		vec3 diffuse = irradiance * BRDF_Lambert( material.diffuseContribution ) * ( 1.0 - singleScattering - multiScattering );
	#endif
	#ifdef USE_SHEEN
		float sheenAlbedo = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
		sheenSpecularIndirect += irradiance * material.sheenColor * sheenAlbedo * RECIPROCAL_PI;
		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * sheenAlbedo;
		diffuse *= sheenEnergyComp;
	#endif
	reflectedLight.indirectDiffuse += diffuse;
}
void RE_IndirectSpecular_Physical( const in vec3 radiance, const in vec3 clearcoatRadiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight) {
	#ifdef USE_CLEARCOAT
		clearcoatSpecularIndirect += clearcoatRadiance * EnvironmentBRDF( geometryClearcoatNormal, geometryViewDir, material.clearcoatF0, material.clearcoatF90, material.clearcoatRoughness );
	#endif
	vec3 singleScatteringDielectric = vec3( 0.0 );
	vec3 multiScatteringDielectric = vec3( 0.0 );
	vec3 singleScatteringMetallic = vec3( 0.0 );
	vec3 multiScatteringMetallic = vec3( 0.0 );
	#ifdef USE_IRIDESCENCE
		computeMultiscatteringIridescence( material.dfg, material.specularColor, material.specularF90, material.iridescence, material.iridescenceF0Dielectric, singleScatteringDielectric, multiScatteringDielectric );
		computeMultiscatteringIridescence( material.dfg, material.diffuseColor, material.specularF90, material.iridescence, material.iridescenceF0Metallic, singleScatteringMetallic, multiScatteringMetallic );
	#else
		computeMultiscattering( material.dfg, material.specularColor, material.specularF90, singleScatteringDielectric, multiScatteringDielectric );
		computeMultiscattering( material.dfg, material.diffuseColor, material.specularF90, singleScatteringMetallic, multiScatteringMetallic );
	#endif
	vec3 singleScattering = mix( singleScatteringDielectric, singleScatteringMetallic, material.metalness );
	vec3 multiScattering = mix( multiScatteringDielectric, multiScatteringMetallic, material.metalness );
	vec3 indirectSpecular = radiance * ( singleScattering + multiScattering );
	#ifdef USE_SHEEN
		float sheenAlbedo = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * sheenAlbedo;
		indirectSpecular *= sheenEnergyComp;
	#endif
	reflectedLight.indirectSpecular += indirectSpecular;
}
#define RE_Direct				RE_Direct_Physical
#define RE_Direct_RectArea		RE_Direct_RectArea_Physical
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Physical
#define RE_IndirectSpecular		RE_IndirectSpecular_Physical
float computeSpecularOcclusion( const in float dotNV, const in float ambientOcclusion, const in float roughness ) {
	return saturate( pow( dotNV + ambientOcclusion, exp2( - 16.0 * roughness - 1.0 ) ) - 1.0 + ambientOcclusion );
}
vec3 computeMultiBounceOcclusion( const in float visibility, const in vec3 albedo ) {
	vec3 a = 2.0404 * albedo - 0.3324;
	vec3 b = - 4.7951 * albedo + 0.6417;
	vec3 c = 2.7552 * albedo + 0.6903;
	return max( vec3( visibility ), ( ( visibility * a + b ) * visibility + c ) * visibility );
}`,jb=`
vec3 geometryPosition = - vViewPosition;
vec3 geometryNormal = normal;
vec3 geometryViewDir = ( isOrthographic ) ? vec3( 0, 0, 1 ) : normalize( vViewPosition );
vec3 geometryClearcoatNormal = vec3( 0.0 );
#ifdef USE_CLEARCOAT
	geometryClearcoatNormal = clearcoatNormal;
#endif
#ifdef USE_IRIDESCENCE
	float dotNVi = saturate( dot( normal, geometryViewDir ) );
	if ( material.iridescenceThickness == 0.0 ) {
		material.iridescence = 0.0;
	} else {
		material.iridescence = saturate( material.iridescence );
	}
	if ( material.iridescence > 0.0 ) {
		vec3 iridescenceFresnelDielectric = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.specularColor );
		vec3 iridescenceFresnelMetallic = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.diffuseColor );
		material.iridescenceFresnel = mix( iridescenceFresnelDielectric, iridescenceFresnelMetallic, material.metalness );
		material.iridescenceF0Dielectric = Schlick_to_F0( iridescenceFresnelDielectric, 1.0, dotNVi );
		material.iridescenceF0Metallic = Schlick_to_F0( iridescenceFresnelMetallic, 1.0, dotNVi );
	}
#endif
#ifdef STANDARD
	float dotNVms = saturate( dot( geometryNormal, geometryViewDir ) );
	material.dfg = textureLod( dfgLUT, vec2( material.roughness, dotNVms ), 0.0 ).rg;
	#if ( NUM_SUN_LIGHTS > 0 || NUM_DIR_LIGHTS > 0 || NUM_POINT_LIGHTS > 0 || NUM_SPOT_LIGHTS > 0 )
		float EssMs = material.dfg.x + material.dfg.y;
		material.multiScatteringCompensation = 1.0 + material.specularColorBlended * ( 1.0 / EssMs - 1.0 );
	#endif
#endif
IncidentLight directLight;
#if ( NUM_POINT_LIGHTS > 0 ) && defined( RE_Direct )
	PointLight pointLight;
	#if defined( USE_SHADOWMAP ) && NUM_POINT_LIGHT_SHADOWS > 0
	PointLightShadow pointLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHTS; i ++ ) {
		pointLight = pointLights[ i ];
		getPointLightInfo( pointLight, geometryPosition, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_POINT_LIGHT_SHADOWS ) && ( defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_BASIC ) )
		pointLightShadow = pointLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getPointShadow( pointShadowMap[ i ], pointLightShadow.shadowMapSize, pointLightShadow.shadowIntensity, pointLightShadow.shadowBias, pointLightShadow.shadowRadius, vPointShadowCoord[ i ], pointLightShadow.shadowCameraNear, pointLightShadow.shadowCameraFar ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_SPOT_LIGHTS > 0 ) && defined( RE_Direct )
	SpotLight spotLight;
	vec4 spotColor;
	vec3 spotLightCoord;
	bool inSpotLightMap;
	#if defined( USE_SHADOWMAP ) && NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHTS; i ++ ) {
		spotLight = spotLights[ i ];
		getSpotLightInfo( spotLight, geometryPosition, directLight );
		#if ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#define SPOT_LIGHT_MAP_INDEX UNROLLED_LOOP_INDEX
		#elif ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		#define SPOT_LIGHT_MAP_INDEX NUM_SPOT_LIGHT_MAPS
		#else
		#define SPOT_LIGHT_MAP_INDEX ( UNROLLED_LOOP_INDEX - NUM_SPOT_LIGHT_SHADOWS + NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#endif
		#if ( SPOT_LIGHT_MAP_INDEX < NUM_SPOT_LIGHT_MAPS )
			spotLightCoord = vSpotLightCoord[ i ].xyz / vSpotLightCoord[ i ].w;
			inSpotLightMap = all( lessThan( abs( spotLightCoord * 2. - 1. ), vec3( 1.0 ) ) );
			spotColor = texture2D( spotLightMap[ SPOT_LIGHT_MAP_INDEX ], spotLightCoord.xy );
			directLight.color = inSpotLightMap ? directLight.color * spotColor.rgb : directLight.color;
		#endif
		#undef SPOT_LIGHT_MAP_INDEX
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		spotLightShadow = spotLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( spotShadowMap[ i ], spotLightShadow.shadowMapSize, spotLightShadow.shadowIntensity, spotLightShadow.shadowBias, spotLightShadow.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_SUN_LIGHTS > 0 ) && defined( RE_Direct )
	SunLight sunLight;
	#if defined( USE_SHADOWMAP ) && NUM_SUN_LIGHT_SHADOWS > 0
	SunLightShadow sunLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SUN_LIGHTS; i ++ ) {
		sunLight = sunLights[ i ];
		getSunLightInfo( sunLight, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SUN_LIGHT_SHADOWS )
		sunLightShadow = sunLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getSunShadow( sunShadowMap[ i ], sunLightShadow, UNROLLED_LOOP_INDEX ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_DIR_LIGHTS > 0 ) && defined( RE_Direct )
	DirectionalLight directionalLight;
	#if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHTS; i ++ ) {
		directionalLight = directionalLights[ i ];
		getDirectionalLightInfo( directionalLight, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_DIR_LIGHT_SHADOWS )
		directionalLightShadow = directionalLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( directionalShadowMap[ i ], directionalLightShadow.shadowMapSize, directionalLightShadow.shadowIntensity, directionalLightShadow.shadowBias, directionalLightShadow.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_RECT_AREA_LIGHTS > 0 ) && defined( RE_Direct_RectArea )
	RectAreaLight rectAreaLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_RECT_AREA_LIGHTS; i ++ ) {
		rectAreaLight = rectAreaLights[ i ];
		RE_Direct_RectArea( rectAreaLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if defined( RE_IndirectDiffuse )
	vec3 irradiance = getAmbientLightIrradiance( ambientLightColor );
	#if ( NUM_HEMI_LIGHTS > 0 )
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {
			irradiance += getHemisphereLightIrradiance( hemisphereLights[ i ], geometryNormal );
		}
		#pragma unroll_loop_end
	#endif
	#if NUM_LIGHT_PROBE_GRIDS > 0
		vec3 probeWorldPos = ( ( vec4( geometryPosition, 1.0 ) - viewMatrix[ 3 ] ) * viewMatrix ).xyz;
		vec3 probeWorldNormal = transformNormalByInverseViewMatrix( geometryNormal, viewMatrix );
		int probeGrid = - 1;
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_LIGHT_PROBE_GRIDS; i ++ ) {
			if ( isInsideLightProbeGrid( probeWorldPos, probeWorldNormal, probesMin[ i ], probesMax[ i ], probesResolution[ i ] ) ) probeGrid = UNROLLED_LOOP_INDEX;
		}
		#pragma unroll_loop_end
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_LIGHT_PROBE_GRIDS; i ++ ) {
			if ( probeGrid == UNROLLED_LOOP_INDEX ) irradiance += getLightProbeGridIrradiance( probesSH[ i ], probesMin[ i ], probesMax[ i ], probesResolution[ i ], probeWorldPos, probeWorldNormal ) * probesIntensity[ i ];
		}
		#pragma unroll_loop_end
	#endif
#endif
#if defined( RE_IndirectSpecular )
	#ifdef USE_ANISOTROPY
		vec3 radianceNormal = getAnisotropyBentNormal( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
	#else
		vec3 radianceNormal = geometryNormal;
	#endif
	vec3 radiance = getIndirectLightRadiance( reflect( - geometryViewDir, radianceNormal ), radianceNormal, material.roughness );
	#ifdef USE_RETROREFLECTION
		radiance = mix( radiance, getIndirectLightRadiance( geometryViewDir, radianceNormal, material.roughness ), saturate( material.retroreflectivity ) );
	#endif
	vec3 clearcoatRadiance = vec3( 0.0 );
	#ifdef USE_CLEARCOAT
		clearcoatRadiance += getIndirectLightRadiance( reflect( - geometryViewDir, geometryClearcoatNormal ), geometryClearcoatNormal, material.clearcoatRoughness );
	#endif
#endif`,Gb=`#if defined( RE_IndirectDiffuse )
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		vec3 lightMapIrradiance = lightMapTexel.rgb * lightMapIntensity;
		irradiance += lightMapIrradiance;
	#endif
	#if defined( USE_ENVMAP ) && defined( ENVMAP_TYPE_PMREM )
		#if defined( STANDARD ) || defined( LAMBERT ) || defined( PHONG )
			irradiance += getIBLIrradiance( geometryNormal );
		#endif
	#endif
#endif
#if defined( USE_ENVMAP ) && defined( RE_IndirectSpecular )
	#ifdef USE_ANISOTROPY
		vec3 iblRadiance = getIBLAnisotropyRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
	#else
		vec3 iblRadiance = getIBLRadiance( geometryViewDir, geometryNormal, material.roughness );
	#endif
	#ifdef USE_RETROREFLECTION
		#ifdef USE_ANISOTROPY
			vec3 retroIBLRadiance = getIBLAnisotropyRetroRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
		#else
			vec3 retroIBLRadiance = getIBLRetroRadiance( geometryViewDir, geometryNormal, material.roughness );
		#endif
		iblRadiance = mix( iblRadiance, retroIBLRadiance, saturate( material.retroreflectivity ) );
	#endif
	radiance += iblRadiance;
	#ifdef USE_CLEARCOAT
		clearcoatRadiance += getIBLRadiance( geometryViewDir, geometryClearcoatNormal, material.clearcoatRoughness );
	#endif
#endif`,Hb=`#if defined( RE_IndirectDiffuse )
	RE_IndirectDiffuse( irradiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif
#if defined( RE_IndirectSpecular )
	RE_IndirectSpecular( radiance, clearcoatRadiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif`,Vb=`#if NUM_LIGHT_PROBE_GRIDS > 0
uniform highp sampler3D probesSH[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesMin[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesMax[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesResolution[ NUM_LIGHT_PROBE_GRIDS ];
uniform float probesIntensity[ NUM_LIGHT_PROBE_GRIDS ];
bool isInsideLightProbeGrid( vec3 worldPos, vec3 worldNormal, vec3 probesMin, vec3 probesMax, vec3 probesResolution ) {
	vec3 spacing = ( probesMax - probesMin ) / probesResolution;
	vec3 samplePos = worldPos + worldNormal * spacing * 0.5 * step( 1.5, probesResolution );
	vec3 margin = spacing * 0.01;
	return all( greaterThanEqual( samplePos, probesMin - margin ) ) && all( lessThanEqual( samplePos, probesMax + margin ) );
}
vec3 getLightProbeGridIrradiance( highp sampler3D probesSH, vec3 probesMin, vec3 probesMax, vec3 probesResolution, vec3 worldPos, vec3 worldNormal ) {
	vec3 res = probesResolution;
	vec3 gridRange = probesMax - probesMin;
	vec3 probeSpacing = gridRange / res;
	vec3 samplePos = worldPos + worldNormal * probeSpacing * 0.5;
	vec3 uvw = clamp( ( samplePos - probesMin ) / gridRange, 0.5 / res, 1.0 - 0.5 / res );
	float nz          = res.z;
	float paddedSlices = nz + 2.0;
	float atlasDepth  = 7.0 * paddedSlices;
	float uvZBase     = uvw.z * nz + 1.0;
	vec4 s0 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase                       ) / atlasDepth ), 0.0 );
	vec4 s1 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase +       paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s2 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 2.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s3 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 3.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s4 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 4.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s5 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 5.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s6 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 6.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec3 c0 = s0.xyz;
	vec3 c1 = vec3( s0.w, s1.xy );
	vec3 c2 = vec3( s1.zw, s2.x );
	vec3 c3 = s2.yzw;
	vec3 c4 = s3.xyz;
	vec3 c5 = vec3( s3.w, s4.xy );
	vec3 c6 = vec3( s4.zw, s5.x );
	vec3 c7 = s5.yzw;
	vec3 c8 = s6.xyz;
	float x = worldNormal.x, y = worldNormal.y, z = worldNormal.z;
	vec3 result = c0 * 0.886227;
	result += c1 * 2.0 * 0.511664 * y;
	result += c2 * 2.0 * 0.511664 * z;
	result += c3 * 2.0 * 0.511664 * x;
	result += c4 * 2.0 * 0.429043 * x * y;
	result += c5 * 2.0 * 0.429043 * y * z;
	result += c6 * ( 0.743125 * z * z - 0.247708 );
	result += c7 * 2.0 * 0.429043 * x * z;
	result += c8 * 0.429043 * ( x * x - y * y );
	return max( result, vec3( 0.0 ) );
}
#endif`,Wb=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	gl_FragDepth = vIsPerspective == 0.0 ? gl_FragCoord.z : log2( vFragDepth ) * logDepthBufFC * 0.5;
#endif`,qb=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	uniform float logDepthBufFC;
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,Xb=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,Jb=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	vFragDepth = 1.0 + gl_Position.w;
	vIsPerspective = float( isPerspectiveMatrix( projectionMatrix ) );
#endif`,Kb=`#ifdef USE_MAP
	vec4 sampledDiffuseColor = texture2D( map, vMapUv );
	#ifdef DECODE_VIDEO_TEXTURE
		sampledDiffuseColor = sRGBTransferEOTF( sampledDiffuseColor );
	#endif
	diffuseColor *= sampledDiffuseColor;
#endif`,Yb=`#ifdef USE_MAP
	uniform sampler2D map;
#endif`,Zb=`#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
	#if defined( USE_POINTS_UV )
		vec2 uv = vUv;
	#else
		vec2 uv = ( uvTransform * vec3( gl_PointCoord.x, 1.0 - gl_PointCoord.y, 1 ) ).xy;
	#endif
#endif
#ifdef USE_MAP
	diffuseColor *= texture2D( map, uv );
#endif
#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, uv ).g;
#endif`,Qb=`#if defined( USE_POINTS_UV )
	varying vec2 vUv;
#else
	#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
		uniform mat3 uvTransform;
	#endif
#endif
#ifdef USE_MAP
	uniform sampler2D map;
#endif
#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,$b=`float metalnessFactor = metalness;
#ifdef USE_METALNESSMAP
	vec4 texelMetalness = texture2D( metalnessMap, vMetalnessMapUv );
	metalnessFactor *= texelMetalness.b;
#endif`,ep=`#ifdef USE_METALNESSMAP
	uniform sampler2D metalnessMap;
#endif`,tp=`#ifdef USE_INSTANCING_MORPH
	float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	float morphTargetBaseInfluence = texelFetch( morphTexture, ivec2( 0, gl_InstanceID ), 0 ).r;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		morphTargetInfluences[i] =  texelFetch( morphTexture, ivec2( i + 1, gl_InstanceID ), 0 ).r;
	}
#endif`,ap=`#if defined( USE_MORPHCOLORS )
	#if defined( USE_COLOR_ALPHA )
		vColor *= morphTargetBaseInfluence;
	#elif defined( USE_COLOR )
		vColor.rgb *= morphTargetBaseInfluence;
	#endif
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		#if defined( USE_COLOR_ALPHA )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor += getMorph( gl_VertexID, i, 2 ) * morphTargetInfluences[ i ];
		#elif defined( USE_COLOR )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor.rgb += getMorph( gl_VertexID, i, 2 ).rgb * morphTargetInfluences[ i ];
		#endif
	}
#endif`,np=`#ifdef USE_MORPHNORMALS
	objectNormal *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) objectNormal += getMorph( gl_VertexID, i, 1 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,ip=`#ifdef USE_MORPHTARGETS
	#ifndef USE_INSTANCING_MORPH
		uniform float morphTargetBaseInfluence;
		uniform float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	#endif
	uniform sampler2DArray morphTargetsTexture;
	uniform ivec2 morphTargetsTextureSize;
	vec4 getMorph( const in int vertexIndex, const in int morphTargetIndex, const in int offset ) {
		int texelIndex = vertexIndex * MORPHTARGETS_TEXTURE_STRIDE + offset;
		int y = texelIndex / morphTargetsTextureSize.x;
		int x = texelIndex - y * morphTargetsTextureSize.x;
		ivec3 morphUV = ivec3( x, y, morphTargetIndex );
		return texelFetch( morphTargetsTexture, morphUV, 0 );
	}
#endif`,sp=`#ifdef USE_MORPHTARGETS
	transformed *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) transformed += getMorph( gl_VertexID, i, 0 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,rp=`float faceDirection = gl_FrontFacing ? 1.0 : - 1.0;
#ifdef FLAT_SHADED
	vec3 fdx = dFdx( vViewPosition );
	vec3 fdy = dFdy( vViewPosition );
	vec3 normal = normalize( cross( fdx, fdy ) );
#else
	vec3 normal = normalize( vNormal );
	#ifdef DOUBLE_SIDED
		normal *= faceDirection;
	#endif
#endif
#if defined( USE_NORMALMAP_TANGENTSPACE ) || defined( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY )
	#ifdef USE_TANGENT
		mat3 tbn = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn = getTangentFrame( - vViewPosition, normal,
		#if defined( USE_NORMALMAP )
			vNormalMapUv
		#elif defined( USE_CLEARCOAT_NORMALMAP )
			vClearcoatNormalMapUv
		#else
			vUv
		#endif
		);
	#endif
	#ifdef DOUBLE_SIDED
		tbn[0] *= faceDirection;
		tbn[1] *= faceDirection;
	#endif
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	#ifdef USE_TANGENT
		mat3 tbn2 = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn2 = getTangentFrame( - vViewPosition, normal, vClearcoatNormalMapUv );
	#endif
	#ifdef DOUBLE_SIDED
		tbn2[0] *= faceDirection;
		tbn2[1] *= faceDirection;
	#endif
#endif
vec3 nonPerturbedNormal = normal;`,op=`#ifdef USE_NORMALMAP_OBJECTSPACE
	normal = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	#ifdef FLIP_SIDED
		normal = - normal;
	#endif
	#ifdef DOUBLE_SIDED
		normal = normal * faceDirection;
	#endif
	normal = normalize( normalMatrix * normal );
#elif defined( USE_NORMALMAP_TANGENTSPACE )
	vec3 mapN = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	#if defined( USE_PACKED_NORMALMAP )
		mapN = vec3( mapN.xy, sqrt( saturate( 1.0 - dot( mapN.xy, mapN.xy ) ) ) );
	#endif
	mapN.xy *= normalScale;
	normal = normalize( tbn * mapN );
#elif defined( USE_BUMPMAP )
	normal = perturbNormalArb( - vViewPosition, normal, dHdxy_fwd(), faceDirection );
#endif`,cp=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,hp=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,lp=`#ifndef FLAT_SHADED
	vNormal = normalize( transformedNormal );
	#ifdef USE_TANGENT
		vTangent = normalize( transformedTangent );
		vBitangent = normalize( cross( vNormal, vTangent ) * tangent.w );
		#ifdef FLIP_SIDED
			vBitangent = - vBitangent;
		#endif
	#endif
#endif`,dp=`#ifdef USE_NORMALMAP
	uniform sampler2D normalMap;
	uniform vec2 normalScale;
#endif
#ifdef USE_NORMALMAP_OBJECTSPACE
	uniform mat3 normalMatrix;
#endif
#if ! defined ( USE_TANGENT ) && ( defined ( USE_NORMALMAP_TANGENTSPACE ) || defined ( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY ) )
	mat3 getTangentFrame( vec3 eye_pos, vec3 surf_norm, vec2 uv ) {
		vec3 q0 = dFdx( eye_pos.xyz );
		vec3 q1 = dFdy( eye_pos.xyz );
		vec2 st0 = dFdx( uv.st );
		vec2 st1 = dFdy( uv.st );
		vec3 N = surf_norm;
		vec3 q1perp = cross( q1, N );
		vec3 q0perp = cross( N, q0 );
		vec3 T = q1perp * st0.x + q0perp * st1.x;
		vec3 B = q1perp * st0.y + q0perp * st1.y;
		float det = max( dot( T, T ), dot( B, B ) );
		float scale = ( det == 0.0 ) ? 0.0 : inversesqrt( det );
		return mat3( T * scale, B * scale, N );
	}
#endif`,fp=`#ifdef USE_CLEARCOAT
	vec3 clearcoatNormal = nonPerturbedNormal;
#endif`,up=`#ifdef USE_CLEARCOAT_NORMALMAP
	vec3 clearcoatMapN = texture2D( clearcoatNormalMap, vClearcoatNormalMapUv ).xyz * 2.0 - 1.0;
	clearcoatMapN.xy *= clearcoatNormalScale;
	clearcoatNormal = normalize( tbn2 * clearcoatMapN );
#endif`,bp=`#ifdef USE_CLEARCOATMAP
	uniform sampler2D clearcoatMap;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform sampler2D clearcoatNormalMap;
	uniform vec2 clearcoatNormalScale;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform sampler2D clearcoatRoughnessMap;
#endif`,pp=`#ifdef USE_IRIDESCENCEMAP
	uniform sampler2D iridescenceMap;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform sampler2D iridescenceThicknessMap;
#endif`,mp=`#ifdef OPAQUE
diffuseColor.a = 1.0;
#endif
#ifdef USE_TRANSMISSION
diffuseColor.a *= material.transmissionAlpha;
#endif
gl_FragColor = vec4( outgoingLight, diffuseColor.a );`,gp=`vec3 packNormalToRGB( const in vec3 normal ) {
	return normalize( normal ) * 0.5 + 0.5;
}
vec3 unpackRGBToNormal( const in vec3 rgb ) {
	return 2.0 * rgb.xyz - 1.0;
}
const float PackUpscale = 256. / 255.;const float UnpackDownscale = 255. / 256.;const float ShiftRight8 = 1. / 256.;
const float Inv255 = 1. / 255.;
const vec4 PackFactors = vec4( 1.0, 256.0, 256.0 * 256.0, 256.0 * 256.0 * 256.0 );
const vec2 UnpackFactors2 = vec2( UnpackDownscale, 1.0 / PackFactors.g );
const vec3 UnpackFactors3 = vec3( UnpackDownscale / PackFactors.rg, 1.0 / PackFactors.b );
const vec4 UnpackFactors4 = vec4( UnpackDownscale / PackFactors.rgb, 1.0 / PackFactors.a );
vec4 packDepthToRGBA( const in float v ) {
	if( v <= 0.0 )
		return vec4( 0., 0., 0., 0. );
	if( v >= 1.0 )
		return vec4( 1., 1., 1., 1. );
	float vuf;
	float af = modf( v * PackFactors.a, vuf );
	float bf = modf( vuf * ShiftRight8, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec4( vuf * Inv255, gf * PackUpscale, bf * PackUpscale, af );
}
vec3 packDepthToRGB( const in float v ) {
	if( v <= 0.0 )
		return vec3( 0., 0., 0. );
	if( v >= 1.0 )
		return vec3( 1., 1., 1. );
	float vuf;
	float bf = modf( v * PackFactors.b, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec3( vuf * Inv255, gf * PackUpscale, bf );
}
vec2 packDepthToRG( const in float v ) {
	if( v <= 0.0 )
		return vec2( 0., 0. );
	if( v >= 1.0 )
		return vec2( 1., 1. );
	float vuf;
	float gf = modf( v * 256., vuf );
	return vec2( vuf * Inv255, gf );
}
float unpackRGBAToDepth( const in vec4 v ) {
	return dot( v, UnpackFactors4 );
}
float unpackRGBToDepth( const in vec3 v ) {
	return dot( v, UnpackFactors3 );
}
float unpackRGToDepth( const in vec2 v ) {
	return v.r * UnpackFactors2.r + v.g * UnpackFactors2.g;
}
vec4 pack2HalfToRGBA( const in vec2 v ) {
	vec4 r = vec4( v.x, fract( v.x * 255.0 ), v.y, fract( v.y * 255.0 ) );
	return vec4( r.x - r.y / 255.0, r.y, r.z - r.w / 255.0, r.w );
}
vec2 unpackRGBATo2Half( const in vec4 v ) {
	return vec2( v.x + ( v.y / 255.0 ), v.z + ( v.w / 255.0 ) );
}
float viewZToOrthographicDepth( const in float viewZ, const in float near, const in float far ) {
	return ( viewZ + near ) / ( near - far );
}
float orthographicDepthToViewZ( const in float depth, const in float near, const in float far ) {
	#ifdef USE_REVERSED_DEPTH_BUFFER
	
		return depth * ( far - near ) - far;
	#else
		return depth * ( near - far ) - near;
	#endif
}
float viewZToPerspectiveDepth( const in float viewZ, const in float near, const in float far ) {
	return ( ( near + viewZ ) * far ) / ( ( far - near ) * viewZ );
}
float perspectiveDepthToViewZ( const in float depth, const in float near, const in float far ) {
	
	#ifdef USE_REVERSED_DEPTH_BUFFER
		return ( near * far ) / ( ( near - far ) * depth - near );
	#else
		return ( near * far ) / ( ( far - near ) * depth - far );
	#endif
}`,xp=`#ifdef PREMULTIPLIED_ALPHA
	gl_FragColor.rgb *= gl_FragColor.a;
#endif`,vp=`vec4 mvPosition = vec4( transformed, 1.0 );
#ifdef USE_BATCHING
	mvPosition = batchingMatrix * mvPosition;
#endif
#ifdef USE_INSTANCING
	mvPosition = instanceMatrix * mvPosition;
#endif
mvPosition = modelViewMatrix * mvPosition;
gl_Position = projectionMatrix * mvPosition;`,yp=`#ifdef DITHERING
	gl_FragColor.rgb = dithering( gl_FragColor.rgb );
#endif`,Mp=`#ifdef DITHERING
	vec3 dithering( vec3 color ) {
		float grid_position = rand( gl_FragCoord.xy );
		vec3 dither_shift_RGB = vec3( 0.25 / 255.0, -0.25 / 255.0, 0.25 / 255.0 );
		dither_shift_RGB = mix( 2.0 * dither_shift_RGB, -2.0 * dither_shift_RGB, grid_position );
		return color + dither_shift_RGB;
	}
#endif`,_p=`float roughnessFactor = roughness;
#ifdef USE_ROUGHNESSMAP
	vec4 texelRoughness = texture2D( roughnessMap, vRoughnessMapUv );
	roughnessFactor *= texelRoughness.g;
#endif`,wp=`#ifdef USE_ROUGHNESSMAP
	uniform sampler2D roughnessMap;
#endif`,Sp=`#if NUM_SPOT_LIGHT_COORDS > 0
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#if NUM_SPOT_LIGHT_MAPS > 0
	uniform sampler2D spotLightMap[ NUM_SPOT_LIGHT_MAPS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
		#define SUN_LIGHT_CASCADES 2
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow sunShadowMap[ NUM_SUN_LIGHT_SHADOWS ];
		#else
			uniform sampler2D sunShadowMap[ NUM_SUN_LIGHT_SHADOWS ];
		#endif
		uniform mat4 sunShadowMatrix[ NUM_SUN_LIGHT_SHADOWS * SUN_LIGHT_CASCADES ];
		uniform vec4 sunShadowCascade[ NUM_SUN_LIGHT_SHADOWS * SUN_LIGHT_CASCADES ];
		varying vec4 vSunShadowWorldPosition;
		varying vec3 vSunShadowWorldNormal;
		struct SunLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SunLightShadow sunLightShadows[ NUM_SUN_LIGHT_SHADOWS ];
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];
		#else
			uniform sampler2D directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];
		#endif
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];
		#else
			uniform sampler2D spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];
		#endif
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform samplerCubeShadow pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];
		#elif defined( SHADOWMAP_TYPE_BASIC )
			uniform samplerCube pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];
		#endif
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
	#if defined( SHADOWMAP_TYPE_PCF )
		float interleavedGradientNoise( vec2 position ) {
			return fract( 52.9829189 * fract( dot( position, vec2( 0.06711056, 0.00583715 ) ) ) );
		}
		vec2 vogelDiskSample( int sampleIndex, int samplesCount, float phi ) {
			const float goldenAngle = 2.399963229728653;
			float r = sqrt( ( float( sampleIndex ) + 0.5 ) / float( samplesCount ) );
			float theta = float( sampleIndex ) * goldenAngle + phi;
			return vec2( cos( theta ), sin( theta ) ) * r;
		}
	#endif
	#if defined( SHADOWMAP_TYPE_PCF )
		float getShadow( sampler2DShadow shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				vec2 texelSize = vec2( 1.0 ) / shadowMapSize;
				vec2 radius = shadowRadius * texelSize;
				float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2;
				shadow = (
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 0, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 1, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 2, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 3, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 4, 5, phi ) * radius, shadowCoord.z ) )
				) * 0.2;
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#elif defined( SHADOWMAP_TYPE_VSM )
		float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				vec2 distribution = textureLod( shadowMap, shadowCoord.xy, 0.0 ).rg;
				float mean = distribution.x;
				float variance = distribution.y * distribution.y;
				#ifdef USE_REVERSED_DEPTH_BUFFER
					float hard_shadow = step( mean, shadowCoord.z );
				#else
					float hard_shadow = step( shadowCoord.z, mean );
				#endif
				
				if ( hard_shadow == 1.0 ) {
					shadow = 1.0;
				} else {
					variance = max( variance, 0.0000001 );
					float d = shadowCoord.z - mean;
					float p_max = variance / ( variance + d * d );
					p_max = clamp( ( p_max - 0.3 ) / 0.65, 0.0, 1.0 );
					shadow = max( hard_shadow, p_max );
				}
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#else
		float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				float depth = textureLod( shadowMap, shadowCoord.xy, 0.0 ).r;
				#ifdef USE_REVERSED_DEPTH_BUFFER
					shadow = step( depth, shadowCoord.z );
				#else
					shadow = step( shadowCoord.z, depth );
				#endif
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#endif
	#if NUM_SUN_LIGHT_SHADOWS > 0
		float getSunShadow(
			#if defined( SHADOWMAP_TYPE_PCF )
				sampler2DShadow shadowMap,
			#else
				sampler2D shadowMap,
			#endif
			SunLightShadow sunLightShadow,
			int shadowIndex
		) {
			vec4 shadowWorldPosition = vec4( vSunShadowWorldPosition.xyz + vSunShadowWorldNormal * sunLightShadow.shadowNormalBias, 1.0 );
			float viewDepth = vSunShadowWorldPosition.w;
			int cascadeOffset = shadowIndex * SUN_LIGHT_CASCADES;
			float shadow = 1.0;
			for ( int i = SUN_LIGHT_CASCADES - 1; i >= 0; i -- ) {
				vec4 cascade = sunShadowCascade[ cascadeOffset + i ];
				if ( viewDepth >= cascade.x && viewDepth < cascade.y ) {
					float cascadeShadow = getShadow(
						shadowMap,
						sunLightShadow.shadowMapSize,
						sunLightShadow.shadowIntensity,
						sunLightShadow.shadowBias,
						sunLightShadow.shadowRadius,
						sunShadowMatrix[ cascadeOffset + i ] * shadowWorldPosition
					);
					shadow = mix( cascadeShadow, shadow, smoothstep( cascade.z, cascade.y, viewDepth ) );
				}
			}
			return shadow;
		}
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
	#if defined( SHADOWMAP_TYPE_PCF )
	float getPointShadow( samplerCubeShadow shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {
		float shadow = 1.0;
		vec3 lightToPosition = shadowCoord.xyz;
		vec3 bd3D = normalize( lightToPosition );
		vec3 absVec = abs( lightToPosition );
		float viewSpaceZ = max( max( absVec.x, absVec.y ), absVec.z );
		if ( viewSpaceZ - shadowCameraFar <= 0.0 && viewSpaceZ - shadowCameraNear >= 0.0 ) {
			float lightDistance = length( lightToPosition );
			float depthRange = shadowCameraFar - shadowCameraNear;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				float depthA = - shadowCameraNear / depthRange - shadowBias;
				float depthB = shadowCameraNear * shadowCameraFar / ( depthRange * lightDistance );
			#else
				float depthA = shadowCameraFar / depthRange + shadowBias;
				float depthB = - shadowCameraNear * shadowCameraFar / ( depthRange * lightDistance );
			#endif
			float texelSize = shadowRadius / shadowMapSize.x;
			vec3 absDir = abs( bd3D );
			vec3 tangent = absDir.x > absDir.z ? vec3( 0.0, 1.0, 0.0 ) : vec3( 1.0, 0.0, 0.0 );
			tangent = normalize( cross( bd3D, tangent ) );
			vec3 bitangent = cross( bd3D, tangent );
			float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2;
			shadow = 0.0;
			for ( int i = 0; i < 5; i ++ ) {
				vec2 offset = vogelDiskSample( i, 5, phi );
				vec3 direction = bd3D + ( tangent * offset.x + bitangent * offset.y ) * texelSize;
				vec3 absDirection = abs( direction );
				float dp = depthA + depthB / max( max( absDirection.x, absDirection.y ), absDirection.z );
				shadow += texture( shadowMap, vec4( direction, dp ) );
			}
			shadow *= 0.2;
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
	#elif defined( SHADOWMAP_TYPE_BASIC )
	float getPointShadow( samplerCube shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {
		float shadow = 1.0;
		vec3 lightToPosition = shadowCoord.xyz;
		vec3 absVec = abs( lightToPosition );
		float viewSpaceZ = max( max( absVec.x, absVec.y ), absVec.z );
		if ( viewSpaceZ - shadowCameraFar <= 0.0 && viewSpaceZ - shadowCameraNear >= 0.0 ) {
			float dp = ( shadowCameraFar * ( viewSpaceZ - shadowCameraNear ) ) / ( viewSpaceZ * ( shadowCameraFar - shadowCameraNear ) );
			dp += shadowBias;
			vec3 bd3D = normalize( lightToPosition );
			float depth = textureLod( shadowMap, bd3D, 0.0 ).r;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				depth = 1.0 - depth;
			#endif
			shadow = step( dp, depth );
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
	#endif
	#endif
#endif`,Ap=`#if NUM_SPOT_LIGHT_COORDS > 0
	uniform mat4 spotLightMatrix[ NUM_SPOT_LIGHT_COORDS ];
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
		varying vec4 vSunShadowWorldPosition;
		varying vec3 vSunShadowWorldNormal;
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		uniform mat4 directionalShadowMatrix[ NUM_DIR_LIGHT_SHADOWS ];
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		uniform mat4 pointShadowMatrix[ NUM_POINT_LIGHT_SHADOWS ];
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
#endif`,Ep=`#if ( defined( USE_SHADOWMAP ) && ( NUM_DIR_LIGHT_SHADOWS > 0 || NUM_SUN_LIGHT_SHADOWS > 0 || NUM_POINT_LIGHT_SHADOWS > 0 ) ) || ( NUM_SPOT_LIGHT_COORDS > 0 )
	#ifdef HAS_NORMAL
		vec3 shadowWorldNormal = transformNormalByInverseViewMatrix( transformedNormal, viewMatrix );
	#else
		vec3 shadowWorldNormal = vec3( 0.0 );
	#endif
	vec4 shadowWorldPosition;
#endif
#if defined( USE_SHADOWMAP )
	#if NUM_SUN_LIGHT_SHADOWS > 0
		vSunShadowWorldPosition = vec4( worldPosition.xyz, - mvPosition.z );
		vSunShadowWorldNormal = shadowWorldNormal;
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * directionalLightShadows[ i ].shadowNormalBias, 0 );
			vDirectionalShadowCoord[ i ] = directionalShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * pointLightShadows[ i ].shadowNormalBias, 0 );
			vPointShadowCoord[ i ] = pointShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
#endif
#if NUM_SPOT_LIGHT_COORDS > 0
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_COORDS; i ++ ) {
		shadowWorldPosition = worldPosition;
		#if ( defined( USE_SHADOWMAP ) && UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
			shadowWorldPosition.xyz += shadowWorldNormal * spotLightShadows[ i ].shadowNormalBias;
		#endif
		vSpotLightCoord[ i ] = spotLightMatrix[ i ] * shadowWorldPosition;
	}
	#pragma unroll_loop_end
#endif`,Tp=`float getShadowMask() {
	float shadow = 1.0;
	#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
	SunLightShadow sunLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SUN_LIGHT_SHADOWS; i ++ ) {
		sunLight = sunLightShadows[ i ];
		shadow *= receiveShadow ? getSunShadow( sunShadowMap[ i ], sunLight, UNROLLED_LOOP_INDEX ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
		directionalLight = directionalLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( directionalShadowMap[ i ], directionalLight.shadowMapSize, directionalLight.shadowIntensity, directionalLight.shadowBias, directionalLight.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_SHADOWS; i ++ ) {
		spotLight = spotLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( spotShadowMap[ i ], spotLight.shadowMapSize, spotLight.shadowIntensity, spotLight.shadowBias, spotLight.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0 && ( defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_BASIC ) )
	PointLightShadow pointLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
		pointLight = pointLightShadows[ i ];
		shadow *= receiveShadow ? getPointShadow( pointShadowMap[ i ], pointLight.shadowMapSize, pointLight.shadowIntensity, pointLight.shadowBias, pointLight.shadowRadius, vPointShadowCoord[ i ], pointLight.shadowCameraNear, pointLight.shadowCameraFar ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#endif
	return shadow;
}`,Rp=`#ifdef USE_SKINNING
	mat4 boneMatX = getBoneMatrix( skinIndex.x );
	mat4 boneMatY = getBoneMatrix( skinIndex.y );
	mat4 boneMatZ = getBoneMatrix( skinIndex.z );
	mat4 boneMatW = getBoneMatrix( skinIndex.w );
#endif`,Ip=`#ifdef USE_SKINNING
	uniform mat4 bindMatrix;
	uniform mat4 bindMatrixInverse;
	uniform highp sampler2D boneTexture;
	mat4 getBoneMatrix( const in float i ) {
		int size = textureSize( boneTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( boneTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( boneTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( boneTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( boneTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
#endif`,Cp=`#ifdef USE_SKINNING
	vec4 skinVertex = bindMatrix * vec4( transformed, 1.0 );
	vec4 skinned = vec4( 0.0 );
	skinned += boneMatX * skinVertex * skinWeight.x;
	skinned += boneMatY * skinVertex * skinWeight.y;
	skinned += boneMatZ * skinVertex * skinWeight.z;
	skinned += boneMatW * skinVertex * skinWeight.w;
	transformed = ( bindMatrixInverse * skinned ).xyz;
#endif`,kp=`#ifdef USE_SKINNING
	mat4 skinMatrix = mat4( 0.0 );
	skinMatrix += skinWeight.x * boneMatX;
	skinMatrix += skinWeight.y * boneMatY;
	skinMatrix += skinWeight.z * boneMatZ;
	skinMatrix += skinWeight.w * boneMatW;
	skinMatrix = bindMatrixInverse * skinMatrix * bindMatrix;
	objectNormal = vec4( skinMatrix * vec4( objectNormal, 0.0 ) ).xyz;
	#ifdef USE_TANGENT
		objectTangent = vec4( skinMatrix * vec4( objectTangent, 0.0 ) ).xyz;
	#endif
#endif`,Pp=`float specularStrength;
#ifdef USE_SPECULARMAP
	vec4 texelSpecular = texture2D( specularMap, vSpecularMapUv );
	specularStrength = texelSpecular.r;
#else
	specularStrength = 1.0;
#endif`,Np=`#ifdef USE_SPECULARMAP
	uniform sampler2D specularMap;
#endif`,Fp=`#if defined( TONE_MAPPING )
	gl_FragColor.rgb = toneMapping( gl_FragColor.rgb );
#endif`,Dp=`#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
uniform float toneMappingExposure;
vec3 LinearToneMapping( vec3 color ) {
	return saturate( toneMappingExposure * color );
}
vec3 ReinhardToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	return saturate( color / ( vec3( 1.0 ) + color ) );
}
vec3 CineonToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	color = max( vec3( 0.0 ), color - 0.004 );
	return pow( ( color * ( 6.2 * color + 0.5 ) ) / ( color * ( 6.2 * color + 1.7 ) + 0.06 ), vec3( 2.2 ) );
}
vec3 RRTAndODTFit( vec3 v ) {
	vec3 a = v * ( v + 0.0245786 ) - 0.000090537;
	vec3 b = v * ( 0.983729 * v + 0.4329510 ) + 0.238081;
	return a / b;
}
vec3 ACESFilmicToneMapping( vec3 color ) {
	const mat3 ACESInputMat = mat3(
		vec3( 0.59719, 0.07600, 0.02840 ),		vec3( 0.35458, 0.90834, 0.13383 ),
		vec3( 0.04823, 0.01566, 0.83777 )
	);
	const mat3 ACESOutputMat = mat3(
		vec3(  1.60475, -0.10208, -0.00327 ),		vec3( -0.53108,  1.10813, -0.07276 ),
		vec3( -0.07367, -0.00605,  1.07602 )
	);
	color *= toneMappingExposure / 0.6;
	color = ACESInputMat * color;
	color = RRTAndODTFit( color );
	color = ACESOutputMat * color;
	return saturate( color );
}
const mat3 LINEAR_REC2020_TO_LINEAR_SRGB = mat3(
	vec3( 1.6605, - 0.1246, - 0.0182 ),
	vec3( - 0.5876, 1.1329, - 0.1006 ),
	vec3( - 0.0728, - 0.0083, 1.1187 )
);
const mat3 LINEAR_SRGB_TO_LINEAR_REC2020 = mat3(
	vec3( 0.6274, 0.0691, 0.0164 ),
	vec3( 0.3293, 0.9195, 0.0880 ),
	vec3( 0.0433, 0.0113, 0.8956 )
);
vec3 agxDefaultContrastApprox( vec3 x ) {
	vec3 x2 = x * x;
	vec3 x4 = x2 * x2;
	return + 15.5 * x4 * x2
		- 40.14 * x4 * x
		+ 31.96 * x4
		- 6.868 * x2 * x
		+ 0.4298 * x2
		+ 0.1191 * x
		- 0.00232;
}
vec3 AgXToneMapping( vec3 color ) {
	const mat3 AgXInsetMatrix = mat3(
		vec3( 0.856627153315983, 0.137318972929847, 0.11189821299995 ),
		vec3( 0.0951212405381588, 0.761241990602591, 0.0767994186031903 ),
		vec3( 0.0482516061458583, 0.101439036467562, 0.811302368396859 )
	);
	const mat3 AgXOutsetMatrix = mat3(
		vec3( 1.1271005818144368, - 0.1413297634984383, - 0.14132976349843826 ),
		vec3( - 0.11060664309660323, 1.157823702216272, - 0.11060664309660294 ),
		vec3( - 0.016493938717834573, - 0.016493938717834257, 1.2519364065950405 )
	);
	const float AgxMinEv = - 12.47393;	const float AgxMaxEv = 4.026069;
	color *= toneMappingExposure;
	color = LINEAR_SRGB_TO_LINEAR_REC2020 * color;
	color = AgXInsetMatrix * color;
	color = max( color, 1e-10 );	color = log2( color );
	color = ( color - AgxMinEv ) / ( AgxMaxEv - AgxMinEv );
	color = clamp( color, 0.0, 1.0 );
	color = agxDefaultContrastApprox( color );
	color = AgXOutsetMatrix * color;
	color = pow( max( vec3( 0.0 ), color ), vec3( 2.2 ) );
	color = LINEAR_REC2020_TO_LINEAR_SRGB * color;
	color = clamp( color, 0.0, 1.0 );
	return color;
}
vec3 NeutralToneMapping( vec3 color ) {
	const float StartCompression = 0.8 - 0.04;
	const float Desaturation = 0.15;
	color *= toneMappingExposure;
	float x = min( color.r, min( color.g, color.b ) );
	float offset = x < 0.08 ? x - 6.25 * x * x : 0.04;
	color -= offset;
	float peak = max( color.r, max( color.g, color.b ) );
	if ( peak < StartCompression ) return color;
	float d = 1. - StartCompression;
	float newPeak = 1. - d * d / ( peak + d - StartCompression );
	color *= newPeak / peak;
	float g = 1. - 1. / ( Desaturation * ( peak - newPeak ) + 1. );
	return mix( color, vec3( newPeak ), g );
}
vec3 CustomToneMapping( vec3 color ) { return color; }`,Lp=`#ifdef USE_TRANSMISSION
	material.transmission = transmission;
	material.transmissionAlpha = 1.0;
	material.thickness = thickness;
	material.attenuationDistance = attenuationDistance;
	material.attenuationColor = attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		material.transmission *= texture2D( transmissionMap, vTransmissionMapUv ).r;
	#endif
	#ifdef USE_THICKNESSMAP
		material.thickness *= texture2D( thicknessMap, vThicknessMapUv ).g;
	#endif
	vec3 pos = vWorldPosition;
	vec3 v = normalize( cameraPosition - pos );
	vec3 n = transformNormalByInverseViewMatrix( normal, viewMatrix );
	vec4 transmitted = getIBLVolumeRefraction(
		n, v, material.roughness, material.diffuseContribution, material.specularColorBlended, material.specularF90,
		pos, modelMatrix, viewMatrix, projectionMatrix, material.dispersion, material.ior, material.thickness,
		material.attenuationColor, material.attenuationDistance );
	material.transmissionAlpha = mix( material.transmissionAlpha, transmitted.a, material.transmission );
	totalDiffuse = mix( totalDiffuse, transmitted.rgb, material.transmission );
#endif`,Up=`#ifdef USE_TRANSMISSION
	uniform float transmission;
	uniform float thickness;
	uniform float attenuationDistance;
	uniform vec3 attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		uniform sampler2D transmissionMap;
	#endif
	#ifdef USE_THICKNESSMAP
		uniform sampler2D thicknessMap;
	#endif
	uniform vec2 transmissionSamplerSize;
	uniform sampler2D transmissionSamplerMap;
	uniform mat4 modelMatrix;
	uniform mat4 projectionMatrix;
	varying vec3 vWorldPosition;
	float w0( float a ) {
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - a + 3.0 ) - 3.0 ) + 1.0 );
	}
	float w1( float a ) {
		return ( 1.0 / 6.0 ) * ( a *  a * ( 3.0 * a - 6.0 ) + 4.0 );
	}
	float w2( float a ){
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - 3.0 * a + 3.0 ) + 3.0 ) + 1.0 );
	}
	float w3( float a ) {
		return ( 1.0 / 6.0 ) * ( a * a * a );
	}
	float g0( float a ) {
		return w0( a ) + w1( a );
	}
	float g1( float a ) {
		return w2( a ) + w3( a );
	}
	float h0( float a ) {
		return - 1.0 + w1( a ) / ( w0( a ) + w1( a ) );
	}
	float h1( float a ) {
		return 1.0 + w3( a ) / ( w2( a ) + w3( a ) );
	}
	vec4 bicubic( sampler2D tex, vec2 uv, vec4 texelSize, float lod ) {
		uv = uv * texelSize.zw + 0.5;
		vec2 iuv = floor( uv );
		vec2 fuv = fract( uv );
		float g0x = g0( fuv.x );
		float g1x = g1( fuv.x );
		float h0x = h0( fuv.x );
		float h1x = h1( fuv.x );
		float h0y = h0( fuv.y );
		float h1y = h1( fuv.y );
		vec2 p0 = ( vec2( iuv.x + h0x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p1 = ( vec2( iuv.x + h1x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p2 = ( vec2( iuv.x + h0x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		vec2 p3 = ( vec2( iuv.x + h1x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		return g0( fuv.y ) * ( g0x * textureLod( tex, p0, lod ) + g1x * textureLod( tex, p1, lod ) ) +
			g1( fuv.y ) * ( g0x * textureLod( tex, p2, lod ) + g1x * textureLod( tex, p3, lod ) );
	}
	vec4 textureBicubic( sampler2D sampler, vec2 uv, float lod ) {
		vec2 fLodSize = vec2( textureSize( sampler, int( lod ) ) );
		vec2 cLodSize = vec2( textureSize( sampler, int( lod + 1.0 ) ) );
		vec2 fLodSizeInv = 1.0 / fLodSize;
		vec2 cLodSizeInv = 1.0 / cLodSize;
		vec4 fSample = bicubic( sampler, uv, vec4( fLodSizeInv, fLodSize ), floor( lod ) );
		vec4 cSample = bicubic( sampler, uv, vec4( cLodSizeInv, cLodSize ), ceil( lod ) );
		return mix( fSample, cSample, fract( lod ) );
	}
	vec3 getVolumeTransmissionRay( const in vec3 n, const in vec3 v, const in float thickness, const in float ior, const in mat4 modelMatrix ) {
		vec3 refractionVector = refract( - v, normalize( n ), 1.0 / ior );
		vec3 modelScale;
		modelScale.x = length( vec3( modelMatrix[ 0 ].xyz ) );
		modelScale.y = length( vec3( modelMatrix[ 1 ].xyz ) );
		modelScale.z = length( vec3( modelMatrix[ 2 ].xyz ) );
		return normalize( refractionVector ) * thickness * modelScale;
	}
	float applyIorToRoughness( const in float roughness, const in float ior ) {
		return roughness * clamp( ior * 2.0 - 2.0, 0.0, 1.0 );
	}
	vec4 getTransmissionSample( const in vec2 fragCoord, const in float roughness, const in float ior ) {
		float lod = log2( transmissionSamplerSize.x ) * applyIorToRoughness( roughness, ior );
		return textureBicubic( transmissionSamplerMap, fragCoord.xy, lod );
	}
	vec3 volumeAttenuation( const in float transmissionDistance, const in vec3 attenuationColor, const in float attenuationDistance ) {
		if ( isinf( attenuationDistance ) ) {
			return vec3( 1.0 );
		} else {
			vec3 attenuationCoefficient = -log( attenuationColor ) / attenuationDistance;
			vec3 transmittance = exp( - attenuationCoefficient * transmissionDistance );			return transmittance;
		}
	}
	vec4 getIBLVolumeRefraction( const in vec3 n, const in vec3 v, const in float roughness, const in vec3 diffuseColor,
		const in vec3 specularColor, const in float specularF90, const in vec3 position, const in mat4 modelMatrix,
		const in mat4 viewMatrix, const in mat4 projMatrix, const in float dispersion, const in float ior, const in float thickness,
		const in vec3 attenuationColor, const in float attenuationDistance ) {
		vec4 transmittedLight;
		vec3 transmittance;
		#ifdef USE_DISPERSION
			float halfSpread = ( ior - 1.0 ) * 0.025 * dispersion;
			vec3 iors = vec3( ior - halfSpread, ior, ior + halfSpread );
			for ( int i = 0; i < 3; i ++ ) {
				vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, iors[ i ], modelMatrix );
				vec3 refractedRayExit = position + transmissionRay;
				vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
				vec2 refractionCoords = ndcPos.xy / ndcPos.w;
				refractionCoords += 1.0;
				refractionCoords /= 2.0;
				vec4 transmissionSample = getTransmissionSample( refractionCoords, roughness, iors[ i ] );
				transmittedLight[ i ] = transmissionSample[ i ];
				transmittedLight.a += transmissionSample.a;
				transmittance[ i ] = diffuseColor[ i ] * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance )[ i ];
			}
			transmittedLight.a /= 3.0;
		#else
			vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, ior, modelMatrix );
			vec3 refractedRayExit = position + transmissionRay;
			vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
			vec2 refractionCoords = ndcPos.xy / ndcPos.w;
			refractionCoords += 1.0;
			refractionCoords /= 2.0;
			transmittedLight = getTransmissionSample( refractionCoords, roughness, ior );
			transmittance = diffuseColor * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance );
		#endif
		vec3 attenuatedColor = transmittance * transmittedLight.rgb;
		vec3 F = EnvironmentBRDF( n, v, specularColor, specularF90, roughness );
		float transmittanceFactor = ( transmittance.r + transmittance.g + transmittance.b ) / 3.0;
		return vec4( ( 1.0 - F ) * attenuatedColor, 1.0 - ( 1.0 - transmittedLight.a ) * transmittanceFactor );
	}
#endif`,Op=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	varying vec2 vDiffuseRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_SPECULARMAP
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,zp=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	uniform mat3 mapTransform;
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	uniform mat3 alphaMapTransform;
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	uniform mat3 lightMapTransform;
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	uniform mat3 aoMapTransform;
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	uniform mat3 bumpMapTransform;
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	uniform mat3 normalMapTransform;
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_DISPLACEMENTMAP
	uniform mat3 displacementMapTransform;
	varying vec2 vDisplacementMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	uniform mat3 emissiveMapTransform;
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	uniform mat3 metalnessMapTransform;
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	uniform mat3 roughnessMapTransform;
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	uniform mat3 diffuseRoughnessMapTransform;
	varying vec2 vDiffuseRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	uniform mat3 anisotropyMapTransform;
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	uniform mat3 clearcoatMapTransform;
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform mat3 clearcoatNormalMapTransform;
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform mat3 clearcoatRoughnessMapTransform;
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	uniform mat3 sheenColorMapTransform;
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	uniform mat3 sheenRoughnessMapTransform;
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	uniform mat3 iridescenceMapTransform;
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform mat3 iridescenceThicknessMapTransform;
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SPECULARMAP
	uniform mat3 specularMapTransform;
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	uniform mat3 specularColorMapTransform;
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	uniform mat3 specularIntensityMapTransform;
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,Bp=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	vUv = vec3( uv, 1 ).xy;
#endif
#ifdef USE_MAP
	vMapUv = ( mapTransform * vec3( MAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ALPHAMAP
	vAlphaMapUv = ( alphaMapTransform * vec3( ALPHAMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_LIGHTMAP
	vLightMapUv = ( lightMapTransform * vec3( LIGHTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_AOMAP
	vAoMapUv = ( aoMapTransform * vec3( AOMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_BUMPMAP
	vBumpMapUv = ( bumpMapTransform * vec3( BUMPMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_NORMALMAP
	vNormalMapUv = ( normalMapTransform * vec3( NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_DISPLACEMENTMAP
	vDisplacementMapUv = ( displacementMapTransform * vec3( DISPLACEMENTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_EMISSIVEMAP
	vEmissiveMapUv = ( emissiveMapTransform * vec3( EMISSIVEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_METALNESSMAP
	vMetalnessMapUv = ( metalnessMapTransform * vec3( METALNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ROUGHNESSMAP
	vRoughnessMapUv = ( roughnessMapTransform * vec3( ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	vDiffuseRoughnessMapUv = ( diffuseRoughnessMapTransform * vec3( DIFFUSE_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ANISOTROPYMAP
	vAnisotropyMapUv = ( anisotropyMapTransform * vec3( ANISOTROPYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOATMAP
	vClearcoatMapUv = ( clearcoatMapTransform * vec3( CLEARCOATMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	vClearcoatNormalMapUv = ( clearcoatNormalMapTransform * vec3( CLEARCOAT_NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	vClearcoatRoughnessMapUv = ( clearcoatRoughnessMapTransform * vec3( CLEARCOAT_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCEMAP
	vIridescenceMapUv = ( iridescenceMapTransform * vec3( IRIDESCENCEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	vIridescenceThicknessMapUv = ( iridescenceThicknessMapTransform * vec3( IRIDESCENCE_THICKNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_COLORMAP
	vSheenColorMapUv = ( sheenColorMapTransform * vec3( SHEEN_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	vSheenRoughnessMapUv = ( sheenRoughnessMapTransform * vec3( SHEEN_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULARMAP
	vSpecularMapUv = ( specularMapTransform * vec3( SPECULARMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_COLORMAP
	vSpecularColorMapUv = ( specularColorMapTransform * vec3( SPECULAR_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	vSpecularIntensityMapUv = ( specularIntensityMapTransform * vec3( SPECULAR_INTENSITYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_TRANSMISSIONMAP
	vTransmissionMapUv = ( transmissionMapTransform * vec3( TRANSMISSIONMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_THICKNESSMAP
	vThicknessMapUv = ( thicknessMapTransform * vec3( THICKNESSMAP_UV, 1 ) ).xy;
#endif`,jp=`#if defined( USE_ENVMAP ) || defined( DISTANCE ) || defined ( USE_SHADOWMAP ) || defined ( USE_TRANSMISSION ) || NUM_SPOT_LIGHT_COORDS > 0
	vec4 worldPosition = vec4( transformed, 1.0 );
	#ifdef USE_BATCHING
		worldPosition = batchingMatrix * worldPosition;
	#endif
	#ifdef USE_INSTANCING
		worldPosition = instanceMatrix * worldPosition;
	#endif
	worldPosition = modelMatrix * worldPosition;
#endif`,Gp=`varying vec2 vUv;
uniform mat3 uvTransform;
void main() {
	vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	gl_Position = vec4( position.xy, 1.0, 1.0 );
}`,Hp=`uniform sampler2D t2D;
uniform float backgroundIntensity;
varying vec2 vUv;
void main() {
	vec4 texColor = texture2D( t2D, vUv );
	#ifdef DECODE_VIDEO_TEXTURE
		texColor = vec4( mix( pow( texColor.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), texColor.rgb * 0.0773993808, vec3( lessThanEqual( texColor.rgb, vec3( 0.04045 ) ) ) ), texColor.w );
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Vp=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,Wp=`uniform float backgroundBlurriness;
uniform float backgroundIntensity;
uniform mat3 backgroundRotation;
varying vec3 vWorldDirection;
#include <envmap_common_pars_fragment>
#ifndef ENVMAP_TYPE_PMREM
vec3 cubeDirection( int axis, float side, vec2 uv ) {
	vec3 d = vec3( 2.0 * uv - 1.0, side );
	return axis == 0 ? d.zxy : axis == 1 ? d.yzx : d;
}
vec4 sampleBlurred( vec3 direction ) {
	vec3 a = abs( direction );
	int axis = a.x > a.z && a.x > a.y ? 0 : a.z > a.y ? 2 : 1;
	vec3 d = direction / max( max( a.x, a.y ), a.z );
	float side = d[ axis ];
	vec2 uv = 0.5 * ( axis == 0 ? d.yz : axis == 1 ? d.zx : d.xy ) + 0.5;
	float size = float( textureSize( envMap, 0 ).x );
	vec2 p = uv * size - 0.5;
	vec2 i = floor( p );
	vec2 f = p - i;
	vec2 s1 = ( 1.0 + f * ( 3.0 + f * ( 3.0 - 2.0 * f ) ) ) / 6.0;
	vec2 s0 = 1.0 - s1;
	vec2 q = 1.0 - f;
	vec2 t0 = ( i + 0.5 - q * q * q / ( 6.0 * s0 ) ) / size;
	vec2 t1 = ( i + 1.5 + f * f * f / ( 6.0 * s1 ) ) / size;
	return mix(
		mix( textureCube( envMap, cubeDirection( axis, side, t0 ) ), textureCube( envMap, cubeDirection( axis, side, vec2( t1.x, t0.y ) ) ), s1.x ),
		mix( textureCube( envMap, cubeDirection( axis, side, vec2( t0.x, t1.y ) ) ), textureCube( envMap, cubeDirection( axis, side, t1 ) ), s1.x ),
		s1.y
	);
}
#endif
void main() {
	#ifdef ENVMAP_TYPE_PMREM
		vec4 texColor = textureLod( envMap, backgroundRotation * vWorldDirection, roughnessToMip( backgroundBlurriness ) );
	#else
		vec3 direction = backgroundRotation * vWorldDirection;
		vec4 texColor;
		if ( backgroundBlurriness > 0.0 ) {
			texColor = sampleBlurred( direction );
		} else {
			texColor = textureCube( envMap, direction );
		}
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,qp=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,Xp=`uniform samplerCube tCube;
uniform float tFlip;
uniform float opacity;
varying vec3 vWorldDirection;
void main() {
	vec4 texColor = textureCube( tCube, vec3( tFlip * vWorldDirection.x, vWorldDirection.yz ) );
	gl_FragColor = texColor;
	gl_FragColor.a *= opacity;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Jp=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
varying vec2 vHighPrecisionZW;
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vHighPrecisionZW = gl_Position.zw;
}`,Kp=`#if DEPTH_PACKING == 3200
	uniform float opacity;
#endif
#include <common>
#include <packing>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
varying vec2 vHighPrecisionZW;
void main() {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#if DEPTH_PACKING == 3200
		diffuseColor.a = opacity;
	#endif
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <logdepthbuf_fragment>
	#ifdef USE_REVERSED_DEPTH_BUFFER
		float fragCoordZ = vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ];
	#else
		float fragCoordZ = 0.5 * vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ] + 0.5;
	#endif
	#if DEPTH_PACKING == 3200
		gl_FragColor = vec4( vec3( 1.0 - fragCoordZ ), opacity );
	#elif DEPTH_PACKING == 3201
		gl_FragColor = packDepthToRGBA( fragCoordZ );
	#elif DEPTH_PACKING == 3202
		gl_FragColor = vec4( packDepthToRGB( fragCoordZ ), 1.0 );
	#elif DEPTH_PACKING == 3203
		gl_FragColor = vec4( packDepthToRG( fragCoordZ ), 0.0, 1.0 );
	#endif
}`,Yp=`#define DISTANCE
varying vec3 vWorldPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <worldpos_vertex>
	#include <clipping_planes_vertex>
	vWorldPosition = worldPosition.xyz;
}`,Zp=`#define DISTANCE
uniform vec3 referencePosition;
uniform float nearDistance;
uniform float farDistance;
varying vec3 vWorldPosition;
#include <common>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	float dist = length( vWorldPosition - referencePosition );
	dist = ( dist - nearDistance ) / ( farDistance - nearDistance );
	dist = saturate( dist );
	gl_FragColor = vec4( dist, 0.0, 0.0, 1.0 );
}`,Qp=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
}`,$p=`uniform sampler2D tEquirect;
varying vec3 vWorldDirection;
#include <common>
void main() {
	vec3 direction = normalize( vWorldDirection );
	vec2 sampleUV = equirectUv( direction );
	gl_FragColor = texture2D( tEquirect, sampleUV );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,em=`uniform float scale;
attribute float lineDistance;
varying float vLineDistance;
#include <common>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	vLineDistance = scale * lineDistance;
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,tm=`uniform vec3 diffuse;
uniform float opacity;
uniform float dashSize;
uniform float totalSize;
varying float vLineDistance;
#include <common>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	if ( mod( vLineDistance, totalSize ) > dashSize ) {
		discard;
	}
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,am=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#if defined ( USE_ENVMAP ) || defined ( USE_SKINNING )
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinbase_vertex>
		#include <skinnormal_vertex>
		#include <defaultnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <fog_vertex>
}`,nm=`uniform vec3 diffuse;
uniform float opacity;
#ifndef FLAT_SHADED
	varying vec3 vNormal;
#endif
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <fog_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		reflectedLight.indirectDiffuse += lightMapTexel.rgb * lightMapIntensity * RECIPROCAL_PI;
	#else
		reflectedLight.indirectDiffuse += vec3( 1.0 );
	#endif
	#include <aomap_fragment>
	reflectedLight.indirectDiffuse *= diffuseColor.rgb;
	vec3 outgoingLight = reflectedLight.indirectDiffuse;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,im=`#define LAMBERT
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,sm=`#define LAMBERT
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_lambert_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_lambert_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,rm=`#define MATCAP
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <displacementmap_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
	vViewPosition = - mvPosition.xyz;
}`,om=`#define MATCAP
uniform vec3 diffuse;
uniform float opacity;
uniform sampler2D matcap;
varying vec3 vViewPosition;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	vec3 viewDir = normalize( vViewPosition );
	vec3 x = normalize( vec3( viewDir.z, 0.0, - viewDir.x ) );
	vec3 y = cross( viewDir, x );
	vec2 uv = vec2( dot( x, normal ), dot( y, normal ) ) * 0.495 + 0.5;
	#ifdef USE_MATCAP
		vec4 matcapColor = texture2D( matcap, uv );
	#else
		vec4 matcapColor = vec4( vec3( mix( 0.2, 0.8, uv.y ) ), 1.0 );
	#endif
	vec3 outgoingLight = diffuseColor.rgb * matcapColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,cm=`#define NORMAL
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	vViewPosition = - mvPosition.xyz;
#endif
}`,hm=`#define NORMAL
uniform float opacity;
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <uv_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( 0.0, 0.0, 0.0, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	gl_FragColor = vec4( normalize( normal ) * 0.5 + 0.5, diffuseColor.a );
	#ifdef OPAQUE
		gl_FragColor.a = 1.0;
	#endif
}`,lm=`#define PHONG
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,dm=`#define PHONG
uniform vec3 diffuse;
uniform vec3 emissive;
uniform vec3 specular;
uniform float shininess;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_phong_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_phong_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + reflectedLight.directSpecular + reflectedLight.indirectSpecular + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,fm=`#define STANDARD
varying vec3 vViewPosition;
#ifdef USE_TRANSMISSION
	varying vec3 vWorldPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
#ifdef USE_TRANSMISSION
	vWorldPosition = worldPosition.xyz;
#endif
}`,um=`#define STANDARD
#ifdef PHYSICAL
	#define IOR
	#define USE_SPECULAR
#endif
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float roughness;
uniform float metalness;
uniform float opacity;
#ifdef IOR
	uniform float ior;
#endif
#ifdef USE_SPECULAR
	uniform float specularIntensity;
	uniform vec3 specularColor;
	#ifdef USE_SPECULAR_COLORMAP
		uniform sampler2D specularColorMap;
	#endif
	#ifdef USE_SPECULAR_INTENSITYMAP
		uniform sampler2D specularIntensityMap;
	#endif
#endif
#ifdef USE_CLEARCOAT
	uniform float clearcoat;
	uniform float clearcoatRoughness;
#endif
#ifdef USE_DIFFUSE_ROUGHNESS
	uniform float diffuseRoughness;
	#ifdef USE_DIFFUSE_ROUGHNESSMAP
		uniform sampler2D diffuseRoughnessMap;
	#endif
#endif
#ifdef USE_DISPERSION
	uniform float dispersion;
#endif
#ifdef USE_RETROREFLECTION
	uniform float retroreflectivity;
#endif
#ifdef USE_IRIDESCENCE
	uniform float iridescence;
	uniform float iridescenceIOR;
	uniform float iridescenceThicknessMinimum;
	uniform float iridescenceThicknessMaximum;
#endif
#ifdef USE_SHEEN
	uniform vec3 sheenColor;
	uniform float sheenRoughness;
	#ifdef USE_SHEEN_COLORMAP
		uniform sampler2D sheenColorMap;
	#endif
	#ifdef USE_SHEEN_ROUGHNESSMAP
		uniform sampler2D sheenRoughnessMap;
	#endif
#endif
#ifdef USE_ANISOTROPY
	uniform vec2 anisotropyVector;
	#ifdef USE_ANISOTROPYMAP
		uniform sampler2D anisotropyMap;
	#endif
#endif
varying vec3 vViewPosition;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <iridescence_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_physical_pars_fragment>
#include <transmission_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <clearcoat_pars_fragment>
#include <iridescence_pars_fragment>
#include <roughnessmap_pars_fragment>
#include <metalnessmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <roughnessmap_fragment>
	#include <metalnessmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <clearcoat_normal_fragment_begin>
	#include <clearcoat_normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_physical_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 totalDiffuse = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse;
	vec3 totalSpecular = reflectedLight.directSpecular + reflectedLight.indirectSpecular;
	#include <transmission_fragment>
	vec3 outgoingLight = totalDiffuse + totalSpecular + totalEmissiveRadiance;
	#ifdef USE_SHEEN
 
		outgoingLight = outgoingLight + sheenSpecularDirect + sheenSpecularIndirect;
 
 	#endif
	#ifdef USE_CLEARCOAT
		float dotNVcc = saturate( dot( geometryClearcoatNormal, geometryViewDir ) );
		vec3 Fcc = F_Schlick( material.clearcoatF0, material.clearcoatF90, dotNVcc );
		outgoingLight = outgoingLight * ( 1.0 - material.clearcoat * Fcc ) + ( clearcoatSpecularDirect + clearcoatSpecularIndirect ) * material.clearcoat;
	#endif
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,bm=`#define TOON
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,pm=`#define TOON
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <gradientmap_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_toon_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_toon_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,mm=`uniform float size;
uniform float scale;
#include <common>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
#ifdef USE_POINTS_UV
	varying vec2 vUv;
	uniform mat3 uvTransform;
#endif
void main() {
	#ifdef USE_POINTS_UV
		vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	#endif
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	gl_PointSize = size;
	#ifdef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) gl_PointSize *= ( scale / - mvPosition.z );
	#endif
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <fog_vertex>
}`,gm=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <color_pars_fragment>
#include <map_particle_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_particle_fragment>
	#include <color_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,xm=`#include <common>
#include <batching_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <shadowmap_pars_vertex>
void main() {
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,vm=`uniform vec3 color;
uniform float opacity;
#include <common>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <logdepthbuf_pars_fragment>
#include <shadowmap_pars_fragment>
#include <shadowmask_pars_fragment>
void main() {
	#include <logdepthbuf_fragment>
	gl_FragColor = vec4( color, opacity * ( 1.0 - getShadowMask() ) );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,ym=`uniform float rotation;
uniform vec2 center;
#include <common>
#include <uv_pars_vertex>
#include <fog_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	vec4 mvPosition = modelViewMatrix[ 3 ];
	vec2 scale = vec2( length( modelMatrix[ 0 ].xyz ), length( modelMatrix[ 1 ].xyz ) );
	#ifndef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) scale *= - mvPosition.z;
	#endif
	vec2 alignedPosition = ( position.xy - ( center - vec2( 0.5 ) ) ) * scale;
	vec2 rotatedPosition;
	rotatedPosition.x = cos( rotation ) * alignedPosition.x - sin( rotation ) * alignedPosition.y;
	rotatedPosition.y = sin( rotation ) * alignedPosition.x + cos( rotation ) * alignedPosition.y;
	mvPosition.xy += rotatedPosition;
	gl_Position = projectionMatrix * mvPosition;
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,Mm=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
}`,Je={alphahash_fragment:Hu,alphahash_pars_fragment:Vu,alphamap_fragment:Wu,alphamap_pars_fragment:qu,alphatest_fragment:Xu,alphatest_pars_fragment:Ju,aomap_fragment:Ku,aomap_pars_fragment:Yu,batching_pars_vertex:Zu,batching_vertex:Qu,begin_vertex:$u,beginnormal_vertex:eb,bsdfs:tb,iridescence_fragment:ab,bumpmap_pars_fragment:nb,clipping_planes_fragment:ib,clipping_planes_pars_fragment:sb,clipping_planes_pars_vertex:rb,clipping_planes_vertex:ob,color_fragment:cb,color_pars_fragment:hb,color_pars_vertex:lb,color_vertex:db,common:fb,defaultnormal_vertex:ub,displacementmap_pars_vertex:bb,displacementmap_vertex:pb,emissivemap_fragment:mb,emissivemap_pars_fragment:gb,colorspace_fragment:xb,colorspace_pars_fragment:vb,envmap_fragment:yb,envmap_common_pars_fragment:Mb,envmap_pars_fragment:_b,envmap_pars_vertex:wb,envmap_physical_pars_fragment:Fb,envmap_vertex:Sb,fog_vertex:Ab,fog_pars_vertex:Eb,fog_fragment:Tb,fog_pars_fragment:Rb,gradientmap_pars_fragment:Ib,lightmap_pars_fragment:Cb,lights_lambert_fragment:kb,lights_lambert_pars_fragment:Pb,lights_pars_begin:Nb,lights_toon_fragment:Db,lights_toon_pars_fragment:Lb,lights_phong_fragment:Ub,lights_phong_pars_fragment:Ob,lights_physical_fragment:zb,lights_physical_pars_fragment:Bb,lights_fragment_begin:jb,lights_fragment_maps:Gb,lights_fragment_end:Hb,lightprobes_pars_fragment:Vb,logdepthbuf_fragment:Wb,logdepthbuf_pars_fragment:qb,logdepthbuf_pars_vertex:Xb,logdepthbuf_vertex:Jb,map_fragment:Kb,map_pars_fragment:Yb,map_particle_fragment:Zb,map_particle_pars_fragment:Qb,metalnessmap_fragment:$b,metalnessmap_pars_fragment:ep,morphinstance_vertex:tp,morphcolor_vertex:ap,morphnormal_vertex:np,morphtarget_pars_vertex:ip,morphtarget_vertex:sp,normal_fragment_begin:rp,normal_fragment_maps:op,normal_pars_fragment:cp,normal_pars_vertex:hp,normal_vertex:lp,normalmap_pars_fragment:dp,clearcoat_normal_fragment_begin:fp,clearcoat_normal_fragment_maps:up,clearcoat_pars_fragment:bp,iridescence_pars_fragment:pp,opaque_fragment:mp,packing:gp,premultiplied_alpha_fragment:xp,project_vertex:vp,dithering_fragment:yp,dithering_pars_fragment:Mp,roughnessmap_fragment:_p,roughnessmap_pars_fragment:wp,shadowmap_pars_fragment:Sp,shadowmap_pars_vertex:Ap,shadowmap_vertex:Ep,shadowmask_pars_fragment:Tp,skinbase_vertex:Rp,skinning_pars_vertex:Ip,skinning_vertex:Cp,skinnormal_vertex:kp,specularmap_fragment:Pp,specularmap_pars_fragment:Np,tonemapping_fragment:Fp,tonemapping_pars_fragment:Dp,transmission_fragment:Lp,transmission_pars_fragment:Up,uv_pars_fragment:Op,uv_pars_vertex:zp,uv_vertex:Bp,worldpos_vertex:jp,background_vert:Gp,background_frag:Hp,backgroundCube_vert:Vp,backgroundCube_frag:Wp,cube_vert:qp,cube_frag:Xp,depth_vert:Jp,depth_frag:Kp,distance_vert:Yp,distance_frag:Zp,equirect_vert:Qp,equirect_frag:$p,linedashed_vert:em,linedashed_frag:tm,meshbasic_vert:am,meshbasic_frag:nm,meshlambert_vert:im,meshlambert_frag:sm,meshmatcap_vert:rm,meshmatcap_frag:om,meshnormal_vert:cm,meshnormal_frag:hm,meshphong_vert:lm,meshphong_frag:dm,meshphysical_vert:fm,meshphysical_frag:um,meshtoon_vert:bm,meshtoon_frag:pm,points_vert:mm,points_frag:gm,shadow_vert:xm,shadow_frag:vm,sprite_vert:ym,sprite_frag:Mm},Is=class extends Bt{constructor(e=1,t={}){super(e,e,t),this.isWebGLCubeRenderTarget=!0;let a={width:e,height:e,depth:1},n=[a,a,a,a,a,a];this.texture=new as(n),this._setTextureOptions(t),this.texture.isRenderTargetTexture=!0}fromEquirectangularTexture(e,t){this.texture.type=t.type,this.texture.colorSpace=t.colorSpace,this.texture.generateMipmaps=t.generateMipmaps,this.texture.minFilter=t.minFilter,this.texture.magFilter=t.magFilter;let a={uniforms:{tEquirect:{value:null}},vertexShader:`

				varying vec3 vWorldDirection;

				vec3 transformDirection( in vec3 dir, in mat4 matrix ) {

					return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );

				}

				void main() {

					vWorldDirection = transformDirection( position, modelMatrix );

					#include <begin_vertex>
					#include <project_vertex>

				}
			`,fragmentShader:`

				uniform sampler2D tEquirect;

				varying vec3 vWorldDirection;

				#include <common>

				void main() {

					vec3 direction = normalize( vWorldDirection );

					vec2 sampleUV = equirectUv( direction );

					gl_FragColor = texture2D( tEquirect, sampleUV );

				}
			`},n=new ga(5,5,5),s=new $t({name:"CubemapFromEquirect",uniforms:Vn(a.uniforms),vertexShader:a.vertexShader,fragmentShader:a.fragmentShader,side:Wt,blending:an});s.uniforms.tEquirect.value=t;let r=new ct(n,s),o=t.minFilter;return t.minFilter===ka&&(t.minFilter=_t),new wi(1,10,this).update(e,r),t.minFilter=o,r.geometry.dispose(),r.material.dispose(),this}clear(e,t=!0,a=!0,n=!0){let s=e.getRenderTarget();for(let r=0;r<6;r++)e.setRenderTarget(this,r),e.clear(t,a,n);e.setRenderTarget(s)}},Wo=class{constructor(e,t){this._renderer=e,this._name=t,this._cubeCamera=new wi(1,10,null),this._boxMesh=new ct(new ga(5,5,5),null),this._cubemapMaterial=null,this._equirectMaterial=null}fromTexture(e,t){let a;return e.mapping===nn||e.mapping===_n?(this._cubemapMaterial===null&&(this._cubemapMaterial=Td(this._name)),a=this._cubemapMaterial,a.uniforms.flipEnvMap.value=e.isRenderTargetTexture===!1?-1:1):(this._equirectMaterial===null&&(this._equirectMaterial=Ed(this._name)),a=this._equirectMaterial),a.uniforms.envMap.value=e,this.render(t,0,a),t}render(e,t,a){let n=this._boxMesh,s=this._cubeCamera;n.material=a,s.renderTarget=e,s.activeMipmapLevel=t;let r=e.width>>t;e.viewport.set(0,0,r,r),s.update(this._renderer,n),e.viewport.set(0,0,e.width,e.height)}compileCubemapShader(){this._cubemapMaterial===null&&(this._cubemapMaterial=Td(this._name),this._compileMaterial(this._cubemapMaterial))}compileEquirectangularShader(){this._equirectMaterial===null&&(this._equirectMaterial=Ed(this._name),this._compileMaterial(this._equirectMaterial))}dispose(){this._cubemapMaterial!==null&&this._cubemapMaterial.dispose(),this._equirectMaterial!==null&&this._equirectMaterial.dispose(),this._boxMesh.geometry.dispose()}_compileMaterial(e){this._boxMesh.material=e,this._renderer.compile(this._boxMesh,this._cubeCamera.children[0])}};function qo(i,e,t){return new Is(i,{minFilter:ka,generateMipmaps:e,type:la,colorSpace:Ln,depthBuffer:t})}function Pi(i,e,t){return new $t({name:i,uniforms:e,vertexShader:Je.cube_vert,fragmentShader:t,side:Wt,blending:an,depthTest:!1,depthWrite:!1})}function Ed(i){return Pi(i+"EquirectangularToCubemap",{envMap:{value:null}},`

		varying vec3 vWorldDirection;

		uniform sampler2D envMap;

		#include <common>

		void main() {

			// Average four subpixel samples to preserve small, bright features.
			vec3 direction = normalize( vWorldDirection );
			vec3 dx = dFdx( direction ) * 0.25;
			vec3 dy = dFdy( direction ) * 0.25;

			vec3 color = textureLod( envMap, equirectUv( normalize( direction - dx - dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction + dx - dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction - dx + dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction + dx + dy ) ), 0.0 ).rgb;
			gl_FragColor = vec4( color * 0.25, 1.0 );

		}
	`)}function Td(i){return Pi(i+"CubemapToCubemap",{envMap:{value:null},flipEnvMap:{value:-1}},`

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float flipEnvMap;

		void main() {

			gl_FragColor = vec4( textureLod( envMap, vec3( flipEnvMap * vWorldDirection.x, vWorldDirection.yz ), 0.0 ).rgb, 1.0 );

		}
	`)}var _m=256,Rd=256,wm=512,Fh=class{constructor(e){this._cubeMapGenerator=new Wo(e,"BackgroundBlur"),this._sourceTarget=null,this._blurMaterial=null}fromTexture(e,t,a=null){let n=t*9-1,s=(n<0?Math.max(n+1,0):Math.pow(2,n))/64,r=Math.min(Math.max(Go(6/s),16),_m),o=Math.min(2*r,Rd),c=2/o,h=2/r,d=Math.max(Math.sqrt(Math.max(s*s-h*h/3-c*c/6,0)),.25*h);a!==null&&a.width!==r&&(a.dispose(),a=null),a===null&&(a=qo(r,!1,!1),a.texture.minFilter=_t);let p=this._getSourceTarget(e);this._blurMaterial===null&&(this._blurMaterial=Sm());let u=this._blurMaterial.uniforms;return u.envMap.value=p.texture,u.falloff.value=-.5/(d*d),u.level.value=Math.log2(p.width/o),u.sourceSize.value=o,u.radius.value=r>16?Math.ceil(4*d/c):0,this._cubeMapGenerator.render(a,0,this._blurMaterial),a}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._cubeMapGenerator.dispose()}_getSourceTarget(e){let t=e.image,n=e.mapping===nn||e.mapping===_n?t[0].width||t[0].image.width:t.width/8,s=Math.min(Math.max(Go(n),Rd),wm);return this._sourceTarget!==null&&this._sourceTarget.width!==s&&(this._sourceTarget.dispose(),this._sourceTarget=null),this._sourceTarget===null&&(this._sourceTarget=qo(s,!0,!1)),this._cubeMapGenerator.fromTexture(e,this._sourceTarget),this._sourceTarget}};function Sm(){return Pi("BackgroundBlur",{envMap:{value:null},falloff:{value:0},level:{value:0},sourceSize:{value:0},radius:{value:0}},`

		#include <common>

		uniform samplerCube envMap;
		uniform float falloff;
		uniform float level;
		uniform int sourceSize;
		uniform int radius;

		varying vec3 vWorldDirection;

		// The texels of a cube map get smaller towards the edges of a face.
		// Taps read a coarser level there, so that they do not skip texels.
		vec3 sampleSource( vec3 tap ) {

			vec3 a = abs( tap );

			float m = max( a.x, max( a.y, a.z ) );

			return textureLod( envMap, tap, m < 1.0 ? level - 2.0 * log2( m ) : level ).rgb;

		}

		void main() {

			vec3 direction = normalize( vWorldDirection );
			float spacing = 2.0 / float( sourceSize );
			vec3 color = vec3( 0.0 );
			float weightSum = 0.0;

			if ( radius > 0 ) {

				vec3 up = abs( direction.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
				vec3 tangent = normalize( cross( up, direction ) );
				vec3 bitangent = cross( direction, tangent );

				// Weight tangent-plane taps by angular Gaussian and solid angle.
				// Uniform bounds prevent loop unrolling.
				int radius2 = radius * radius;

				for ( int i = - radius; i <= radius; i ++ ) {

					int jMax = int( sqrt( float( radius2 - i * i ) + 0.5 ) );
					float ox = float( i ) * spacing;
					vec3 row = direction + ox * tangent;

					for ( int j = 0; j <= jMax; j ++ ) {

						float oy = float( j ) * spacing;
						float r2 = ox * ox + oy * oy;
						float theta = atan( sqrt( r2 ) );
						float invR = inversesqrt( 1.0 + r2 );
						float weight = exp( falloff * theta * theta ) * invR * invR * invR;
						vec3 dy = oy * bitangent;

						color += weight * sampleSource( row + dy );
						weightSum += weight;

						// Mirrored taps share Gaussian and solid angle weights.
						if ( j > 0 ) {

							color += weight * sampleSource( row - dy );
							weightSum += weight;

						}

					}

				}

			} else {

				// Wide blurs pair every texel of the source with its antipode.
				for ( int axis = 0; axis < 3; axis ++ ) {

					for ( int y = 0; y < sourceSize; y ++ ) {

						for ( int x = 0; x < sourceSize; x ++ ) {

							vec2 st = ( vec2( float( x ), float( y ) ) + 0.5 ) * spacing - 1.0;

							vec3 d = axis == 0 ? vec3( 1.0, st ) : axis == 1 ? vec3( st.x, 1.0, st.y ) : vec3( st, 1.0 );
							float r2 = dot( d, d );
							float solidAngle = inversesqrt( r2 * r2 * r2 );
							float theta = acos( clamp( dot( direction, d * inversesqrt( r2 ) ), - 1.0, 1.0 ) );
							float weight = exp( falloff * theta * theta ) * solidAngle;

							color += weight * textureLod( envMap, d, level ).rgb;
							weightSum += weight;

							theta = PI - theta;
							weight = exp( falloff * theta * theta ) * solidAngle;

							color += weight * textureLod( envMap, - d, level ).rgb;
							weightSum += weight;

						}

					}

				}

			}

			gl_FragColor = vec4( color / weightSum, 1.0 );

		}
	`)}var Ae={common:{diffuse:{value:new Ge(16777215)},opacity:{value:1},map:{value:null},mapTransform:{value:new We},alphaMap:{value:null},alphaMapTransform:{value:new We},alphaTest:{value:0}},specularmap:{specularMap:{value:null},specularMapTransform:{value:new We}},envmap:{envMap:{value:null},envMapRotation:{value:new We},reflectivity:{value:1},ior:{value:1.5},refractionRatio:{value:.98},dfgLUT:{value:null}},aomap:{aoMap:{value:null},aoMapIntensity:{value:1},aoMapTransform:{value:new We}},lightmap:{lightMap:{value:null},lightMapIntensity:{value:1},lightMapTransform:{value:new We}},bumpmap:{bumpMap:{value:null},bumpMapTransform:{value:new We},bumpScale:{value:1}},normalmap:{normalMap:{value:null},normalMapTransform:{value:new We},normalScale:{value:new oe(1,1)}},displacementmap:{displacementMap:{value:null},displacementMapTransform:{value:new We},displacementScale:{value:1},displacementBias:{value:0}},emissivemap:{emissiveMap:{value:null},emissiveMapTransform:{value:new We}},metalnessmap:{metalnessMap:{value:null},metalnessMapTransform:{value:new We}},roughnessmap:{roughnessMap:{value:null},roughnessMapTransform:{value:new We}},gradientmap:{gradientMap:{value:null}},fog:{fogDensity:{value:25e-5},fogNear:{value:1},fogFar:{value:2e3},fogColor:{value:new Ge(16777215)}},lights:{ambientLightColor:{value:[]},sunLights:{value:[],properties:{direction:{},color:{}}},sunLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},sunShadowMatrix:{value:[]},sunShadowCascade:{value:[]},directionalLights:{value:[],properties:{direction:{},color:{}}},directionalLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},directionalShadowMatrix:{value:[]},spotLights:{value:[],properties:{color:{},position:{},direction:{},distance:{},coneCos:{},penumbraCos:{},decay:{}}},spotLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},spotLightMap:{value:[]},spotLightMatrix:{value:[]},pointLights:{value:[],properties:{color:{},position:{},decay:{},distance:{}}},pointLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{},shadowCameraNear:{},shadowCameraFar:{}}},pointShadowMatrix:{value:[]},hemisphereLights:{value:[],properties:{direction:{},skyColor:{},groundColor:{}}},rectAreaLights:{value:[],properties:{color:{},position:{},width:{},height:{}}},ltc_1:{value:null},ltc_2:{value:null},probesSH:{value:[]},probesMin:{value:[]},probesMax:{value:[]},probesResolution:{value:[]},probesIntensity:{value:[]}},points:{diffuse:{value:new Ge(16777215)},opacity:{value:1},size:{value:1},scale:{value:1},map:{value:null},alphaMap:{value:null},alphaMapTransform:{value:new We},alphaTest:{value:0},uvTransform:{value:new We}},sprite:{diffuse:{value:new Ge(16777215)},opacity:{value:1},center:{value:new oe(.5,.5)},rotation:{value:0},map:{value:null},mapTransform:{value:new We},alphaMap:{value:null},alphaMapTransform:{value:new We},alphaTest:{value:0}}},Va={basic:{uniforms:Yt([Ae.common,Ae.specularmap,Ae.envmap,Ae.aomap,Ae.lightmap,Ae.fog]),vertexShader:Je.meshbasic_vert,fragmentShader:Je.meshbasic_frag},lambert:{uniforms:Yt([Ae.common,Ae.specularmap,Ae.envmap,Ae.aomap,Ae.lightmap,Ae.emissivemap,Ae.bumpmap,Ae.normalmap,Ae.displacementmap,Ae.fog,Ae.lights,{emissive:{value:new Ge(0)},envMapIntensity:{value:1}}]),vertexShader:Je.meshlambert_vert,fragmentShader:Je.meshlambert_frag},phong:{uniforms:Yt([Ae.common,Ae.specularmap,Ae.envmap,Ae.aomap,Ae.lightmap,Ae.emissivemap,Ae.bumpmap,Ae.normalmap,Ae.displacementmap,Ae.fog,Ae.lights,{emissive:{value:new Ge(0)},specular:{value:new Ge(1118481)},shininess:{value:30},envMapIntensity:{value:1}}]),vertexShader:Je.meshphong_vert,fragmentShader:Je.meshphong_frag},standard:{uniforms:Yt([Ae.common,Ae.envmap,Ae.aomap,Ae.lightmap,Ae.emissivemap,Ae.bumpmap,Ae.normalmap,Ae.displacementmap,Ae.roughnessmap,Ae.metalnessmap,Ae.fog,Ae.lights,{emissive:{value:new Ge(0)},roughness:{value:1},metalness:{value:0},envMapIntensity:{value:1}}]),vertexShader:Je.meshphysical_vert,fragmentShader:Je.meshphysical_frag},toon:{uniforms:Yt([Ae.common,Ae.aomap,Ae.lightmap,Ae.emissivemap,Ae.bumpmap,Ae.normalmap,Ae.displacementmap,Ae.gradientmap,Ae.fog,Ae.lights,{emissive:{value:new Ge(0)}}]),vertexShader:Je.meshtoon_vert,fragmentShader:Je.meshtoon_frag},matcap:{uniforms:Yt([Ae.common,Ae.bumpmap,Ae.normalmap,Ae.displacementmap,Ae.fog,{matcap:{value:null}}]),vertexShader:Je.meshmatcap_vert,fragmentShader:Je.meshmatcap_frag},points:{uniforms:Yt([Ae.points,Ae.fog]),vertexShader:Je.points_vert,fragmentShader:Je.points_frag},dashed:{uniforms:Yt([Ae.common,Ae.fog,{scale:{value:1},dashSize:{value:1},totalSize:{value:2}}]),vertexShader:Je.linedashed_vert,fragmentShader:Je.linedashed_frag},depth:{uniforms:Yt([Ae.common,Ae.displacementmap]),vertexShader:Je.depth_vert,fragmentShader:Je.depth_frag},normal:{uniforms:Yt([Ae.common,Ae.bumpmap,Ae.normalmap,Ae.displacementmap,{opacity:{value:1}}]),vertexShader:Je.meshnormal_vert,fragmentShader:Je.meshnormal_frag},sprite:{uniforms:Yt([Ae.sprite,Ae.fog]),vertexShader:Je.sprite_vert,fragmentShader:Je.sprite_frag},background:{uniforms:{uvTransform:{value:new We},t2D:{value:null},backgroundIntensity:{value:1}},vertexShader:Je.background_vert,fragmentShader:Je.background_frag},backgroundCube:{uniforms:{envMap:{value:null},backgroundBlurriness:{value:0},backgroundIntensity:{value:1},backgroundRotation:{value:new We}},vertexShader:Je.backgroundCube_vert,fragmentShader:Je.backgroundCube_frag},cube:{uniforms:{tCube:{value:null},tFlip:{value:-1},opacity:{value:1}},vertexShader:Je.cube_vert,fragmentShader:Je.cube_frag},equirect:{uniforms:{tEquirect:{value:null}},vertexShader:Je.equirect_vert,fragmentShader:Je.equirect_frag},distance:{uniforms:Yt([Ae.common,Ae.displacementmap,{referencePosition:{value:new z},nearDistance:{value:1},farDistance:{value:1e3}}]),vertexShader:Je.distance_vert,fragmentShader:Je.distance_frag},shadow:{uniforms:Yt([Ae.lights,Ae.fog,{color:{value:new Ge(0)},opacity:{value:1}}]),vertexShader:Je.shadow_vert,fragmentShader:Je.shadow_frag}};Va.physical={uniforms:Yt([Va.standard.uniforms,{clearcoat:{value:0},clearcoatMap:{value:null},clearcoatMapTransform:{value:new We},clearcoatNormalMap:{value:null},clearcoatNormalMapTransform:{value:new We},clearcoatNormalScale:{value:new oe(1,1)},clearcoatRoughness:{value:0},clearcoatRoughnessMap:{value:null},clearcoatRoughnessMapTransform:{value:new We},diffuseRoughness:{value:0},diffuseRoughnessMap:{value:null},diffuseRoughnessMapTransform:{value:new We},dispersion:{value:0},retroreflectivity:{value:0},iridescence:{value:0},iridescenceMap:{value:null},iridescenceMapTransform:{value:new We},iridescenceIOR:{value:1.3},iridescenceThicknessMinimum:{value:100},iridescenceThicknessMaximum:{value:400},iridescenceThicknessMap:{value:null},iridescenceThicknessMapTransform:{value:new We},sheen:{value:0},sheenColor:{value:new Ge(0)},sheenColorMap:{value:null},sheenColorMapTransform:{value:new We},sheenRoughness:{value:1},sheenRoughnessMap:{value:null},sheenRoughnessMapTransform:{value:new We},transmission:{value:0},transmissionMap:{value:null},transmissionMapTransform:{value:new We},transmissionSamplerSize:{value:new oe},transmissionSamplerMap:{value:null},thickness:{value:0},thicknessMap:{value:null},thicknessMapTransform:{value:new We},attenuationDistance:{value:0},attenuationColor:{value:new Ge(0)},specularColor:{value:new Ge(1,1,1)},specularColorMap:{value:null},specularColorMapTransform:{value:new We},specularIntensity:{value:1},specularIntensityMap:{value:null},specularIntensityMapTransform:{value:new We},anisotropyVector:{value:new oe},anisotropyMap:{value:null},anisotropyMapTransform:{value:new We}}]),vertexShader:Je.meshphysical_vert,fragmentShader:Je.meshphysical_frag};var Ho={r:0,b:0,g:0},Am=new dt,Jd=new We;Jd.set(-1,0,0,0,1,0,0,0,1);function Em(i,e,t,a,n,s){let r=new Ge(0),o=n===!0?0:1,c,h,d=null,p=0,u=null,l=new WeakMap,b=null;function g(y){let _=y.isScene===!0?y.background:null;if(_&&_.isTexture){let v=_.mapping;(v===nn||v===_n||v===gs||v===xs)&&y.backgroundBlurriness>0&&_.isPMREMTexture===!1?_=f(y):_=e.get(_)}return _}function f(y){let _=y.background,v=l.get(y);v===void 0&&(v={texture:null,version:0,blurriness:0,renderTarget:null,onTextureDispose:function(){v.texture.removeEventListener("dispose",v.onTextureDispose),v.texture=null,v.renderTarget.dispose(),v.renderTarget=null}},l.set(y,v));let S=y.backgroundBlurriness;if(v.texture!==_||v.version!==_.pmremVersion||v.blurriness!==S){let R=_.image;if(!(R&&(_.isCubeTexture===!0?R.length===6&&R.includes(void 0)===!1:R.height>0)))return null;b===null&&(b=new Fh(i)),v.renderTarget=b.fromTexture(_,S,v.renderTarget),v.texture!==_&&(v.texture!==null&&v.texture.removeEventListener("dispose",v.onTextureDispose),_.addEventListener("dispose",v.onTextureDispose),v.texture=_),v.version=_.pmremVersion,v.blurriness=S}return v.renderTarget.texture}function m(y){let _=!1,v=g(y);v===null?w(r,o):v&&v.isColor&&(w(v,1),_=!0);let S=i.xr.getEnvironmentBlendMode();S==="additive"?t.buffers.color.setClear(0,0,0,1,s):S==="alpha-blend"&&t.buffers.color.setClear(0,0,0,0,s),(i.autoClear||_)&&(t.buffers.depth.setTest(!0),t.buffers.depth.setMask(!0),t.buffers.color.setMask(!0),i.clear(i.autoClearColor,i.autoClearDepth,i.autoClearStencil))}function M(y,_){let v=g(_);v&&v.isCubeTexture?(h===void 0&&(h=new ct(new ga(1,1,1),new $t({name:"BackgroundCubeMaterial",uniforms:Vn(Va.backgroundCube.uniforms),vertexShader:Va.backgroundCube.vertexShader,fragmentShader:Va.backgroundCube.fragmentShader,side:Wt,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),h.geometry.deleteAttribute("normal"),h.geometry.deleteAttribute("uv"),h.onBeforeRender=function(S,R,T){this.matrixWorld.copyPosition(T.matrixWorld)},Object.defineProperty(h.material,"envMap",{get:function(){return this.uniforms.envMap.value}}),a.update(h)),h.material.uniforms.envMap.value=v,h.material.uniforms.backgroundBlurriness.value=_.backgroundBlurriness,h.material.uniforms.backgroundIntensity.value=_.backgroundIntensity,h.material.uniforms.backgroundRotation.value.setFromMatrix4(Am.makeRotationFromEuler(_.backgroundRotation)).transpose(),v.isRenderTargetTexture===!1&&h.material.uniforms.backgroundRotation.value.premultiply(Jd),h.material.toneMapped=st.getTransfer(v.colorSpace)!==ut,(d!==v||p!==v.version||u!==i.toneMapping)&&(h.material.needsUpdate=!0,d=v,p=v.version,u=i.toneMapping),h.layers.enableAll(),y.unshift(h,h.geometry,h.material,0,0,null)):v&&v.isTexture&&(c===void 0&&(c=new ct(new tn(2,2),new $t({name:"BackgroundMaterial",uniforms:Vn(Va.background.uniforms),vertexShader:Va.background.vertexShader,fragmentShader:Va.background.fragmentShader,side:yn,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),c.geometry.deleteAttribute("normal"),Object.defineProperty(c.material,"map",{get:function(){return this.uniforms.t2D.value}}),a.update(c)),c.material.uniforms.t2D.value=v,c.material.uniforms.backgroundIntensity.value=_.backgroundIntensity,c.material.toneMapped=st.getTransfer(v.colorSpace)!==ut,v.matrixAutoUpdate===!0&&v.updateMatrix(),c.material.uniforms.uvTransform.value.copy(v.matrix),(d!==v||p!==v.version||u!==i.toneMapping)&&(c.material.needsUpdate=!0,d=v,p=v.version,u=i.toneMapping),c.layers.enableAll(),y.unshift(c,c.geometry,c.material,0,0,null))}function w(y,_){y.getRGB(Ho,Rh(i)),t.buffers.color.setClear(Ho.r,Ho.g,Ho.b,_,s)}function x(){h!==void 0&&(h.geometry.dispose(),h.material.dispose(),h=void 0),c!==void 0&&(c.geometry.dispose(),c.material.dispose(),c=void 0),l=new WeakMap,b!==null&&(b.dispose(),b=null)}return{getClearColor:function(){return r},setClearColor:function(y,_=1){r.set(y),o=_,w(r,o)},getClearAlpha:function(){return o},setClearAlpha:function(y){o=y,w(r,o)},render:m,addToRenderList:M,dispose:x}}function Tm(i,e){let t=i.getParameter(i.MAX_VERTEX_ATTRIBS),a={},n=u(null),s=n,r=!1;function o(I,D,P,L,B){let k=!1,N=p(I,L,P,D);s!==N&&(s=N,h(s.object)),k=l(I,L,P,B),k&&b(I,L,P,B),B!==null&&e.update(B,i.ELEMENT_ARRAY_BUFFER),(k||r)&&(r=!1,x(I,D,P,L),B!==null&&i.bindBuffer(i.ELEMENT_ARRAY_BUFFER,e.get(B).buffer))}function c(){return i.createVertexArray()}function h(I){return i.bindVertexArray(I)}function d(I){return i.deleteVertexArray(I)}function p(I,D,P,L){let B=L.wireframe===!0,k=a[D.id];k===void 0&&(k={},a[D.id]=k);let N=I.isInstancedMesh===!0?I.id:0,G=k[N];G===void 0&&(G={},k[N]=G);let j=G[P.id];j===void 0&&(j={},G[P.id]=j);let W=j[B];return W===void 0&&(W=u(c()),j[B]=W),W}function u(I){let D=[],P=[],L=[];for(let B=0;B<t;B++)D[B]=0,P[B]=0,L[B]=0;return{geometry:null,program:null,wireframe:!1,newAttributes:D,enabledAttributes:P,attributeDivisors:L,object:I,attributes:{},index:null}}function l(I,D,P,L){let B=s.attributes,k=D.attributes,N=0,G=P.getAttributes();for(let j in G)if(G[j].location>=0){let te=B[j],ce=k[j];if(ce===void 0&&(j==="instanceMatrix"&&I.instanceMatrix&&(ce=I.instanceMatrix),j==="instanceColor"&&I.instanceColor&&(ce=I.instanceColor)),te===void 0||te.attribute!==ce||ce&&te.data!==ce.data)return!0;N++}return s.attributesNum!==N||s.index!==L}function b(I,D,P,L){let B={},k=D.attributes,N=0,G=P.getAttributes();for(let j in G)if(G[j].location>=0){let te=k[j];te===void 0&&(j==="instanceMatrix"&&I.instanceMatrix&&(te=I.instanceMatrix),j==="instanceColor"&&I.instanceColor&&(te=I.instanceColor));let ce={};ce.attribute=te,te&&te.data&&(ce.data=te.data),B[j]=ce,N++}s.attributes=B,s.attributesNum=N,s.index=L}function g(){let I=s.newAttributes;for(let D=0,P=I.length;D<P;D++)I[D]=0}function f(I){m(I,0)}function m(I,D){let P=s.newAttributes,L=s.enabledAttributes,B=s.attributeDivisors;P[I]=1,L[I]===0&&(i.enableVertexAttribArray(I),L[I]=1),B[I]!==D&&(i.vertexAttribDivisor(I,D),B[I]=D)}function M(){let I=s.newAttributes,D=s.enabledAttributes;for(let P=0,L=D.length;P<L;P++)D[P]!==I[P]&&(i.disableVertexAttribArray(P),D[P]=0)}function w(I,D,P,L,B,k,N){N===!0?i.vertexAttribIPointer(I,D,P,B,k):i.vertexAttribPointer(I,D,P,L,B,k)}function x(I,D,P,L){g();let B=L.attributes,k=P.getAttributes(),N=D.defaultAttributeValues;for(let G in k){let j=k[G];if(j.location>=0){let W=B[G];if(W===void 0&&(G==="instanceMatrix"&&I.instanceMatrix&&(W=I.instanceMatrix),G==="instanceColor"&&I.instanceColor&&(W=I.instanceColor)),W!==void 0){let te=W.normalized,ce=W.itemSize,he=e.get(W);if(he===void 0)continue;let X=he.buffer,ne=he.type,K=he.bytesPerElement,le=ne===i.INT||ne===i.UNSIGNED_INT||W.gpuType===no;if(W.isInterleavedBufferAttribute){let $=W.data,ue=$.isInterleavedBuffer===!0?$.stride:$.itemSize,Ue=W.offset;if($.isInstancedInterleavedBuffer||$.isInstancedBufferAttribute){for(let Ie=0;Ie<j.locationSize;Ie++)m(j.location+Ie,$.meshPerAttribute);I.isInstancedMesh!==!0&&L._maxInstanceCount===void 0&&(L._maxInstanceCount=$.meshPerAttribute*$.count)}else for(let Ie=0;Ie<j.locationSize;Ie++)f(j.location+Ie);i.bindBuffer(i.ARRAY_BUFFER,X);for(let Ie=0;Ie<j.locationSize;Ie++)w(j.location+Ie,ce/j.locationSize,ne,te,ue*K,(Ue+ce/j.locationSize*Ie)*K,le)}else{if(W.isInstancedBufferAttribute){for(let $=0;$<j.locationSize;$++)m(j.location+$,W.meshPerAttribute);I.isInstancedMesh!==!0&&L._maxInstanceCount===void 0&&(L._maxInstanceCount=W.meshPerAttribute*W.count)}else for(let $=0;$<j.locationSize;$++)f(j.location+$);i.bindBuffer(i.ARRAY_BUFFER,X);for(let $=0;$<j.locationSize;$++)w(j.location+$,ce/j.locationSize,ne,te,ce*K,ce/j.locationSize*$*K,le)}}else if(N!==void 0){let te=N[G];if(te!==void 0)switch(te.length){case 2:i.vertexAttrib2fv(j.location,te);break;case 3:i.vertexAttrib3fv(j.location,te);break;case 4:i.vertexAttrib4fv(j.location,te);break;default:i.vertexAttrib1fv(j.location,te)}}}}M()}function y(){R();for(let I in a){let D=a[I];for(let P in D){let L=D[P];for(let B in L){let k=L[B];for(let N in k)d(k[N].object),delete k[N];delete L[B]}}delete a[I]}}function _(I){if(a[I.id]===void 0)return;let D=a[I.id];for(let P in D){let L=D[P];for(let B in L){let k=L[B];for(let N in k)d(k[N].object),delete k[N];delete L[B]}}delete a[I.id]}function v(I){for(let D in a){let P=a[D];for(let L in P){let B=P[L];if(B[I.id]===void 0)continue;let k=B[I.id];for(let N in k)d(k[N].object),delete k[N];delete B[I.id]}}}function S(I){for(let D in a){let P=a[D],L=I.isInstancedMesh===!0?I.id:0,B=P[L];if(B!==void 0){for(let k in B){let N=B[k];for(let G in N)d(N[G].object),delete N[G];delete B[k]}delete P[L],Object.keys(P).length===0&&delete a[D]}}}function R(){T(),r=!0,s!==n&&(s=n,h(s.object))}function T(){n.geometry=null,n.program=null,n.wireframe=!1}return{setup:o,reset:R,resetDefaultState:T,dispose:y,releaseStatesOfGeometry:_,releaseStatesOfObject:S,releaseStatesOfProgram:v,initAttributes:g,enableAttribute:f,disableUnusedAttributes:M}}function Rm(i,e,t){let a;function n(c){a=c}function s(c,h){i.drawArrays(a,c,h),t.update(h,a,1)}function r(c,h,d){d!==0&&(i.drawArraysInstanced(a,c,h,d),t.update(h,a,d))}function o(c,h,d){if(d===0)return;e.get("WEBGL_multi_draw").multiDrawArraysWEBGL(a,c,0,h,0,d);let u=0;for(let l=0;l<d;l++)u+=h[l];t.update(u,a,1)}this.setMode=n,this.render=s,this.renderInstances=r,this.renderMultiDraw=o}function Im(i,e,t,a){let n;function s(){if(n!==void 0)return n;if(e.has("EXT_texture_filter_anisotropic")===!0){let v=e.get("EXT_texture_filter_anisotropic");n=i.getParameter(v.MAX_TEXTURE_MAX_ANISOTROPY_EXT)}else n=0;return n}function r(v){return!(v!==da&&a.convert(v)!==i.getParameter(i.IMPLEMENTATION_COLOR_READ_FORMAT))}function o(v){let S=v===la&&(e.has("EXT_color_buffer_half_float")||e.has("EXT_color_buffer_float"));return!(v!==ta&&v!==ha&&!S&&a.convert(v)!==i.getParameter(i.IMPLEMENTATION_COLOR_READ_TYPE))}function c(v){if(v==="highp"){if(i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.HIGH_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.HIGH_FLOAT).precision>0)return"highp";v="mediump"}return v==="mediump"&&i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.MEDIUM_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.MEDIUM_FLOAT).precision>0?"mediump":"lowp"}let h=t.precision!==void 0?t.precision:"highp",d=c(h);d!==h&&(je("WebGLRenderer:",h,"not supported, using",d,"instead."),h=d);let p=t.reversedDepthBuffer===!0&&e.has("EXT_clip_control"),u=t.logarithmicDepthBuffer===!0&&p===!1;t.reversedDepthBuffer===!0&&p===!1&&je("WebGLRenderer: Unable to use reversed depth buffer due to missing EXT_clip_control extension. Fallback to default depth buffer."),t.logarithmicDepthBuffer===!0&&p===!0&&je("WebGLRenderer: Logarithmic depth buffer is ignored when reversed depth buffer is enabled.");let l=i.getParameter(i.MAX_TEXTURE_IMAGE_UNITS),b=i.getParameter(i.MAX_VERTEX_TEXTURE_IMAGE_UNITS),g=i.getParameter(i.MAX_TEXTURE_SIZE),f=i.getParameter(i.MAX_CUBE_MAP_TEXTURE_SIZE),m=i.getParameter(i.MAX_VERTEX_ATTRIBS),M=i.getParameter(i.MAX_VERTEX_UNIFORM_VECTORS),w=i.getParameter(i.MAX_VARYING_VECTORS),x=i.getParameter(i.MAX_FRAGMENT_UNIFORM_VECTORS),y=i.getParameter(i.MAX_SAMPLES),_=i.getParameter(i.SAMPLES);return{isWebGL2:!0,getMaxAnisotropy:s,getMaxPrecision:c,textureFormatReadable:r,textureTypeReadable:o,precision:h,logarithmicDepthBuffer:u,reversedDepthBuffer:p,maxTextures:l,maxVertexTextures:b,maxTextureSize:g,maxCubemapSize:f,maxAttributes:m,maxVertexUniforms:M,maxVaryings:w,maxFragmentUniforms:x,maxSamples:y,samples:_}}function Cm(i){let e=this,t=null,a=0,n=!1,s=!1,r=new Ta,o=new We,c={value:null,needsUpdate:!1};this.uniform=c,this.numPlanes=0,this.numIntersection=0,this.init=function(p,u){let l=p.length!==0||u||a!==0||n;return n=u,a=p.length,l},this.beginShadows=function(){s=!0,d(null)},this.endShadows=function(){s=!1},this.setGlobalState=function(p,u){t=d(p,u,0)},this.setState=function(p,u,l){let b=p.clippingPlanes,g=p.clipIntersection,f=p.clipShadows,m=i.get(p);if(!n||b===null||b.length===0||s&&!f)s?d(null):h();else{let M=s?0:a,w=M*4,x=m.clippingState||null;c.value=x,x=d(b,u,w,l);for(let y=0;y!==w;++y)x[y]=t[y];m.clippingState=x,this.numIntersection=g?this.numPlanes:0,this.numPlanes+=M}};function h(){c.value!==t&&(c.value=t,c.needsUpdate=a>0),e.numPlanes=a,e.numIntersection=0}function d(p,u,l,b){let g=p!==null?p.length:0,f=null;if(g!==0){if(f=c.value,b!==!0||f===null){let m=l+g*4,M=u.matrixWorldInverse;o.getNormalMatrix(M),(f===null||f.length<m)&&(f=new Float32Array(m));for(let w=0,x=l;w!==g;++w,x+=4)r.copy(p[w]).applyMatrix4(M,o),r.normal.toArray(f,x),f[x+3]=r.constant}c.value=f,c.needsUpdate=!0}return e.numPlanes=g,e.numIntersection=0,f}}var Id=256,km=3,Pm=20,Kd=256,Yd=16,Nm=3,Fm=new z,Dm=new Ge,ki=class i{constructor(e){this._renderer=e,this._cubeSize=0,this._sourceTarget=null,this._cubeMapGenerator=new Wo(e,"PMREM"),this._blurMaterial=null,this._ggxMaterial=null,this._integrationMaterial=null}fromScene(e,t=0,a=.1,n=100,s={}){let{size:r=256,position:o=Fm}=s,c=this._renderer;this._setSize(r);let h=this._allocateTarget(),d=this._getSourceTarget(!0);t>0&&(d.texture.mipmapsAutoUpdate=!1);let p=c.autoClear,u=c.autoClearColor,l=c.autoClearDepth,b=c.autoClearStencil,g=e.background;c.autoClear=!0,c.autoClearColor=!0,c.autoClearDepth=!0,c.autoClearStencil=!0,g===null&&(e.background=c.getClearColor(Dm));let f=new wi(a,n,d);return f.position.copy(o),f.update(c,e),c.autoClear=p,c.autoClearColor=u,c.autoClearDepth=l,c.autoClearStencil=b,e.background=g,t>0&&(d.texture.mipmapsAutoUpdate=!0,this._blur(h,t)),this._applyPMREM(h),h}fromEquirectangular(e,t=null){return this._fromTexture(e,t)}fromCubemap(e,t=null){return this._fromTexture(e,t)}compileCubemapShader(){this._cubeMapGenerator.compileCubemapShader()}compileEquirectangularShader(){this._cubeMapGenerator.compileEquirectangularShader()}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._ggxMaterial!==null&&this._ggxMaterial.dispose(),this._integrationMaterial!==null&&this._integrationMaterial.dispose(),this._cubeMapGenerator.dispose()}static lodToRoughness(e,t){return t>0?1-Math.sqrt(1-e/t):0}_setSize(e){this._cubeSize=Math.max(Id,Go(e))}_fromTexture(e,t){e.mapping===nn||e.mapping===_n?this._setSize(e.image.length===0?Id:e.image[0].width||e.image[0].image.width):this._setSize(e.image.width/4);let a=t||this._allocateTarget();return this._cubeMapGenerator.fromTexture(e,this._getSourceTarget()),this._applyPMREM(a),a}_allocateTarget(){let e=this._cubeSize,t=qo(e,!1,!1),a=Math.log2(e)-km;for(let n=0;n<=a;n++)t.texture.mipmaps.push({width:e>>n,height:e>>n});return t.texture.name="PMREM",t.texture.isPMREMTexture=!0,t}_getSourceTarget(e=!1){let t=this._cubeSize,a=this._sourceTarget;return(a===null||a.width!==t||e&&a.depthBuffer===!1)&&(a!==null&&a.dispose(),this._sourceTarget=qo(t,!0,e)),this._sourceTarget}_applyPMREM(e){this._ggxMaterial===null&&(this._ggxMaterial=Lm(),this._integrationMaterial=Um());let t=this._cubeSize,a=e.texture.mipmaps.length-1,n=this._ggxMaterial.uniforms;n.envMap.value=this._sourceTarget.texture;let s=this._integrationMaterial.uniforms;s.envMap.value=this._sourceTarget.texture,s.sourceLod.value=Math.log2(t/Yd);for(let r=0;r<=a;r++){let o=i.lodToRoughness(r,a);if(r>a-Nm)s.roughness.value=o,this._cubeMapGenerator.render(e,r,this._integrationMaterial);else{let c=o>0?Math.log2(t)+.5*Math.log2(6/(Kd*Math.pow(o,4)))+.5:0;n.roughness.value=o,n.lodBias.value=c,this._cubeMapGenerator.render(e,r,this._ggxMaterial)}}}_blur(e,t){this._blurMaterial===null&&(this._blurMaterial=Om());let a=this._blurMaterial,n=a.uniforms,s=this._sourceTarget;n.sigma.value=Math.min(t,Math.PI)/Math.SQRT2,n.envMap.value=s.texture,this._cubeMapGenerator.render(e,0,a),n.envMap.value=e.texture,this._cubeMapGenerator.render(s,0,a)}};function Lm(){return Pi("PMREMGGXConvolution",{envMap:{value:null},roughness:{value:0},lodBias:{value:0}},`

		#define GGX_SAMPLES ${Kd}u

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float roughness;
		uniform float lodBias;

		#include <common>

		// Van der Corput radical inverse
		float radicalInverse_VdC( uint bits ) {

			bits = ( bits << 16u ) | ( bits >> 16u );
			bits = ( ( bits & 0x55555555u ) << 1u ) | ( ( bits & 0xAAAAAAAAu ) >> 1u );
			bits = ( ( bits & 0x33333333u ) << 2u ) | ( ( bits & 0xCCCCCCCCu ) >> 2u );
			bits = ( ( bits & 0x0F0F0F0Fu ) << 4u ) | ( ( bits & 0xF0F0F0F0u ) >> 4u );
			bits = ( ( bits & 0x00FF00FFu ) << 8u ) | ( ( bits & 0xFF00FF00u ) >> 8u );
			return float( bits ) * 2.3283064365386963e-10; // / 0x100000000

		}

		// Hammersley sequence
		vec2 hammersley( uint i, uint N ) {

			return vec2( float( i ) / float( N ), radicalInverse_VdC( i ) );

		}

		void main() {

			vec3 N = normalize( vWorldDirection );

			// For very low roughness, just sample the environment directly
			if ( roughness < 0.001 ) {

				gl_FragColor = vec4( textureLod( envMap, N, 0.0 ).rgb, 1.0 );
				return;

			}

			float alpha = roughness * roughness;
			float alpha2 = alpha * alpha;

			// Tangent space basis for VNDF sampling
			vec3 up = abs( N.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
			vec3 tangent = normalize( cross( up, N ) );
			vec3 bitangent = cross( N, tangent );

			vec3 prefilteredColor = vec3( 0.0 );
			float totalWeight = 0.0;

			for ( uint i = 0u; i < GGX_SAMPLES; i ++ ) {

				vec2 Xi = hammersley( i, GGX_SAMPLES );

				// With V = N, sample the reflected direction directly.
				float invQ = 1.0 / ( 1.0 - Xi.x + alpha2 * Xi.x );
				float NdotL = ( 1.0 - Xi.x - alpha2 * Xi.x ) * invQ;

				if ( NdotL > 0.0 ) {

					float phi = 2.0 * PI * Xi.y;
					float sinTheta = 2.0 * alpha * sqrt( Xi.x * ( 1.0 - Xi.x ) ) * invQ;
					vec3 L = N * NdotL + ( tangent * cos( phi ) + bitangent * sin( phi ) ) * sinTheta;

					// Match the source mip to the sample's solid angle. The terms
					// independent of the sample are precomputed in lodBias.
					float d = alpha2 * invQ;
					float lod = max( log2( d ) + lodBias, 0.0 );

					// Weight by NdotL for the split-sum approximation
					prefilteredColor += textureLod( envMap, L, lod ).rgb * NdotL;
					totalWeight += NdotL;

				}

			}

			gl_FragColor = vec4( prefilteredColor / totalWeight, 1.0 );

		}
	`)}function Um(){return Pi("PMREMGGXIntegration",{envMap:{value:null},roughness:{value:0},sourceLod:{value:0},sourceSize:{value:Yd}},`

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float roughness;
		uniform float sourceLod;
		uniform int sourceSize;

		void main() {

			vec3 N = normalize( vWorldDirection );

			float alpha = roughness * roughness;
			float alpha2 = alpha * alpha;

			float texelSize = 2.0 / float( sourceSize );

			vec3 prefilteredColor = vec3( 0.0 );
			float totalWeight = 0.0;

			// Pair opposite texels: only the one in N's hemisphere contributes.
			for ( int face = 0; face < 3; face ++ ) {

				for ( int y = 0; y < sourceSize; y ++ ) {

					for ( int x = 0; x < sourceSize; x ++ ) {

						vec2 uv = ( vec2( x, y ) + 0.5 ) * texelSize - 1.0;
						vec3 texelDirection = face == 0 ? vec3( 1.0, uv ) : ( face == 1 ? vec3( uv.x, 1.0, uv.y ) : vec3( uv, 1.0 ) );

						float invDistance = inversesqrt( 1.0 + dot( uv, uv ) );
						float NdotL = dot( N, texelDirection );
						texelDirection *= NdotL < 0.0 ? - 1.0 : 1.0;
						NdotL = abs( NdotL ) * invDistance;

						// With V = N, NdotH squared is ( 1 + NdotL ) / 2. Common factors
						// in the GGX distribution and texel solid angle cancel when normalized.
						float d = 1.0 + alpha2 + ( alpha2 - 1.0 ) * NdotL;
						float weight = NdotL * invDistance * invDistance * invDistance / ( d * d );

						prefilteredColor += textureLod( envMap, texelDirection, sourceLod ).rgb * weight;
						totalWeight += weight;

					}

				}

			}

			gl_FragColor = vec4( prefilteredColor / totalWeight, 1.0 );

		}
	`)}function Om(){return Pi("PMREMSphericalGaussianBlur",{envMap:{value:null},sigma:{value:0}},`

		#define SAMPLES ${Pm}
		#define GOLDEN_ANGLE 2.39996322973

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float sigma;

		#include <common>

		void main() {

			vec3 outputDirection = normalize( vWorldDirection );

			vec3 up = abs( outputDirection.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
			vec3 tangent = normalize( cross( up, outputDirection ) );
			vec3 bitangent = cross( outputDirection, tangent );

			// Truncate the kernel at three standard deviations or at the antipode.
			float thetaMax = min( 3.0 * sigma, PI );
			float truncation = 1.0 - exp( - 0.5 * thetaMax * thetaMax / ( sigma * sigma ) );

			vec3 accumColor = vec3( 0.0 );
			float accumWeight = 0.0;

			for ( int i = 0; i < SAMPLES; i ++ ) {

				// Stratified inverse-CDF sampling of the Gaussian, placed on a golden-angle spiral.
				float stratum = ( float( i ) + 0.5 ) / float( SAMPLES );
				float theta = sigma * sqrt( - 2.0 * log( 1.0 - stratum * truncation ) );
				float phi = float( i ) * GOLDEN_ANGLE;

				vec3 offset = cos( phi ) * tangent + sin( phi ) * bitangent;
				vec3 sampleDirection = cos( theta ) * outputDirection + sin( theta ) * offset;

				// Correct the planar sample density to solid angle.
				float weight = sin( theta ) / theta;

				accumColor += weight * textureLod( envMap, sampleDirection, 0.0 ).rgb;
				accumWeight += weight;

			}

			gl_FragColor = vec4( accumColor / accumWeight, 1.0 );

		}
	`)}function zm(i){let e=new WeakMap,t=new WeakMap,a=null;function n(u,l=!1){return u==null?null:l?r(u):s(u)}function s(u){if(u&&u.isTexture){let l=u.mapping;if(l===gs||l===xs)if(e.has(u)){let b=e.get(u).texture;return o(b,u.mapping)}else{let b=u.image;if(b&&b.height>0){let g=new Is(b.height);return g.fromEquirectangularTexture(i,u),e.set(u,g),u.addEventListener("dispose",h),o(g.texture,u.mapping)}else return null}}return u}function r(u){if(u&&u.isTexture&&u.isPMREMTexture!==!0){let l=u.mapping,b=l===gs||l===xs,g=l===nn||l===_n;if(b||g){let f=t.get(u),m=f!==void 0?f.texture.pmremVersion:0;if(u.isRenderTargetTexture&&u.pmremVersion!==m)return a===null&&(a=new ki(i)),f=b?a.fromEquirectangular(u,f):a.fromCubemap(u,f),f.texture.pmremVersion=u.pmremVersion,t.set(u,f),f.texture;if(f!==void 0)return f.texture;{let M=u.image;return b&&M&&M.height>0||g&&M&&c(M)?(a===null&&(a=new ki(i)),f=b?a.fromEquirectangular(u):a.fromCubemap(u),f.texture.pmremVersion=u.pmremVersion,t.set(u,f),u.addEventListener("dispose",d),f.texture):null}}}return u}function o(u,l){return l===gs?u.mapping=nn:l===xs&&(u.mapping=_n),u}function c(u){let l=0,b=6;for(let g=0;g<b;g++)u[g]!==void 0&&l++;return l===b}function h(u){let l=u.target;l.removeEventListener("dispose",h);let b=e.get(l);b!==void 0&&(e.delete(l),b.dispose())}function d(u){let l=u.target;l.removeEventListener("dispose",d);let b=t.get(l);b!==void 0&&(t.delete(l),b.dispose())}function p(){e=new WeakMap,t=new WeakMap,a!==null&&(a.dispose(),a=null)}return{get:n,dispose:p}}function Bm(i){let e={};function t(a){if(e[a]!==void 0)return e[a];let n=i.getExtension(a);return e[a]=n,n}return{has:function(a){return t(a)!==null},init:function(){t("EXT_color_buffer_float"),t("WEBGL_clip_cull_distance"),t("OES_texture_float_linear"),t("EXT_color_buffer_half_float"),t("WEBGL_multisampled_render_to_texture"),t("WEBGL_render_shared_exponent")},get:function(a){let n=t(a);return n===null&&ma("WebGLRenderer: "+a+" extension not supported."),n}}}function jm(i,e,t,a){let n={},s=new WeakMap,r=new FinalizationRegistry(b=>delete n[b]);function o(b){c(b.target)}function c(b){b.index!==null&&e.remove(b.index);for(let f in b.attributes)e.remove(b.attributes[f]);b.removeEventListener("dispose",o),delete n[b.id],r.unregister(b);let g=s.get(b);g&&(e.remove(g),s.delete(b)),a.releaseStatesOfGeometry(b),b.isInstancedBufferGeometry===!0&&delete b._maxInstanceCount,t.memory.geometries--}function h(b,g){return n[g.id]!==void 0||(g.addEventListener("dispose",o),n[g.id]=new WeakRef(g),r.register(g,g.id,g),t.memory.geometries++),g}function d(b){let g=b.attributes;for(let f in g)e.update(g[f],i.ARRAY_BUFFER)}function p(b){let g=b.index,f=b.attributes.position,m=0;if(f===void 0)return;let M=g!==null?g.count:f.count-1,w=f.count>=65535?$i:Qi,x=new w(Math.ceil(M/3)*6,1),y=x.array;if(g!==null){let v=g.array;m=g.version;for(let S=0,R=0;S<M;S+=3){let T=v[S+0],I=v[S+1],D=v[S+2];y[R++]=T,y[R++]=I,y[R++]=I,y[R++]=D,y[R++]=D,y[R++]=T}}else{m=f.version;for(let v=0,S=0;v<M;v+=3){let R=v+0,T=v+1,I=v+2;y[S++]=R,y[S++]=T,y[S++]=T,y[S++]=I,y[S++]=I,y[S++]=R}}x.version=m;let _=s.get(b);_&&e.remove(_),s.set(b,x)}function u(b){let g=s.get(b);if(g){let f=b.index;f!==null&&g.version<f.version&&p(b)}else p(b);return s.get(b)}function l(){for(let b in n){let g=n[b].deref();g!==void 0&&c(g)}}return{get:h,update:d,getWireframeAttribute:u,dispose:l}}function Gm(i,e,t){let a;function n(p){a=p}let s,r;function o(p){s=p.type,r=p.bytesPerElement}function c(p,u){i.drawElements(a,u,s,p*r),t.update(u,a,1)}function h(p,u,l){l!==0&&(i.drawElementsInstanced(a,u,s,p*r,l),t.update(u,a,l))}function d(p,u,l){if(l===0)return;e.get("WEBGL_multi_draw").multiDrawElementsWEBGL(a,u,0,s,p,0,l);let g=0;for(let f=0;f<l;f++)g+=u[f];t.update(g,a,1)}this.setMode=n,this.setIndex=o,this.render=c,this.renderInstances=h,this.renderMultiDraw=d}function Hm(i){let e={geometries:0,textures:0},t={frame:0,calls:0,triangles:0,points:0,lines:0};function a(s,r,o){switch(t.calls++,r){case i.TRIANGLES:t.triangles+=o*(s/3);break;case i.LINES:t.lines+=o*(s/2);break;case i.LINE_STRIP:t.lines+=o*(s-1);break;case i.LINE_LOOP:t.lines+=o*s;break;case i.POINTS:t.points+=o*s;break;default:ze("WebGLInfo: Unknown draw mode:",r);break}}function n(){t.calls=0,t.triangles=0,t.points=0,t.lines=0}return{memory:e,render:t,programs:null,autoReset:!0,reset:n,update:a}}function Vm(i,e,t){let a=new WeakMap,n=new rt;function s(r,o,c){let h=r.morphTargetInfluences,d=o.morphAttributes.position||o.morphAttributes.normal||o.morphAttributes.color,p=d!==void 0?d.length:0,u=a.get(o);if(u===void 0||u.count!==p){let R=function(){v.dispose(),a.delete(o),o.removeEventListener("dispose",R)};u!==void 0&&u.texture.dispose();let l=o.morphAttributes.position!==void 0,b=o.morphAttributes.normal!==void 0,g=o.morphAttributes.color!==void 0,f=o.morphAttributes.position||[],m=o.morphAttributes.normal||[],M=o.morphAttributes.color||[],w=0;l===!0&&(w=1),b===!0&&(w=2),g===!0&&(w=3);let x=o.attributes.position.count*w,y=1;x>e.maxTextureSize&&(y=Math.ceil(x/e.maxTextureSize),x=e.maxTextureSize);let _=new Float32Array(x*y*4*p),v=new Ki(_,x,y,p);v.type=ha,v.needsUpdate=!0;let S=w*4;for(let T=0;T<p;T++){let I=f[T],D=m[T],P=M[T],L=x*y*4*T;for(let B=0;B<I.count;B++){let k=B*S;l===!0&&(n.fromBufferAttribute(I,B),_[L+k+0]=n.x,_[L+k+1]=n.y,_[L+k+2]=n.z,_[L+k+3]=0),b===!0&&(n.fromBufferAttribute(D,B),_[L+k+4]=n.x,_[L+k+5]=n.y,_[L+k+6]=n.z,_[L+k+7]=0),g===!0&&(n.fromBufferAttribute(P,B),_[L+k+8]=n.x,_[L+k+9]=n.y,_[L+k+10]=n.z,_[L+k+11]=P.itemSize===4?n.w:1)}}u={count:p,texture:v,size:new oe(x,y)},a.set(o,u),o.addEventListener("dispose",R)}if(r.isInstancedMesh===!0&&r.morphTexture!==null)c.getUniforms().setValue(i,"morphTexture",r.morphTexture,t);else{let l=0;for(let g=0;g<h.length;g++)l+=h[g];let b=o.morphTargetsRelative?1:1-l;c.getUniforms().setValue(i,"morphTargetBaseInfluence",b),c.getUniforms().setValue(i,"morphTargetInfluences",h)}c.getUniforms().setValue(i,"morphTargetsTexture",u.texture,t),c.getUniforms().setValue(i,"morphTargetsTextureSize",u.size)}return{update:s}}function Wm(i,e,t,a,n){let s=new WeakMap;function r(h){let d=n.render.frame,p=h.geometry,u=e.get(h,p);if(s.get(u)!==d&&(e.update(u),s.set(u,d)),h.isInstancedMesh&&(h.hasEventListener("dispose",c)===!1&&h.addEventListener("dispose",c),s.get(h)!==d&&(t.update(h.instanceMatrix,i.ARRAY_BUFFER),h.instanceColor!==null&&t.update(h.instanceColor,i.ARRAY_BUFFER),s.set(h,d))),h.isSkinnedMesh){let l=h.skeleton;s.get(l)!==d&&(l.update(),s.set(l,d))}return u}function o(){s=new WeakMap}function c(h){let d=h.target;d.removeEventListener("dispose",c),a.releaseStatesOfObject(d),t.remove(d.instanceMatrix),d.instanceColor!==null&&t.remove(d.instanceColor)}return{update:r,dispose:o}}var qm={[ch]:"LINEAR_TONE_MAPPING",[hh]:"REINHARD_TONE_MAPPING",[lh]:"CINEON_TONE_MAPPING",[dh]:"ACES_FILMIC_TONE_MAPPING",[uh]:"AGX_TONE_MAPPING",[bh]:"NEUTRAL_TONE_MAPPING",[fh]:"CUSTOM_TONE_MAPPING"};function Xm(i,e,t,a,n,s){let r=new Bt(e,t,{type:i,depthBuffer:n,stencilBuffer:s,samples:a?4:0,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,resolveDepthBuffer:!1,resolveStencilBuffer:!1}),o=null,c=null,h=null,d=new It;d.setAttribute("position",new at([-1,3,0,-1,-1,0,3,-1,0],3)),d.setAttribute("uv",new at([0,2,0,0,2,0],2));let p=new Lr({uniforms:{tDiffuse:{value:null}},vertexShader:`
			precision highp float;

			uniform mat4 modelViewMatrix;
			uniform mat4 projectionMatrix;

			attribute vec3 position;
			attribute vec2 uv;

			varying vec2 vUv;

			void main() {
				vUv = uv;
				gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
			}`,fragmentShader:`
			precision highp float;

			uniform sampler2D tDiffuse;

			varying vec2 vUv;

			#include <tonemapping_pars_fragment>
			#include <colorspace_pars_fragment>

			void main() {
				gl_FragColor = texture2D( tDiffuse, vUv );

				#ifdef LINEAR_TONE_MAPPING
					gl_FragColor.rgb = LinearToneMapping( gl_FragColor.rgb );
				#elif defined( REINHARD_TONE_MAPPING )
					gl_FragColor.rgb = ReinhardToneMapping( gl_FragColor.rgb );
				#elif defined( CINEON_TONE_MAPPING )
					gl_FragColor.rgb = CineonToneMapping( gl_FragColor.rgb );
				#elif defined( ACES_FILMIC_TONE_MAPPING )
					gl_FragColor.rgb = ACESFilmicToneMapping( gl_FragColor.rgb );
				#elif defined( AGX_TONE_MAPPING )
					gl_FragColor.rgb = AgXToneMapping( gl_FragColor.rgb );
				#elif defined( NEUTRAL_TONE_MAPPING )
					gl_FragColor.rgb = NeutralToneMapping( gl_FragColor.rgb );
				#elif defined( CUSTOM_TONE_MAPPING )
					gl_FragColor.rgb = CustomToneMapping( gl_FragColor.rgb );
				#endif

				#ifdef SRGB_TRANSFER
					gl_FragColor = sRGBTransferOETF( gl_FragColor );
				#endif
			}`,depthTest:!1,depthWrite:!1}),u=new ct(d,p),l=new jn(-1,1,1,-1,0,1),b=null,g=null,f=!1,m,M=null,w=[],x=!1,y=performance.now();this.setSize=function(_,v){r.setSize(_,v),o!==null&&o.setSize(_,v),c!==null&&c.setSize(_,v);for(let S=0;S<w.length;S++){let R=w[S];R.setSize&&R.setSize(_,v)}},this.setEffects=function(_){w=_,x=w.length>0&&w[0].isRenderPass===!0;let v=r.width,S=r.height;w.length>0&&o===null&&(o=new Bt(v,S,{type:la,depthBuffer:!1,stencilBuffer:!1}),c=new Bt(v,S,{type:la,depthBuffer:!1,stencilBuffer:!1}));let R=n===!0&&w.some(T=>T.needsDepthTexture===!0);R!==(r.depthTexture!==null)&&(R===!0&&h===null&&(h=new Ca(v,S),s===!0&&(h.format=Ga,h.type=Hn)),r.dispose(),r.depthTexture=R?h:null,r.resolveDepthBuffer=R,r.storeMultisampledDepthBuffer=R);for(let T=0;T<w.length;T++){let I=w[T];I.setSize&&I.setSize(v,S),R&&I.needsDepthTexture===!0&&I.setDepthTexture&&I.setDepthTexture(h)}},this.begin=function(_,v){if(f||_.toneMapping===xa&&w.length===0)return!1;if(M=v,v!==null){let S=v.width,R=v.height;(r.width!==S||r.height!==R)&&this.setSize(S,R)}return x===!1&&_.setRenderTarget(r),m=_.toneMapping,_.toneMapping=xa,!0},this.hasRenderPass=function(){return x},this.end=function(_){_.toneMapping=m,f=!0;let v=performance.now(),S=(v-y)/1e3;y=v;let R=r,T=o;for(let I=0;I<w.length;I++){let D=w[I];D.enabled!==!1&&(D.render(_,T,R,S),D.needsSwap!==!1&&(R=T,T=T===o?c:o))}if(b!==_.outputColorSpace||g!==_.toneMapping){b=_.outputColorSpace,g=_.toneMapping,p.defines={},st.getTransfer(b)===ut&&(p.defines.SRGB_TRANSFER="");let I=qm[g];I&&(p.defines[I]=""),p.needsUpdate=!0}p.uniforms.tDiffuse.value=R.texture,_.setRenderTarget(M),_.render(u,l),M=null,f=!1},this.isCompositing=function(){return f},this.dispose=function(){r.dispose(),o!==null&&o.dispose(),c!==null&&c.dispose(),h!==null&&h.dispose(),d.dispose(),p.dispose()}}var Zd=new Vt,Qd=new Ca(1,1),$d=new ns(1),ef=new Ki,tf=new Tr,af=new as,Cd=[],kd=[],Pd=new Float32Array(16),Nd=new Float32Array(9),Fd=new Float32Array(4);function Ni(i,e,t){let a=i[0];if(a<=0||a>0)return i;let n=e*t,s=Cd[n];if(s===void 0&&(s=new Float32Array(n),Cd[n]=s),e!==0){a.toArray(s,0);for(let r=1,o=0;r!==e;++r)o+=t,i[r].toArray(s,o)}return s}function Ft(i,e){if(i.length!==e.length)return!1;for(let t=0,a=i.length;t<a;t++)if(i[t]!==e[t])return!1;return!0}function Dt(i,e){for(let t=0,a=e.length;t<a;t++)i[t]=e[t]}function Jo(i,e){let t=kd[e];t===void 0&&(t=new Int32Array(e),kd[e]=t);for(let a=0;a!==e;++a)t[a]=i.allocateTextureUnit();return t}function Jm(i,e){let t=this.cache;t[0]!==e&&(i.uniform1f(this.addr,e),t[0]=e)}function Km(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2f(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(Ft(t,e))return;i.uniform2fv(this.addr,e),Dt(t,e)}}function Ym(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3f(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else if(e.r!==void 0)(t[0]!==e.r||t[1]!==e.g||t[2]!==e.b)&&(i.uniform3f(this.addr,e.r,e.g,e.b),t[0]=e.r,t[1]=e.g,t[2]=e.b);else{if(Ft(t,e))return;i.uniform3fv(this.addr,e),Dt(t,e)}}function Zm(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4f(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(Ft(t,e))return;i.uniform4fv(this.addr,e),Dt(t,e)}}function Qm(i,e){let t=this.cache,a=e.elements;if(a===void 0){if(Ft(t,e))return;i.uniformMatrix2fv(this.addr,!1,e),Dt(t,e)}else{if(Ft(t,a))return;Fd.set(a),i.uniformMatrix2fv(this.addr,!1,Fd),Dt(t,a)}}function $m(i,e){let t=this.cache,a=e.elements;if(a===void 0){if(Ft(t,e))return;i.uniformMatrix3fv(this.addr,!1,e),Dt(t,e)}else{if(Ft(t,a))return;Nd.set(a),i.uniformMatrix3fv(this.addr,!1,Nd),Dt(t,a)}}function eg(i,e){let t=this.cache,a=e.elements;if(a===void 0){if(Ft(t,e))return;i.uniformMatrix4fv(this.addr,!1,e),Dt(t,e)}else{if(Ft(t,a))return;Pd.set(a),i.uniformMatrix4fv(this.addr,!1,Pd),Dt(t,a)}}function tg(i,e){let t=this.cache;e=Number(e),t[0]!==e&&(i.uniform1i(this.addr,e),t[0]=e)}function ag(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2i(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(Ft(t,e))return;i.uniform2iv(this.addr,e),Dt(t,e)}}function ng(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3i(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else{if(Ft(t,e))return;i.uniform3iv(this.addr,e),Dt(t,e)}}function ig(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4i(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(Ft(t,e))return;i.uniform4iv(this.addr,e),Dt(t,e)}}function sg(i,e){let t=this.cache;t[0]!==e&&(i.uniform1ui(this.addr,e),t[0]=e)}function rg(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2ui(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(Ft(t,e))return;i.uniform2uiv(this.addr,e),Dt(t,e)}}function og(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3ui(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else{if(Ft(t,e))return;i.uniform3uiv(this.addr,e),Dt(t,e)}}function cg(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4ui(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(Ft(t,e))return;i.uniform4uiv(this.addr,e),Dt(t,e)}}function Ko(i){return i.version===0&&(i.compareFunction=Sh,i.needsUpdate=!0),i}function hg(i,e,t){let a=this.cache,n=t.allocateTextureUnit();a[0]!==n&&(i.uniform1i(this.addr,n),a[0]=n);let s;this.type===i.SAMPLER_2D_SHADOW?s=Ko(Qd):s=Zd,t.setTexture2D(e||s,n)}function lg(i,e,t){let a=this.cache,n=t.allocateTextureUnit();a[0]!==n&&(i.uniform1i(this.addr,n),a[0]=n),t.setTexture3D(e||tf,n)}function dg(i,e,t){let a=this.cache,n=t.allocateTextureUnit();a[0]!==n&&(i.uniform1i(this.addr,n),a[0]=n);let s;this.type===i.SAMPLER_CUBE_SHADOW?s=Ko($d):s=af,t.setTextureCube(e||s,n)}function fg(i,e,t){let a=this.cache,n=t.allocateTextureUnit();a[0]!==n&&(i.uniform1i(this.addr,n),a[0]=n),t.setTexture2DArray(e||ef,n)}function ug(i){switch(i){case 5126:return Jm;case 35664:return Km;case 35665:return Ym;case 35666:return Zm;case 35674:return Qm;case 35675:return $m;case 35676:return eg;case 5124:case 35670:return tg;case 35667:case 35671:return ag;case 35668:case 35672:return ng;case 35669:case 35673:return ig;case 5125:return sg;case 36294:return rg;case 36295:return og;case 36296:return cg;case 35678:case 36198:case 36298:case 36306:case 35682:return hg;case 35679:case 36299:case 36307:return lg;case 35680:case 36300:case 36308:case 36293:return dg;case 36289:case 36303:case 36311:case 36292:return fg}}function bg(i,e){i.uniform1fv(this.addr,e)}function pg(i,e){let t=Ni(e,this.size,2);i.uniform2fv(this.addr,t)}function mg(i,e){let t=Ni(e,this.size,3);i.uniform3fv(this.addr,t)}function gg(i,e){let t=Ni(e,this.size,4);i.uniform4fv(this.addr,t)}function xg(i,e){let t=Ni(e,this.size,4);i.uniformMatrix2fv(this.addr,!1,t)}function vg(i,e){let t=Ni(e,this.size,9);i.uniformMatrix3fv(this.addr,!1,t)}function yg(i,e){let t=Ni(e,this.size,16);i.uniformMatrix4fv(this.addr,!1,t)}function Mg(i,e){i.uniform1iv(this.addr,e)}function _g(i,e){i.uniform2iv(this.addr,e)}function wg(i,e){i.uniform3iv(this.addr,e)}function Sg(i,e){i.uniform4iv(this.addr,e)}function Ag(i,e){i.uniform1uiv(this.addr,e)}function Eg(i,e){i.uniform2uiv(this.addr,e)}function Tg(i,e){i.uniform3uiv(this.addr,e)}function Rg(i,e){i.uniform4uiv(this.addr,e)}function Ig(i,e,t){let a=this.cache,n=e.length,s=Jo(t,n);Ft(a,s)||(i.uniform1iv(this.addr,s),Dt(a,s));let r;this.type===i.SAMPLER_2D_SHADOW?r=Ko(Qd):r=Zd;for(let o=0;o!==n;++o)t.setTexture2D(e[o]||r,s[o])}function Cg(i,e,t){let a=this.cache,n=e.length,s=Jo(t,n);Ft(a,s)||(i.uniform1iv(this.addr,s),Dt(a,s));for(let r=0;r!==n;++r)t.setTexture3D(e[r]||tf,s[r])}function kg(i,e,t){let a=this.cache,n=e.length,s=Jo(t,n);Ft(a,s)||(i.uniform1iv(this.addr,s),Dt(a,s));let r;this.type===i.SAMPLER_CUBE_SHADOW?r=Ko($d):r=af;for(let o=0;o!==n;++o)t.setTextureCube(e[o]||r,s[o])}function Pg(i,e,t){let a=this.cache,n=e.length,s=Jo(t,n);Ft(a,s)||(i.uniform1iv(this.addr,s),Dt(a,s));for(let r=0;r!==n;++r)t.setTexture2DArray(e[r]||ef,s[r])}function Ng(i){switch(i){case 5126:return bg;case 35664:return pg;case 35665:return mg;case 35666:return gg;case 35674:return xg;case 35675:return vg;case 35676:return yg;case 5124:case 35670:return Mg;case 35667:case 35671:return _g;case 35668:case 35672:return wg;case 35669:case 35673:return Sg;case 5125:return Ag;case 36294:return Eg;case 36295:return Tg;case 36296:return Rg;case 35678:case 36198:case 36298:case 36306:case 35682:return Ig;case 35679:case 36299:case 36307:return Cg;case 35680:case 36300:case 36308:case 36293:return kg;case 36289:case 36303:case 36311:case 36292:return Pg}}var Dh=class{constructor(e,t,a){this.id=e,this.addr=a,this.cache=[],this.type=t.type,this.setValue=ug(t.type)}},Lh=class{constructor(e,t,a){this.id=e,this.addr=a,this.cache=[],this.type=t.type,this.size=t.size,this.setValue=Ng(t.type)}},Uh=class{constructor(e){this.id=e,this.seq=[],this.map={}}setValue(e,t,a){let n=this.seq;for(let s=0,r=n.length;s!==r;++s){let o=n[s];o.setValue(e,t[o.id],a)}}},Ph=/(\w+)(\])?(\[|\.)?/g;function Dd(i,e){i.seq.push(e),i.map[e.id]=e}function Fg(i,e,t){let a=i.name,n=a.length;for(Ph.lastIndex=0;;){let s=Ph.exec(a),r=Ph.lastIndex,o=s[1],c=s[2]==="]",h=s[3];if(c&&(o=o|0),h===void 0||h==="["&&r+2===n){Dd(t,h===void 0?new Dh(o,i,e):new Lh(o,i,e));break}else{let p=t.map[o];p===void 0&&(p=new Uh(o),Dd(t,p)),t=p}}}var Ci=class{constructor(e,t){this.seq=[],this.map={};let a=e.getProgramParameter(t,e.ACTIVE_UNIFORMS);for(let r=0;r<a;++r){let o=e.getActiveUniform(t,r),c=e.getUniformLocation(t,o.name);Fg(o,c,this)}let n=[],s=[];for(let r of this.seq)r.type===e.SAMPLER_2D_SHADOW||r.type===e.SAMPLER_CUBE_SHADOW||r.type===e.SAMPLER_2D_ARRAY_SHADOW?n.push(r):s.push(r);n.length>0&&(this.seq=n.concat(s))}setValue(e,t,a,n){let s=this.map[t];s!==void 0&&s.setValue(e,a,n)}setOptional(e,t,a){let n=t[a];n!==void 0&&this.setValue(e,a,n)}static upload(e,t,a,n){for(let s=0,r=t.length;s!==r;++s){let o=t[s],c=a[o.id];c.needsUpdate!==!1&&o.setValue(e,c.value,n)}}static seqWithValue(e,t){let a=[];for(let n=0,s=e.length;n!==s;++n){let r=e[n];r.id in t&&a.push(r)}return a}};function Ld(i,e,t){let a=i.createShader(e);return i.shaderSource(a,t),i.compileShader(a),a}var Dg=37297,Lg=0;function Ug(i,e){let t=i.split(`
`),a=[],n=Math.max(e-6,0),s=Math.min(e+6,t.length);for(let r=n;r<s;r++){let o=r+1;a.push(`${o===e?">":" "} ${o}: ${t[r]}`)}return a.join(`
`)}var Ud=new We;function Og(i){st._getMatrix(Ud,st.workingColorSpace,i);let e=`mat3( ${Ud.elements.map(t=>t.toFixed(4))} )`;switch(st.getTransfer(i)){case Xi:return[e,"LinearTransferOETF"];case ut:return[e,"sRGBTransferOETF"];default:return je("WebGLProgram: Unsupported color space: ",i),[e,"LinearTransferOETF"]}}function Od(i,e,t){let a=i.getShaderParameter(e,i.COMPILE_STATUS),s=(i.getShaderInfoLog(e)||"").trim();if(a&&s==="")return"";let r=/ERROR: 0:(\d+)/.exec(s);if(r){let o=parseInt(r[1]);return t.toUpperCase()+`

`+s+`

`+Ug(i.getShaderSource(e),o)}else return s}function zg(i,e){let t=Og(e);return[`vec4 ${i}( vec4 value ) {`,`	return ${t[1]}( vec4( ${t[0]} * value.rgb, value.a ) );`,"}"].join(`
`)}var Bg={[ch]:"Linear",[hh]:"Reinhard",[lh]:"Cineon",[dh]:"ACESFilmic",[uh]:"AgX",[bh]:"Neutral",[fh]:"Custom"};function jg(i,e){let t=Bg[e];return t===void 0?(je("WebGLProgram: Unsupported toneMapping:",e),"vec3 "+i+"( vec3 color ) { return LinearToneMapping( color ); }"):"vec3 "+i+"( vec3 color ) { return "+t+"ToneMapping( color ); }"}var Vo=new z;function Gg(){st.getLuminanceCoefficients(Vo);let i=Vo.x.toFixed(4),e=Vo.y.toFixed(4),t=Vo.z.toFixed(4);return["float luminance( const in vec3 rgb ) {",`	const vec3 weights = vec3( ${i}, ${e}, ${t} );`,"	return dot( weights, rgb );","}"].join(`
`)}function Hg(i){return[i.extensionClipCullDistance?"#extension GL_ANGLE_clip_cull_distance : require":"",i.extensionMultiDraw?"#extension GL_ANGLE_multi_draw : require":""].filter(Rs).join(`
`)}function Vg(i){let e=[];for(let t in i){let a=i[t];a!==!1&&e.push("#define "+t+" "+a)}return e.join(`
`)}function Wg(i,e){let t={},a=i.getProgramParameter(e,i.ACTIVE_ATTRIBUTES);for(let n=0;n<a;n++){let s=i.getActiveAttrib(e,n),r=s.name,o=1;s.type===i.FLOAT_MAT2&&(o=2),s.type===i.FLOAT_MAT3&&(o=3),s.type===i.FLOAT_MAT4&&(o=4),t[r]={type:s.type,location:i.getAttribLocation(e,r),locationSize:o}}return t}function Rs(i){return i!==""}function zd(i,e){let t=e.numSpotLightShadows+e.numSpotLightMaps-e.numSpotLightShadowsWithMaps;return i.replace(/NUM_SUN_LIGHTS/g,e.numSunLights).replace(/NUM_DIR_LIGHTS/g,e.numDirLights).replace(/NUM_SPOT_LIGHTS/g,e.numSpotLights).replace(/NUM_SPOT_LIGHT_MAPS/g,e.numSpotLightMaps).replace(/NUM_SPOT_LIGHT_COORDS/g,t).replace(/NUM_RECT_AREA_LIGHTS/g,e.numRectAreaLights).replace(/NUM_POINT_LIGHTS/g,e.numPointLights).replace(/NUM_HEMI_LIGHTS/g,e.numHemiLights).replace(/NUM_SUN_LIGHT_SHADOWS/g,e.numSunLightShadows).replace(/NUM_DIR_LIGHT_SHADOWS/g,e.numDirLightShadows).replace(/NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS/g,e.numSpotLightShadowsWithMaps).replace(/NUM_SPOT_LIGHT_SHADOWS/g,e.numSpotLightShadows).replace(/NUM_POINT_LIGHT_SHADOWS/g,e.numPointLightShadows).replace(/NUM_LIGHT_PROBE_GRIDS/g,e.numLightProbeGrids)}function Bd(i,e){return i.replace(/NUM_CLIPPING_PLANES/g,e.numClippingPlanes).replace(/UNION_CLIPPING_PLANES/g,e.numClippingPlanes-e.numClipIntersection)}var qg=/^[ \t]*#include +<([\w\d./]+)>/gm;function Oh(i){return i.replace(qg,Xg)}function Xg(i,e){let t=Je[e];if(t===void 0)throw new Error("THREE.WebGLProgram: Can not resolve #include <"+e+">");return Oh(t)}var Jg=/#pragma unroll_loop_start\s+for\s*\(\s*int\s+i\s*=\s*(\d+)\s*;\s*i\s*<\s*(\d+)\s*;\s*i\s*\+\+\s*\)\s*{([\s\S]+?)}\s+#pragma unroll_loop_end/g;function jd(i){return i.replace(Jg,Kg)}function Kg(i,e,t,a){let n="";for(let s=parseInt(e);s<parseInt(t);s++)n+=a.replace(/\[\s*i\s*\]/g,"[ "+s+" ]").replace(/UNROLLED_LOOP_INDEX/g,s);return n}function Gd(i){let e=`precision ${i.precision} float;
	precision ${i.precision} int;
	precision ${i.precision} sampler2D;
	precision ${i.precision} samplerCube;
	precision ${i.precision} sampler3D;
	precision ${i.precision} sampler2DArray;
	precision ${i.precision} sampler2DShadow;
	precision ${i.precision} samplerCubeShadow;
	precision ${i.precision} sampler2DArrayShadow;
	precision ${i.precision} isampler2D;
	precision ${i.precision} isampler3D;
	precision ${i.precision} isamplerCube;
	precision ${i.precision} isampler2DArray;
	precision ${i.precision} usampler2D;
	precision ${i.precision} usampler3D;
	precision ${i.precision} usamplerCube;
	precision ${i.precision} usampler2DArray;
	`;return i.precision==="highp"?e+=`
#define HIGH_PRECISION`:i.precision==="mediump"?e+=`
#define MEDIUM_PRECISION`:i.precision==="lowp"&&(e+=`
#define LOW_PRECISION`),e}var Yg={[ms]:"SHADOWMAP_TYPE_PCF",[Si]:"SHADOWMAP_TYPE_VSM"};function Zg(i){return Yg[i.shadowMapType]||"SHADOWMAP_TYPE_BASIC"}var Qg={[_n]:"ENVMAP_MODE_REFRACTION"};function $g(i){return i.envMap===!1?"ENVMAP_MODE_REFLECTION":Qg[i.envMapMode]||"ENVMAP_MODE_REFLECTION"}var e0={[oh]:"ENVMAP_BLENDING_MULTIPLY",[ad]:"ENVMAP_BLENDING_MIX",[nd]:"ENVMAP_BLENDING_ADD"};function t0(i){return i.envMap===!1?"ENVMAP_BLENDING_NONE":e0[i.combine]||"ENVMAP_BLENDING_NONE"}function a0(i,e,t,a){let n=i.getContext(),s=t.defines,r=t.vertexShader,o=t.fragmentShader,c=Zg(t),h=t.envMapPMREM===!0?"ENVMAP_TYPE_PMREM":"ENVMAP_TYPE_CUBE",d=$g(t),p=t0(t),u=Hg(t),l=Vg(s),b=n.createProgram(),g,f,m=t.glslVersion?"#version "+t.glslVersion+`
`:"";t.isRawShaderMaterial?(g=["#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,l].filter(Rs).join(`
`),g.length>0&&(g+=`
`),f=["#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,l].filter(Rs).join(`
`),f.length>0&&(f+=`
`)):(g=[Gd(t),"#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,l,t.extensionClipCullDistance?"#define USE_CLIP_DISTANCE":"",t.batching?"#define USE_BATCHING":"",t.batchingColor?"#define USE_BATCHING_COLOR":"",t.instancing?"#define USE_INSTANCING":"",t.instancingColor?"#define USE_INSTANCING_COLOR":"",t.instancingMorph?"#define USE_INSTANCING_MORPH":"",t.useFog&&t.fog?"#define USE_FOG":"",t.useFog&&t.fogExp2?"#define FOG_EXP2":"",t.map?"#define USE_MAP":"",t.envMap?"#define USE_ENVMAP":"",t.envMap?"#define "+d:"",t.lightMap?"#define USE_LIGHTMAP":"",t.aoMap?"#define USE_AOMAP":"",t.bumpMap?"#define USE_BUMPMAP":"",t.normalMap?"#define USE_NORMALMAP":"",t.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",t.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",t.displacementMap?"#define USE_DISPLACEMENTMAP":"",t.emissiveMap?"#define USE_EMISSIVEMAP":"",t.anisotropy?"#define USE_ANISOTROPY":"",t.anisotropyMap?"#define USE_ANISOTROPYMAP":"",t.clearcoatMap?"#define USE_CLEARCOATMAP":"",t.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",t.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",t.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",t.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",t.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",t.specularMap?"#define USE_SPECULARMAP":"",t.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",t.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",t.roughnessMap?"#define USE_ROUGHNESSMAP":"",t.metalnessMap?"#define USE_METALNESSMAP":"",t.alphaMap?"#define USE_ALPHAMAP":"",t.alphaHash?"#define USE_ALPHAHASH":"",t.transmission?"#define USE_TRANSMISSION":"",t.transmissionMap?"#define USE_TRANSMISSIONMAP":"",t.thicknessMap?"#define USE_THICKNESSMAP":"",t.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",t.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",t.mapUv?"#define MAP_UV "+t.mapUv:"",t.alphaMapUv?"#define ALPHAMAP_UV "+t.alphaMapUv:"",t.lightMapUv?"#define LIGHTMAP_UV "+t.lightMapUv:"",t.aoMapUv?"#define AOMAP_UV "+t.aoMapUv:"",t.emissiveMapUv?"#define EMISSIVEMAP_UV "+t.emissiveMapUv:"",t.bumpMapUv?"#define BUMPMAP_UV "+t.bumpMapUv:"",t.normalMapUv?"#define NORMALMAP_UV "+t.normalMapUv:"",t.displacementMapUv?"#define DISPLACEMENTMAP_UV "+t.displacementMapUv:"",t.metalnessMapUv?"#define METALNESSMAP_UV "+t.metalnessMapUv:"",t.roughnessMapUv?"#define ROUGHNESSMAP_UV "+t.roughnessMapUv:"",t.anisotropyMapUv?"#define ANISOTROPYMAP_UV "+t.anisotropyMapUv:"",t.clearcoatMapUv?"#define CLEARCOATMAP_UV "+t.clearcoatMapUv:"",t.clearcoatNormalMapUv?"#define CLEARCOAT_NORMALMAP_UV "+t.clearcoatNormalMapUv:"",t.clearcoatRoughnessMapUv?"#define CLEARCOAT_ROUGHNESSMAP_UV "+t.clearcoatRoughnessMapUv:"",t.diffuseRoughnessMapUv?"#define DIFFUSE_ROUGHNESSMAP_UV "+t.diffuseRoughnessMapUv:"",t.iridescenceMapUv?"#define IRIDESCENCEMAP_UV "+t.iridescenceMapUv:"",t.iridescenceThicknessMapUv?"#define IRIDESCENCE_THICKNESSMAP_UV "+t.iridescenceThicknessMapUv:"",t.sheenColorMapUv?"#define SHEEN_COLORMAP_UV "+t.sheenColorMapUv:"",t.sheenRoughnessMapUv?"#define SHEEN_ROUGHNESSMAP_UV "+t.sheenRoughnessMapUv:"",t.specularMapUv?"#define SPECULARMAP_UV "+t.specularMapUv:"",t.specularColorMapUv?"#define SPECULAR_COLORMAP_UV "+t.specularColorMapUv:"",t.specularIntensityMapUv?"#define SPECULAR_INTENSITYMAP_UV "+t.specularIntensityMapUv:"",t.transmissionMapUv?"#define TRANSMISSIONMAP_UV "+t.transmissionMapUv:"",t.thicknessMapUv?"#define THICKNESSMAP_UV "+t.thicknessMapUv:"",t.vertexTangents&&t.flatShading===!1?"#define USE_TANGENT":"",t.vertexNormals?"#define HAS_NORMAL":"",t.vertexColors?"#define USE_COLOR":"",t.vertexAlphas?"#define USE_COLOR_ALPHA":"",t.vertexUv1s?"#define USE_UV1":"",t.vertexUv2s?"#define USE_UV2":"",t.vertexUv3s?"#define USE_UV3":"",t.pointsUvs?"#define USE_POINTS_UV":"",t.flatShading?"#define FLAT_SHADED":"",t.skinning?"#define USE_SKINNING":"",t.morphTargets?"#define USE_MORPHTARGETS":"",t.morphNormals&&t.flatShading===!1?"#define USE_MORPHNORMALS":"",t.morphColors?"#define USE_MORPHCOLORS":"",t.morphTargetsCount>0?"#define MORPHTARGETS_TEXTURE_STRIDE "+t.morphTextureStride:"",t.morphTargetsCount>0?"#define MORPHTARGETS_COUNT "+t.morphTargetsCount:"",t.doubleSided?"#define DOUBLE_SIDED":"",t.flipSided?"#define FLIP_SIDED":"",t.shadowMapEnabled?"#define USE_SHADOWMAP":"",t.shadowMapEnabled?"#define "+c:"",t.sizeAttenuation?"#define USE_SIZEATTENUATION":"",t.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",t.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 modelMatrix;","uniform mat4 modelViewMatrix;","uniform mat4 projectionMatrix;","uniform mat4 viewMatrix;","uniform mat3 normalMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;","#ifdef USE_INSTANCING","	attribute mat4 instanceMatrix;","#endif","#ifdef USE_INSTANCING_COLOR","	attribute vec3 instanceColor;","#endif","#ifdef USE_INSTANCING_MORPH","	uniform sampler2D morphTexture;","#endif","attribute vec3 position;","attribute vec3 normal;","attribute vec2 uv;","#ifdef USE_UV1","	attribute vec2 uv1;","#endif","#ifdef USE_UV2","	attribute vec2 uv2;","#endif","#ifdef USE_UV3","	attribute vec2 uv3;","#endif","#ifdef USE_TANGENT","	attribute vec4 tangent;","#endif","#if defined( USE_COLOR_ALPHA )","	attribute vec4 color;","#elif defined( USE_COLOR )","	attribute vec3 color;","#endif","#ifdef USE_SKINNING","	attribute vec4 skinIndex;","	attribute vec4 skinWeight;","#endif",`
`].filter(Rs).join(`
`),f=[Gd(t),"#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,l,t.useFog&&t.fog?"#define USE_FOG":"",t.useFog&&t.fogExp2?"#define FOG_EXP2":"",t.alphaToCoverage?"#define ALPHA_TO_COVERAGE":"",t.map?"#define USE_MAP":"",t.matcap?"#define USE_MATCAP":"",t.envMap?"#define USE_ENVMAP":"",t.envMap?"#define "+h:"",t.envMap?"#define "+d:"",t.envMap?"#define "+p:"",t.envMapPMREM?"#define ENVMAP_MAX_LOD "+t.envMapMaxLod+".0":"",t.envMapPMREM?"#define ENVMAP_SIZE "+t.envMapSize+".0":"",t.lightMap?"#define USE_LIGHTMAP":"",t.aoMap?"#define USE_AOMAP":"",t.bumpMap?"#define USE_BUMPMAP":"",t.normalMap?"#define USE_NORMALMAP":"",t.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",t.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",t.packedNormalMap?"#define USE_PACKED_NORMALMAP":"",t.emissiveMap?"#define USE_EMISSIVEMAP":"",t.anisotropy?"#define USE_ANISOTROPY":"",t.anisotropyMap?"#define USE_ANISOTROPYMAP":"",t.clearcoat?"#define USE_CLEARCOAT":"",t.clearcoatMap?"#define USE_CLEARCOATMAP":"",t.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",t.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",t.diffuseRoughness?"#define USE_DIFFUSE_ROUGHNESS":"",t.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",t.dispersion?"#define USE_DISPERSION":"",t.retroreflection?"#define USE_RETROREFLECTION":"",t.iridescence?"#define USE_IRIDESCENCE":"",t.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",t.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",t.specularMap?"#define USE_SPECULARMAP":"",t.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",t.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",t.roughnessMap?"#define USE_ROUGHNESSMAP":"",t.metalnessMap?"#define USE_METALNESSMAP":"",t.alphaMap?"#define USE_ALPHAMAP":"",t.alphaTest?"#define USE_ALPHATEST":"",t.alphaHash?"#define USE_ALPHAHASH":"",t.sheen?"#define USE_SHEEN":"",t.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",t.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",t.transmission?"#define USE_TRANSMISSION":"",t.transmissionMap?"#define USE_TRANSMISSIONMAP":"",t.thicknessMap?"#define USE_THICKNESSMAP":"",t.vertexTangents&&t.flatShading===!1?"#define USE_TANGENT":"",t.vertexColors||t.instancingColor?"#define USE_COLOR":"",t.vertexAlphas||t.batchingColor?"#define USE_COLOR_ALPHA":"",t.vertexUv1s?"#define USE_UV1":"",t.vertexUv2s?"#define USE_UV2":"",t.vertexUv3s?"#define USE_UV3":"",t.pointsUvs?"#define USE_POINTS_UV":"",t.gradientMap?"#define USE_GRADIENTMAP":"",t.flatShading?"#define FLAT_SHADED":"",t.doubleSided?"#define DOUBLE_SIDED":"",t.flipSided?"#define FLIP_SIDED":"",t.shadowMapEnabled?"#define USE_SHADOWMAP":"",t.shadowMapEnabled?"#define "+c:"",t.premultipliedAlpha?"#define PREMULTIPLIED_ALPHA":"",t.decodeVideoTexture?"#define DECODE_VIDEO_TEXTURE":"",t.decodeVideoTextureEmissive?"#define DECODE_VIDEO_TEXTURE_EMISSIVE":"",t.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",t.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 viewMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;",t.toneMapping!==xa?"#define TONE_MAPPING":"",t.toneMapping!==xa?Je.tonemapping_pars_fragment:"",t.toneMapping!==xa?jg("toneMapping",t.toneMapping):"",t.dithering?"#define DITHERING":"",t.opaque?"#define OPAQUE":"",Je.colorspace_pars_fragment,zg("linearToOutputTexel",t.outputColorSpace),Gg(),t.useDepthPacking?"#define DEPTH_PACKING "+t.depthPacking:"",`
`].filter(Rs).join(`
`)),r=Oh(r),r=zd(r,t),r=Bd(r,t),o=Oh(o),o=zd(o,t),o=Bd(o,t),r=jd(r),o=jd(o),t.isRawShaderMaterial!==!0&&(m=`#version 300 es
`,g=[u,"#define attribute in","#define varying out","#define texture2D texture"].join(`
`)+`
`+g,f=["#define varying in",t.glslVersion===Ri?"":"layout(location = 0) out highp vec4 pc_fragColor;",t.glslVersion===Ri?"":"#define gl_FragColor pc_fragColor","#define gl_FragDepthEXT gl_FragDepth","#define texture2D texture","#define textureCube texture","#define texture2DProj textureProj","#define texture2DLodEXT textureLod","#define texture2DProjLodEXT textureProjLod","#define textureCubeLodEXT textureLod","#define texture2DGradEXT textureGrad","#define texture2DProjGradEXT textureProjGrad","#define textureCubeGradEXT textureGrad"].join(`
`)+`
`+f);let M=m+g+r,w=m+f+o,x=Ld(n,n.VERTEX_SHADER,M),y=Ld(n,n.FRAGMENT_SHADER,w);n.attachShader(b,x),n.attachShader(b,y),t.index0AttributeName!==void 0?n.bindAttribLocation(b,0,t.index0AttributeName):t.hasPositionAttribute===!0&&n.bindAttribLocation(b,0,"position"),n.linkProgram(b);function _(T){if(i.debug.checkShaderErrors){let I=n.getProgramInfoLog(b)||"",D=n.getShaderInfoLog(x)||"",P=n.getShaderInfoLog(y)||"",L=I.trim(),B=D.trim(),k=P.trim(),N=!0,G=!0;if(n.getProgramParameter(b,n.LINK_STATUS)===!1)if(N=!1,typeof i.debug.onShaderError=="function")i.debug.onShaderError(n,b,x,y);else{let j=Od(n,x,"vertex"),W=Od(n,y,"fragment");ze("WebGLProgram: Shader Error "+n.getError()+" - VALIDATE_STATUS "+n.getProgramParameter(b,n.VALIDATE_STATUS)+`

Material Name: `+T.name+`
Material Type: `+T.type+`

Program Info Log: `+L+`
`+j+`
`+W)}else L!==""?je("WebGLProgram: Program Info Log:",L):(B===""||k==="")&&(G=!1);G&&(T.diagnostics={runnable:N,programLog:L,vertexShader:{log:B,prefix:g},fragmentShader:{log:k,prefix:f}})}n.deleteShader(x),n.deleteShader(y),v=new Ci(n,b),S=Wg(n,b)}let v;this.getUniforms=function(){return v===void 0&&_(this),v};let S;this.getAttributes=function(){return S===void 0&&_(this),S};let R=t.rendererExtensionParallelShaderCompile===!1;return this.isReady=function(){return R===!1&&(R=n.getProgramParameter(b,Dg)),R},this.destroy=function(){a.releaseStatesOfProgram(this),n.deleteProgram(b),this.program=void 0},this.type=t.shaderType,this.name=t.shaderName,this.id=Lg++,this.cacheKey=e,this.usedTimes=1,this.program=b,this.vertexShader=x,this.fragmentShader=y,this}var n0=0,zh=class{constructor(){this.shaderCache=new Map,this.materialCache=new Map}update(e,t,a){let n=this._getShaderCacheForMaterial(e);return n.has(t)===!1&&(n.add(t),t.usedTimes++),n.has(a)===!1&&(n.add(a),a.usedTimes++),this}remove(e){let t=this.materialCache.get(e);for(let a of t)a.usedTimes--,a.usedTimes===0&&this.shaderCache.delete(a.code);return this.materialCache.delete(e),this}getVertexShaderStage(e){return this._getShaderStage(e.vertexShader)}getFragmentShaderStage(e){return this._getShaderStage(e.fragmentShader)}dispose(){this.shaderCache.clear(),this.materialCache.clear()}_getShaderCacheForMaterial(e){let t=this.materialCache,a=t.get(e);return a===void 0&&(a=new Set,t.set(e,a)),a}_getShaderStage(e){let t=this.shaderCache,a=t.get(e);return a===void 0&&(a=new Bh(e),t.set(e,a)),a}},Bh=class{constructor(e){this.id=n0++,this.code=e,this.usedTimes=0}};function i0(i){return i===wn||i===ws||i===Ss}function s0(i,e,t,a,n,s){let r=new Yi,o=new zh,c=new Set,h=[],d=new Map,p=a.logarithmicDepthBuffer,u={MeshDepthMaterial:"depth",MeshDistanceMaterial:"distance",MeshNormalMaterial:"normal",MeshBasicMaterial:"basic",MeshLambertMaterial:"lambert",MeshPhongMaterial:"phong",MeshToonMaterial:"toon",MeshStandardMaterial:"physical",MeshPhysicalMaterial:"physical",MeshMatcapMaterial:"matcap",LineBasicMaterial:"basic",LineDashedMaterial:"dashed",PointsMaterial:"points",ShadowMaterial:"shadow",SpriteMaterial:"sprite"};function l(v){return c.add(v),v===0?"uv":`uv${v}`}function b(v,S,R,T,I,D){let P=T.fog,L=I.geometry,B=v.isMeshStandardMaterial||v.isMeshLambertMaterial||v.isMeshPhongMaterial?T.environment:null,k=v.isMeshStandardMaterial||v.isMeshLambertMaterial&&!v.envMap||v.isMeshPhongMaterial&&!v.envMap,N=e.get(v.envMap||B,k),G=u[v.type],j=a.precision;v.precision!==null&&(j=a.getMaxPrecision(v.precision),j!==v.precision&&je("WebGLProgram.getParameters:",v.precision,"not supported, using",j,"instead."));let W=L.morphAttributes.position||L.morphAttributes.normal||L.morphAttributes.color,te=W!==void 0?W.length:0,ce=0;L.morphAttributes.position!==void 0&&(ce=1),L.morphAttributes.normal!==void 0&&(ce=2),L.morphAttributes.color!==void 0&&(ce=3);let he,X,ne,K;if(G){let Se=Va[G];he=Se.vertexShader,X=Se.fragmentShader}else{he=v.vertexShader,X=v.fragmentShader;let Se=o.getVertexShaderStage(v),Ze=o.getFragmentShaderStage(v);o.update(v,Se,Ze),ne=Se.id,K=Ze.id}let le=i.getRenderTarget(),$=i.state.buffers.depth.getReversed(),ue=I.isInstancedMesh===!0,Ue=I.isBatchedMesh===!0,Ie=!!v.map,Ke=!!v.matcap,ot=!!N,ae=ot&&N.isPMREMTexture===!0,me=!!v.aoMap,fe=!!v.lightMap,Re=!!v.bumpMap&&v.wireframe===!1,Me=!!v.normalMap,Xe=!!v.displacementMap,De=!!v.emissiveMap,$e=!!v.metalnessMap,nt=!!v.roughnessMap,lt=v.anisotropy>0,O=v.clearcoat>0,Et=v.diffuseRoughness>0,et=v.dispersion>0,bt=v.retroreflectivity>0,be=v.iridescence>0,St=v.sheen>0,Oe=v.transmission>0,Ve=lt&&!!v.anisotropyMap,C=O&&!!v.clearcoatMap,A=O&&!!v.clearcoatNormalMap,H=O&&!!v.clearcoatRoughnessMap,ie=Et&&!!v.diffuseRoughnessMap,ee=be&&!!v.iridescenceMap,pe=be&&!!v.iridescenceThicknessMap,xe=St&&!!v.sheenColorMap,Z=St&&!!v.sheenRoughnessMap,Q=!!v.specularMap,ge=!!v.specularColorMap,Ce=!!v.specularIntensityMap,F=Oe&&!!v.transmissionMap,Y=Oe&&!!v.thicknessMap,se=!!v.gradientMap,de=!!v.alphaMap,_e=v.alphaTest>0,we=!!v.alphaHash,Be=!!v.extensions,re=xa;v.toneMapped&&(le===null||le.isXRRenderTarget===!0)&&(re=i.toneMapping);let Ye=ae?N.isCompressedCubeTexture?N.image[0].mipmaps:N.mipmaps:null,Fe={shaderID:G,shaderType:v.type,shaderName:v.name,vertexShader:he,fragmentShader:X,defines:v.defines,customVertexShaderID:ne,customFragmentShaderID:K,isRawShaderMaterial:v.isRawShaderMaterial===!0,glslVersion:v.glslVersion,precision:j,batching:Ue,batchingColor:Ue&&I._colorsTexture!==null,instancing:ue,instancingColor:ue&&I.instanceColor!==null,instancingMorph:ue&&I.morphTexture!==null,outputColorSpace:le===null?i.outputColorSpace:le.isXRRenderTarget===!0?le.texture.colorSpace:st.workingColorSpace,alphaToCoverage:!!v.alphaToCoverage,map:Ie,matcap:Ke,envMap:ot,envMapMode:ot&&N.mapping,envMapPMREM:ae,envMapMaxLod:ae?Ye.length-1:null,envMapSize:ae?Ye[0].width:null,aoMap:me,lightMap:fe,bumpMap:Re,normalMap:Me,displacementMap:Xe,emissiveMap:De,normalMapObjectSpace:Me&&v.normalMapType===rd,normalMapTangentSpace:Me&&v.normalMapType===jo,packedNormalMap:Me&&v.normalMapType===jo&&i0(v.normalMap.format),metalnessMap:$e,roughnessMap:nt,anisotropy:lt,anisotropyMap:Ve,clearcoat:O,clearcoatMap:C,clearcoatNormalMap:A,clearcoatRoughnessMap:H,diffuseRoughness:Et,diffuseRoughnessMap:ie,dispersion:et,retroreflection:bt,iridescence:be,iridescenceMap:ee,iridescenceThicknessMap:pe,sheen:St,sheenColorMap:xe,sheenRoughnessMap:Z,specularMap:Q,specularColorMap:ge,specularIntensityMap:Ce,transmission:Oe,transmissionMap:F,thicknessMap:Y,gradientMap:se,opaque:v.transparent===!1&&v.blending===Ai&&v.alphaToCoverage===!1,alphaMap:de,alphaTest:_e,alphaHash:we,combine:v.combine,mapUv:Ie&&l(v.map.channel),aoMapUv:me&&l(v.aoMap.channel),lightMapUv:fe&&l(v.lightMap.channel),bumpMapUv:Re&&l(v.bumpMap.channel),normalMapUv:Me&&l(v.normalMap.channel),displacementMapUv:Xe&&l(v.displacementMap.channel),emissiveMapUv:De&&l(v.emissiveMap.channel),metalnessMapUv:$e&&l(v.metalnessMap.channel),roughnessMapUv:nt&&l(v.roughnessMap.channel),anisotropyMapUv:Ve&&l(v.anisotropyMap.channel),clearcoatMapUv:C&&l(v.clearcoatMap.channel),clearcoatNormalMapUv:A&&l(v.clearcoatNormalMap.channel),clearcoatRoughnessMapUv:H&&l(v.clearcoatRoughnessMap.channel),diffuseRoughnessMapUv:ie&&l(v.diffuseRoughnessMap.channel),iridescenceMapUv:ee&&l(v.iridescenceMap.channel),iridescenceThicknessMapUv:pe&&l(v.iridescenceThicknessMap.channel),sheenColorMapUv:xe&&l(v.sheenColorMap.channel),sheenRoughnessMapUv:Z&&l(v.sheenRoughnessMap.channel),specularMapUv:Q&&l(v.specularMap.channel),specularColorMapUv:ge&&l(v.specularColorMap.channel),specularIntensityMapUv:Ce&&l(v.specularIntensityMap.channel),transmissionMapUv:F&&l(v.transmissionMap.channel),thicknessMapUv:Y&&l(v.thicknessMap.channel),alphaMapUv:de&&l(v.alphaMap.channel),vertexTangents:!!L.attributes.tangent&&(Me||lt),vertexNormals:!!L.attributes.normal,vertexColors:v.vertexColors,vertexAlphas:v.vertexColors===!0&&!!L.attributes.color&&L.attributes.color.itemSize===4,pointsUvs:I.isPoints===!0&&!!L.attributes.uv&&(Ie||de),fog:!!P,useFog:v.fog===!0,fogExp2:!!P&&P.isFogExp2,flatShading:v.wireframe===!1&&(v.flatShading===!0||L.attributes.normal===void 0&&Me===!1&&(v.isMeshLambertMaterial||v.isMeshPhongMaterial||v.isMeshStandardMaterial||v.isMeshPhysicalMaterial)),sizeAttenuation:v.sizeAttenuation===!0,logarithmicDepthBuffer:p,reversedDepthBuffer:$,skinning:I.isSkinnedMesh===!0,hasPositionAttribute:L.attributes.position!==void 0,morphTargets:L.morphAttributes.position!==void 0,morphNormals:L.morphAttributes.normal!==void 0,morphColors:L.morphAttributes.color!==void 0,morphTargetsCount:te,morphTextureStride:ce,numSunLights:S.sun.length,numDirLights:S.directional.length,numPointLights:S.point.length,numSpotLights:S.spot.length,numSpotLightMaps:S.spotLightMap.length,numRectAreaLights:S.rectArea.length,numHemiLights:S.hemi.length,numSunLightShadows:S.sunShadowMap.length,numDirLightShadows:S.directionalShadowMap.length,numPointLightShadows:S.pointShadowMap.length,numSpotLightShadows:S.spotShadowMap.length,numSpotLightShadowsWithMaps:S.numSpotLightShadowsWithMaps,numLightProbeGrids:D.filter(Se=>Se.texture!==null).length,numClippingPlanes:s.numPlanes,numClipIntersection:s.numIntersection,dithering:v.dithering,shadowMapEnabled:i.shadowMap.enabled&&R.length>0,shadowMapType:i.shadowMap.type,toneMapping:re,decodeVideoTexture:Ie&&v.map.isVideoTexture===!0&&st.getTransfer(v.map.colorSpace)===ut,decodeVideoTextureEmissive:De&&v.emissiveMap.isVideoTexture===!0&&st.getTransfer(v.emissiveMap.colorSpace)===ut,premultipliedAlpha:v.premultipliedAlpha,doubleSided:v.side===jt,flipSided:v.side===Wt,useDepthPacking:v.depthPacking>=0,depthPacking:v.depthPacking||0,index0AttributeName:v.index0AttributeName,extensionClipCullDistance:Be&&v.extensions.clipCullDistance===!0&&t.has("WEBGL_clip_cull_distance"),extensionMultiDraw:(Be&&v.extensions.multiDraw===!0||Ue)&&t.has("WEBGL_multi_draw"),rendererExtensionParallelShaderCompile:t.has("KHR_parallel_shader_compile"),customProgramCacheKey:v.customProgramCacheKey()};return Fe.vertexUv1s=c.has(1),Fe.vertexUv2s=c.has(2),Fe.vertexUv3s=c.has(3),c.clear(),Fe}function g(v){let S=[];if(v.shaderID?S.push(v.shaderID):(S.push(v.customVertexShaderID),S.push(v.customFragmentShaderID)),v.defines!==void 0)for(let R in v.defines)S.push(R),S.push(v.defines[R]);return v.isRawShaderMaterial===!1&&(f(S,v),m(S,v)),S.push(v.customProgramCacheKey),S.join()}function f(v,S){v.push(S.precision),v.push(S.outputColorSpace),v.push(S.envMapMode),v.push(S.envMapPMREM),v.push(S.envMapMaxLod),v.push(S.envMapSize),v.push(S.mapUv),v.push(S.alphaMapUv),v.push(S.lightMapUv),v.push(S.aoMapUv),v.push(S.bumpMapUv),v.push(S.normalMapUv),v.push(S.displacementMapUv),v.push(S.emissiveMapUv),v.push(S.metalnessMapUv),v.push(S.roughnessMapUv),v.push(S.anisotropyMapUv),v.push(S.clearcoatMapUv),v.push(S.clearcoatNormalMapUv),v.push(S.clearcoatRoughnessMapUv),v.push(S.diffuseRoughnessMapUv),v.push(S.iridescenceMapUv),v.push(S.iridescenceThicknessMapUv),v.push(S.sheenColorMapUv),v.push(S.sheenRoughnessMapUv),v.push(S.specularMapUv),v.push(S.specularColorMapUv),v.push(S.specularIntensityMapUv),v.push(S.transmissionMapUv),v.push(S.thicknessMapUv),v.push(S.combine),v.push(S.fogExp2),v.push(S.sizeAttenuation),v.push(S.morphTargetsCount),v.push(S.numSunLights),v.push(S.numDirLights),v.push(S.numPointLights),v.push(S.numSpotLights),v.push(S.numSpotLightMaps),v.push(S.numHemiLights),v.push(S.numRectAreaLights),v.push(S.numSunLightShadows),v.push(S.numDirLightShadows),v.push(S.numPointLightShadows),v.push(S.numSpotLightShadows),v.push(S.numSpotLightShadowsWithMaps),v.push(S.numLightProbeGrids),v.push(S.shadowMapType),v.push(S.toneMapping),v.push(S.numClippingPlanes),v.push(S.numClipIntersection),v.push(S.depthPacking)}function m(v,S){r.disableAll(),S.instancing&&r.enable(0),S.instancingColor&&r.enable(1),S.instancingMorph&&r.enable(2),S.matcap&&r.enable(3),S.envMap&&r.enable(4),S.normalMapObjectSpace&&r.enable(5),S.normalMapTangentSpace&&r.enable(6),S.clearcoat&&r.enable(7),S.iridescence&&r.enable(8),S.alphaTest&&r.enable(9),S.vertexColors&&r.enable(10),S.vertexAlphas&&r.enable(11),S.vertexUv1s&&r.enable(12),S.vertexUv2s&&r.enable(13),S.vertexUv3s&&r.enable(14),S.vertexTangents&&r.enable(15),S.anisotropy&&r.enable(16),S.alphaHash&&r.enable(17),S.batching&&r.enable(18),S.dispersion&&r.enable(19),S.retroreflection&&r.enable(24),S.diffuseRoughness&&r.enable(25),S.batchingColor&&r.enable(20),S.gradientMap&&r.enable(21),S.packedNormalMap&&r.enable(22),S.vertexNormals&&r.enable(23),v.push(r.mask),r.disableAll(),S.fog&&r.enable(0),S.useFog&&r.enable(1),S.flatShading&&r.enable(2),S.logarithmicDepthBuffer&&r.enable(3),S.reversedDepthBuffer&&r.enable(4),S.skinning&&r.enable(5),S.morphTargets&&r.enable(6),S.morphNormals&&r.enable(7),S.morphColors&&r.enable(8),S.premultipliedAlpha&&r.enable(9),S.shadowMapEnabled&&r.enable(10),S.doubleSided&&r.enable(11),S.flipSided&&r.enable(12),S.useDepthPacking&&r.enable(13),S.dithering&&r.enable(14),S.transmission&&r.enable(15),S.sheen&&r.enable(16),S.opaque&&r.enable(17),S.pointsUvs&&r.enable(18),S.decodeVideoTexture&&r.enable(19),S.decodeVideoTextureEmissive&&r.enable(20),S.alphaToCoverage&&r.enable(21),S.numLightProbeGrids>0&&r.enable(22),S.hasPositionAttribute&&r.enable(23),v.push(r.mask)}function M(v){let S=u[v.type],R;if(S){let T=Va[S];R=wd.clone(T.uniforms)}else R=v.uniforms;return R}function w(v,S){let R=d.get(S);return R!==void 0?++R.usedTimes:(R=new a0(i,S,v,n),h.push(R),d.set(S,R)),R}function x(v){if(--v.usedTimes===0){let S=h.indexOf(v);h[S]=h[h.length-1],h.pop(),d.delete(v.cacheKey),v.destroy()}}function y(v){o.remove(v)}function _(){o.dispose()}return{getParameters:b,getProgramCacheKey:g,getUniforms:M,acquireProgram:w,releaseProgram:x,releaseShaderCache:y,programs:h,dispose:_}}function r0(){let i=new WeakMap;function e(r){return i.has(r)}function t(r){let o=i.get(r);return o===void 0&&(o={},i.set(r,o)),o}function a(r){i.delete(r)}function n(r,o,c){i.get(r)[o]=c}function s(){i=new WeakMap}return{has:e,get:t,remove:a,update:n,dispose:s}}function o0(i,e){return i.groupOrder!==e.groupOrder?i.groupOrder-e.groupOrder:i.renderOrder!==e.renderOrder?i.renderOrder-e.renderOrder:i.material.id!==e.material.id?i.material.id-e.material.id:i.materialVariant!==e.materialVariant?i.materialVariant-e.materialVariant:i.z!==e.z?i.z-e.z:i.id-e.id}function Hd(i,e){return i.groupOrder!==e.groupOrder?i.groupOrder-e.groupOrder:i.renderOrder!==e.renderOrder?i.renderOrder-e.renderOrder:i.z!==e.z?e.z-i.z:i.id-e.id}function Vd(){let i=[],e=0,t=[],a=[],n=[];function s(){e=0,t.length=0,a.length=0,n.length=0}function r(u){let l=0;return u.isInstancedMesh&&(l+=2),u.isSkinnedMesh&&(l+=1),l}function o(u,l,b,g,f,m){let M=i[e];return M===void 0?(M={id:u.id,object:u,geometry:l,material:b,materialVariant:r(u),groupOrder:g,renderOrder:u.renderOrder,z:f,group:m},i[e]=M):(M.id=u.id,M.object=u,M.geometry=l,M.material=b,M.materialVariant=r(u),M.groupOrder=g,M.renderOrder=u.renderOrder,M.z=f,M.group=m),e++,M}function c(u,l,b,g,f,m,M){M.reversedDepth===!0&&(f=-f);let w=o(u,l,b,g,f,m);b.transmission>0?a.push(w):b.transparent===!0?n.push(w):t.push(w)}function h(u,l,b,g,f,m){let M=o(u,l,b,g,f,m);b.transmission>0?a.unshift(M):b.transparent===!0?n.unshift(M):t.unshift(M)}function d(u,l){t.length>1&&t.sort(u||o0),a.length>1&&a.sort(l||Hd),n.length>1&&n.sort(l||Hd)}function p(){for(let u=e,l=i.length;u<l;u++){let b=i[u];if(b.id===null)break;b.id=null,b.object=null,b.geometry=null,b.material=null,b.group=null}}return{opaque:t,transmissive:a,transparent:n,init:s,push:c,unshift:h,finish:p,sort:d}}function c0(){let i=new WeakMap;function e(a,n){let s=i.get(a),r;return s===void 0?(r=new Vd,i.set(a,[r])):n>=s.length?(r=new Vd,s.push(r)):r=s[n],r}function t(){i=new WeakMap}return{get:e,dispose:t}}function h0(){let i={};return{get:function(e){if(i[e.id]!==void 0)return i[e.id];let t;switch(e.type){case"SunLight":case"DirectionalLight":t={direction:new z,color:new Ge};break;case"SpotLight":t={position:new z,direction:new z,color:new Ge,distance:0,coneCos:0,penumbraCos:0,decay:0};break;case"PointLight":t={position:new z,color:new Ge,distance:0,decay:0};break;case"HemisphereLight":t={direction:new z,skyColor:new Ge,groundColor:new Ge};break;case"RectAreaLight":t={color:new Ge,position:new z,halfWidth:new z,halfHeight:new z};break}return i[e.id]=t,t}}}function l0(){let i={};return{get:function(e){if(i[e.id]!==void 0)return i[e.id];let t;switch(e.type){case"SunLight":case"DirectionalLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new oe};break;case"SpotLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new oe};break;case"PointLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new oe,shadowCameraNear:1,shadowCameraFar:1e3};break}return i[e.id]=t,t}}}var d0=0;function f0(i,e){return(e.castShadow?2:0)-(i.castShadow?2:0)+(e.map?1:0)-(i.map?1:0)}function u0(i){let e=new h0,t=l0(),a={version:0,hash:{sunLength:-1,directionalLength:-1,pointLength:-1,spotLength:-1,rectAreaLength:-1,hemiLength:-1,numSunShadows:-1,numDirectionalShadows:-1,numPointShadows:-1,numSpotShadows:-1,numSpotMaps:-1},ambient:[0,0,0],sun:[],sunShadow:[],sunShadowMap:[],sunShadowMatrix:[],sunShadowCascade:[],directional:[],directionalShadow:[],directionalShadowMap:[],directionalShadowMatrix:[],spot:[],spotLightMap:[],spotShadow:[],spotShadowMap:[],spotLightMatrix:[],rectArea:[],rectAreaLTC1:null,rectAreaLTC2:null,point:[],pointShadow:[],pointShadowMap:[],pointShadowMatrix:[],hemi:[],numSpotLightShadowsWithMaps:0},n=new z,s=new dt,r=new dt;function o(h){let d=0,p=0,u=0,l=0,b=0,g=0,f=0,m=0,M=0,w=0,x=0,y=0,_=0,v=0,S=0,R=0;h.sort(f0);for(let I=0,D=h.length;I<D;I++){let P=h[I],L=P.color,B=P.intensity,k=P.distance,N=null;if(P.shadow&&P.shadow.map&&(P.shadow.map.texture.format===wn?N=P.shadow.map.texture:N=P.shadow.map.depthTexture||P.shadow.map.texture),P.isAmbientLight)d+=L.r*B,p+=L.g*B,u+=L.b*B;else if(P.isSunLight){let G=e.get(P);if(G.color.copy(P.color).multiplyScalar(P.intensity),P.castShadow){let j=P.shadow,W=t.get(P);W.shadowIntensity=j.intensity,W.shadowBias=j.bias,W.shadowNormalBias=j.normalBias,W.shadowRadius=j.radius,W.shadowMapSize.copy(j.mapSize).multiply(j.getFrameExtents()),a.sunShadow[b]=W,a.sunShadowMap[b]=N;let te=j.getViewportCount();for(let ce=0;ce<te;ce++)a.sunShadowMatrix[g+ce]=j.getMatrix(ce),a.sunShadowCascade[g+ce]=j._cascadeData[ce];g+=te,b++}a.sun[l]=G,l++}else if(P.isDirectionalLight){let G=e.get(P);if(G.color.copy(P.color).multiplyScalar(P.intensity),P.castShadow){let j=P.shadow,W=t.get(P);W.shadowIntensity=j.intensity,W.shadowBias=j.bias,W.shadowNormalBias=j.normalBias,W.shadowRadius=j.radius,W.shadowMapSize=j.mapSize,a.directionalShadow[f]=W,a.directionalShadowMap[f]=N,a.directionalShadowMatrix[f]=P.shadow.matrix,y++}a.directional[f]=G,f++}else if(P.isSpotLight){let G=e.get(P);G.position.setFromMatrixPosition(P.matrixWorld),G.color.copy(L).multiplyScalar(B),G.distance=k,G.coneCos=Math.cos(P.angle),G.penumbraCos=Math.cos(P.angle*(1-P.penumbra)),G.decay=P.decay,a.spot[M]=G;let j=P.shadow;if(P.map&&(a.spotLightMap[S]=P.map,S++,j.updateMatrices(P),P.castShadow&&R++),a.spotLightMatrix[M]=j.matrix,P.castShadow){let W=t.get(P);W.shadowIntensity=j.intensity,W.shadowBias=j.bias,W.shadowNormalBias=j.normalBias,W.shadowRadius=j.radius,W.shadowMapSize=j.mapSize,a.spotShadow[M]=W,a.spotShadowMap[M]=N,v++}M++}else if(P.isRectAreaLight){let G=e.get(P);G.color.copy(L).multiplyScalar(B),G.halfWidth.set(P.width*.5,0,0),G.halfHeight.set(0,P.height*.5,0),a.rectArea[w]=G,w++}else if(P.isPointLight){let G=e.get(P);if(G.color.copy(P.color).multiplyScalar(P.intensity),G.distance=P.distance,G.decay=P.decay,P.castShadow){let j=P.shadow,W=t.get(P);W.shadowIntensity=j.intensity,W.shadowBias=j.bias,W.shadowNormalBias=j.normalBias,W.shadowRadius=j.radius,W.shadowMapSize=j.mapSize,W.shadowCameraNear=j.camera.near,W.shadowCameraFar=j.camera.far,a.pointShadow[m]=W,a.pointShadowMap[m]=N,a.pointShadowMatrix[m]=P.shadow.matrix,_++}a.point[m]=G,m++}else if(P.isHemisphereLight){let G=e.get(P);G.skyColor.copy(P.color).multiplyScalar(B),G.groundColor.copy(P.groundColor).multiplyScalar(B),a.hemi[x]=G,x++}}w>0&&(i.has("OES_texture_float_linear")===!0?(a.rectAreaLTC1=Ae.LTC_FLOAT_1,a.rectAreaLTC2=Ae.LTC_FLOAT_2):(a.rectAreaLTC1=Ae.LTC_HALF_1,a.rectAreaLTC2=Ae.LTC_HALF_2)),a.ambient[0]=d,a.ambient[1]=p,a.ambient[2]=u;let T=a.hash;(T.sunLength!==l||T.directionalLength!==f||T.pointLength!==m||T.spotLength!==M||T.rectAreaLength!==w||T.hemiLength!==x||T.numSunShadows!==b||T.numDirectionalShadows!==y||T.numPointShadows!==_||T.numSpotShadows!==v||T.numSpotMaps!==S)&&(a.sun.length=l,a.directional.length=f,a.spot.length=M,a.rectArea.length=w,a.point.length=m,a.hemi.length=x,a.sunShadow.length=b,a.sunShadowMap.length=b,a.sunShadowMatrix.length=g,a.sunShadowCascade.length=g,a.directionalShadow.length=y,a.directionalShadowMap.length=y,a.directionalShadowMatrix.length=y,a.pointShadow.length=_,a.pointShadowMap.length=_,a.pointShadowMatrix.length=_,a.spotShadow.length=v,a.spotShadowMap.length=v,a.spotLightMatrix.length=v+S-R,a.spotLightMap.length=S,a.numSpotLightShadowsWithMaps=R,T.sunLength=l,T.directionalLength=f,T.pointLength=m,T.spotLength=M,T.rectAreaLength=w,T.hemiLength=x,T.numSunShadows=b,T.numDirectionalShadows=y,T.numPointShadows=_,T.numSpotShadows=v,T.numSpotMaps=S,a.version=d0++)}function c(h,d){let p=0,u=0,l=0,b=0,g=0,f=0,m=d.matrixWorldInverse;for(let M=0,w=h.length;M<w;M++){let x=h[M];if(x.isSunLight){let y=a.sun[p];y.direction.setFromMatrixPosition(x.matrixWorld),y.direction.transformDirection(m),p++}else if(x.isDirectionalLight){let y=a.directional[u];y.direction.setFromMatrixPosition(x.matrixWorld),n.setFromMatrixPosition(x.target.matrixWorld),y.direction.sub(n),y.direction.transformDirection(m),u++}else if(x.isSpotLight){let y=a.spot[b];y.position.setFromMatrixPosition(x.matrixWorld),y.position.applyMatrix4(m),y.direction.setFromMatrixPosition(x.matrixWorld),n.setFromMatrixPosition(x.target.matrixWorld),y.direction.sub(n),y.direction.transformDirection(m),b++}else if(x.isRectAreaLight){let y=a.rectArea[g];y.position.setFromMatrixPosition(x.matrixWorld),y.position.applyMatrix4(m),r.identity(),s.copy(x.matrixWorld),s.premultiply(m),r.extractRotation(s),y.halfWidth.set(x.width*.5,0,0),y.halfHeight.set(0,x.height*.5,0),y.halfWidth.applyMatrix4(r),y.halfHeight.applyMatrix4(r),g++}else if(x.isPointLight){let y=a.point[l];y.position.setFromMatrixPosition(x.matrixWorld),y.position.applyMatrix4(m),l++}else if(x.isHemisphereLight){let y=a.hemi[f];y.direction.setFromMatrixPosition(x.matrixWorld),y.direction.transformDirection(m),f++}}}return{setup:o,setupView:c,state:a}}function Wd(i){let e=new u0(i),t=[],a=[],n=[];function s(p){d.camera=p,t.length=0,a.length=0,n.length=0}function r(p){p.isLightProbeGrid?n.push(p):t.push(p)}function o(p){a.push(p)}function c(){e.setup(t),n.sort((p,u)=>p.priority-u.priority||p.id-u.id)}function h(p){e.setupView(t,p)}let d={lightsArray:t,shadowsArray:a,lightProbeGridArray:n,camera:null,lights:e,transmissionRenderTarget:{},textureUnits:0};return{init:s,state:d,setupLights:c,setupLightsView:h,pushLight:r,pushShadow:o}}function b0(i){let e=new WeakMap;function t(n,s=0){let r=e.get(n),o;return r===void 0?(o=new Wd(i),e.set(n,[o])):s>=r.length?(o=new Wd(i),r.push(o)):o=r[s],o}function a(){e=new WeakMap}return{get:t,dispose:a}}var p0=`void main() {
	gl_Position = vec4( position, 1.0 );
}`,m0=`uniform sampler2D shadow_pass;
uniform vec2 resolution;
uniform float radius;
void main() {
	const float samples = float( VSM_SAMPLES );
	float mean = 0.0;
	float squared_mean = 0.0;
	float uvStride = samples <= 1.0 ? 0.0 : 2.0 / ( samples - 1.0 );
	float uvStart = samples <= 1.0 ? 0.0 : - 1.0;
	for ( float i = 0.0; i < samples; i ++ ) {
		float uvOffset = uvStart + i * uvStride;
		#ifdef HORIZONTAL_PASS
			vec2 distribution = textureLod( shadow_pass, ( gl_FragCoord.xy + vec2( uvOffset, 0.0 ) * radius ) / resolution, 0.0 ).rg;
			mean += distribution.x;
			squared_mean += distribution.y * distribution.y + distribution.x * distribution.x;
		#else
			float depth = textureLod( shadow_pass, ( gl_FragCoord.xy + vec2( 0.0, uvOffset ) * radius ) / resolution, 0.0 ).r;
			mean += depth;
			squared_mean += depth * depth;
		#endif
	}
	mean = mean / samples;
	squared_mean = squared_mean / samples;
	float std_dev = sqrt( max( 0.0, squared_mean - mean * mean ) );
	gl_FragColor = vec4( mean, std_dev, 0.0, 1.0 );
}`,g0=[new z(1,0,0),new z(-1,0,0),new z(0,1,0),new z(0,-1,0),new z(0,0,1),new z(0,0,-1)],x0=[new z(0,-1,0),new z(0,-1,0),new z(0,0,1),new z(0,0,-1),new z(0,-1,0),new z(0,-1,0)],qd=new dt,Ts=new z,Nh=new z;function v0(i,e,t){let a=new mn,n=new oe,s=new oe,r=new rt,o=new Or,c=new zr,h={},d=t.maxTextureSize,p={[yn]:Wt,[Wt]:yn,[jt]:jt},u=new $t({defines:{VSM_SAMPLES:8},uniforms:{shadow_pass:{value:null},resolution:{value:new oe},radius:{value:4}},vertexShader:p0,fragmentShader:m0}),l=u.clone();l.defines.HORIZONTAL_PASS=1;let b=new It;b.setAttribute("position",new Mt(new Float32Array([-1,-1,.5,3,-1,.5,-1,3,.5]),3));let g=new ct(b,u),f=this;this.enabled=!1,this.autoUpdate=!0,this.needsUpdate=!1,this.type=ms;let m=this.type;this.render=function(_,v,S){if(f.enabled===!1||f.autoUpdate===!1&&f.needsUpdate===!1||_.length===0)return;this.type===Gl&&(je("WebGLShadowMap: PCFSoftShadowMap has been removed. Using PCFShadowMap instead."),this.type=ms);let R=i.getRenderTarget(),T=i.getActiveCubeFace(),I=i.getActiveMipmapLevel(),D=i.state;D.setBlending(an),D.buffers.depth.getReversed()===!0?D.buffers.color.setClear(0,0,0,0):D.buffers.color.setClear(1,1,1,1),D.buffers.depth.setTest(!0),D.setScissorTest(!1);let P=m!==this.type;P&&v.traverse(function(L){L.material&&(Array.isArray(L.material)?L.material.forEach(B=>B.needsUpdate=!0):L.material.needsUpdate=!0)});for(let L=0,B=_.length;L<B;L++){let k=_[L],N=k.shadow;if(N===void 0){je("WebGLShadowMap:",k,"has no shadow.");continue}if(N.autoUpdate===!1&&N.needsUpdate===!1)continue;n.copy(N.mapSize);let G=N.getFrameExtents();n.multiply(G),s.copy(N.mapSize),(n.x>d||n.y>d)&&(n.x>d&&(s.x=Math.floor(d/G.x),n.x=s.x*G.x,N.mapSize.x=s.x),n.y>d&&(s.y=Math.floor(d/G.y),n.y=s.y*G.y,N.mapSize.y=s.y));let j=i.state.buffers.depth.getReversed();if(N.camera._reversedDepth=j,N.map===null||P===!0){if(N.map!==null&&(N.map.depthTexture!==null&&(N.map.depthTexture.dispose(),N.map.depthTexture=null),N.map.dispose()),this.type===Si){if(k.isPointLight){je("WebGLShadowMap: VSM shadow maps are not supported for PointLights. Use PCF or BasicShadowMap instead.");continue}N.map=new Bt(n.x,n.y,{format:wn,type:la,minFilter:_t,magFilter:_t,generateMipmaps:!1}),N.map.texture.name=k.name+".shadowMap",N.map.depthTexture=new Ca(n.x,n.y,ha),N.map.depthTexture.name=k.name+".shadowMapDepth",N.map.depthTexture.format=La,N.map.depthTexture.compareFunction=null,N.map.depthTexture.minFilter=gt,N.map.depthTexture.magFilter=gt}else k.isPointLight?(N.map=new Is(n.x),N.map.depthTexture=new ns(n.x,ca)):(N.map=new Bt(n.x,n.y),N.map.depthTexture=new Ca(n.x,n.y,ca)),N.map.depthTexture.name=k.name+".shadowMap",N.map.depthTexture.format=La,this.type===ms?(N.map.depthTexture.compareFunction=j?wh:As,N.map.depthTexture.minFilter=_t,N.map.depthTexture.magFilter=_t):(N.map.depthTexture.compareFunction=null,N.map.depthTexture.minFilter=gt,N.map.depthTexture.magFilter=gt);N.camera.updateProjectionMatrix()}N.map.isWebGLCubeRenderTarget!==!0&&(N.map.width!==n.x||N.map.height!==n.y)&&N.map.setSize(n.x,n.y);let W=N.map.isWebGLCubeRenderTarget?6:N.getViewportCount();k.isPointLight!==!0&&N.updateMatrices(k,S);let te=(N.camera.layers.mask&4294967294)!==0?N.camera.layers:S.layers;for(let ce=0;ce<W;ce++){let he=N.getCamera(ce);if(k.isPointLight){let X=N.camera,ne=N.matrix,K=k.distance||X.far;K!==X.far&&(X.far=K,X.updateProjectionMatrix()),Ts.setFromMatrixPosition(k.matrixWorld),X.position.copy(Ts),Nh.copy(X.position),Nh.add(g0[ce]),X.up.copy(x0[ce]),X.lookAt(Nh),X.updateMatrixWorld(),ne.makeTranslation(-Ts.x,-Ts.y,-Ts.z),qd.multiplyMatrices(X.projectionMatrix,X.matrixWorldInverse),N._frustum.setFromProjectionMatrix(qd,X.coordinateSystem,X.reversedDepth)}if(N.map.isWebGLCubeRenderTarget)i.setRenderTarget(N.map,ce),i.clear();else{ce===0&&(i.setRenderTarget(N.map),i.clear());let X=N.getViewport(ce);r.set(s.x*X.x,s.y*X.y,s.x*X.z,s.y*X.w),D.viewport(r)}a=N.getFrustum(ce),x(v,S,he,k,te,this.type)}N.isPointLightShadow!==!0&&this.type===Si&&M(N,S),N.needsUpdate=!1}m=this.type,f.needsUpdate=!1,i.setRenderTarget(R,T,I)};function M(_,v){let S=e.update(g);u.defines.VSM_SAMPLES!==_.blurSamples&&(u.defines.VSM_SAMPLES=_.blurSamples,l.defines.VSM_SAMPLES=_.blurSamples,u.needsUpdate=!0,l.needsUpdate=!0),_.mapPass===null?_.mapPass=new Bt(n.x,n.y,{format:wn,type:la}):(_.mapPass.width!==_.map.width||_.mapPass.height!==_.map.height)&&_.mapPass.setSize(_.map.width,_.map.height),u.uniforms.shadow_pass.value=_.map.depthTexture,u.uniforms.resolution.value.set(_.map.width,_.map.height),u.uniforms.radius.value=_.radius,i.setRenderTarget(_.mapPass),i.clear(),i.renderBufferDirect(v,null,S,u,g,null),l.uniforms.shadow_pass.value=_.mapPass.texture,l.uniforms.resolution.value.set(_.map.width,_.map.height),l.uniforms.radius.value=_.radius,i.setRenderTarget(_.map),i.clear(),i.renderBufferDirect(v,null,S,l,g,null)}function w(_,v,S,R){let T=null,I=S.isPointLight===!0?_.customDistanceMaterial:_.customDepthMaterial;if(I!==void 0)T=I;else if(T=S.isPointLight===!0?c:o,i.localClippingEnabled&&v.clipShadows===!0&&Array.isArray(v.clippingPlanes)&&v.clippingPlanes.length!==0||v.displacementMap&&v.displacementScale!==0||v.alphaMap&&v.alphaTest>0||v.map&&v.alphaTest>0||v.alphaToCoverage===!0){let D=T.uuid,P=v.uuid,L=h[D];L===void 0&&(L={},h[D]=L);let B=L[P];B===void 0&&(B=T.clone(),L[P]=B,v.addEventListener("dispose",y)),T=B}if(T.visible=v.visible,T.wireframe=v.wireframe,R===Si?T.side=v.shadowSide!==null?v.shadowSide:v.side:T.side=v.shadowSide!==null?v.shadowSide:p[v.side],T.alphaMap=v.alphaMap,T.alphaTest=v.alphaToCoverage===!0?.5:v.alphaTest,T.map=v.map,T.clipShadows=v.clipShadows,T.clippingPlanes=v.clippingPlanes,T.clipIntersection=v.clipIntersection,T.displacementMap=v.displacementMap,T.displacementScale=v.displacementScale,T.displacementBias=v.displacementBias,T.wireframeLinewidth=v.wireframeLinewidth,T.linewidth=v.linewidth,S.isPointLight===!0&&T.isMeshDistanceMaterial===!0){let D=i.properties.get(T);D.light=S}return T}function x(_,v,S,R,T,I){if(_.visible===!1)return;if(_.layers.test(T)&&(_.isMesh||_.isLine||_.isPoints)&&(_.castShadow||_.receiveShadow&&I===Si)&&(!_.frustumCulled||_.intersectsFrustum(a))){_.modelViewMatrix.multiplyMatrices(S.matrixWorldInverse,_.matrixWorld);let L=e.update(_),B=_.material;if(Array.isArray(B)){let k=L.groups;for(let N=0,G=k.length;N<G;N++){let j=k[N],W=B[j.materialIndex];if(W&&W.visible){let te=w(_,W,R,I);_.onBeforeShadow(i,_,v,S,L,te,j),i.renderBufferDirect(S,null,L,te,_,j),_.onAfterShadow(i,_,v,S,L,te,j)}}}else if(B.visible){let k=w(_,B,R,I);_.onBeforeShadow(i,_,v,S,L,k,null),i.renderBufferDirect(S,null,L,k,_,null),_.onAfterShadow(i,_,v,S,L,k,null)}}let P=_.children;for(let L=0,B=P.length;L<B;L++)x(P[L],v,S,R,T,I)}function y(_){_.target.removeEventListener("dispose",y);for(let S in h){let R=h[S],T=_.target.uuid;T in R&&(R[T].dispose(),delete R[T])}}}function y0(i,e){function t(){let F=!1,Y=new rt,se=null,de=new rt(0,0,0,0);return{setMask:function(_e){se!==_e&&!F&&(i.colorMask(_e,_e,_e,_e),se=_e)},setLocked:function(_e){F=_e},setClear:function(_e,we,Be,re,Ye){Ye===!0&&(_e*=re,we*=re,Be*=re),Y.set(_e,we,Be,re),de.equals(Y)===!1&&(i.clearColor(_e,we,Be,re),de.copy(Y))},reset:function(){F=!1,se=null,de.set(-1,0,0,0)}}}function a(){let F=!1,Y=!1,se=null,de=null,_e=null;return{setReversed:function(we){if(Y!==we){let Be=e.get("EXT_clip_control");we?Be.clipControlEXT(Be.LOWER_LEFT_EXT,Be.ZERO_TO_ONE_EXT):Be.clipControlEXT(Be.LOWER_LEFT_EXT,Be.NEGATIVE_ONE_TO_ONE_EXT),Y=we;let re=_e;_e=null,this.setClear(re)}},getReversed:function(){return Y},setTest:function(we){we?$(i.DEPTH_TEST):ue(i.DEPTH_TEST)},setMask:function(we){se!==we&&!F&&(i.depthMask(we),se=we)},setFunc:function(we){if(Y&&(we=gd[we]),de!==we){switch(we){case mr:i.depthFunc(i.NEVER);break;case gr:i.depthFunc(i.ALWAYS);break;case xr:i.depthFunc(i.LESS);break;case di:i.depthFunc(i.LEQUAL);break;case vr:i.depthFunc(i.EQUAL);break;case yr:i.depthFunc(i.GEQUAL);break;case Mr:i.depthFunc(i.GREATER);break;case _r:i.depthFunc(i.NOTEQUAL);break;default:i.depthFunc(i.LEQUAL)}de=we}},setLocked:function(we){F=we},setClear:function(we){_e!==we&&(_e=we,Y&&(we=1-we),i.clearDepth(we))},reset:function(){F=!1,se=null,de=null,_e=null,Y=!1}}}function n(){let F=!1,Y=null,se=null,de=null,_e=null,we=null,Be=null,re=null,Ye=null;return{setTest:function(Fe){F||(Fe?$(i.STENCIL_TEST):ue(i.STENCIL_TEST))},setMask:function(Fe){Y!==Fe&&!F&&(i.stencilMask(Fe),Y=Fe)},setFunc:function(Fe,Se,Ze){(se!==Fe||de!==Se||_e!==Ze)&&(i.stencilFunc(Fe,Se,Ze),se=Fe,de=Se,_e=Ze)},setOp:function(Fe,Se,Ze){(we!==Fe||Be!==Se||re!==Ze)&&(i.stencilOp(Fe,Se,Ze),we=Fe,Be=Se,re=Ze)},setLocked:function(Fe){F=Fe},setClear:function(Fe){Ye!==Fe&&(i.clearStencil(Fe),Ye=Fe)},reset:function(){F=!1,Y=null,se=null,de=null,_e=null,we=null,Be=null,re=null,Ye=null}}}let s=new t,r=new a,o=new n,c={},h=new WeakMap,d={},p={},u={},l=new WeakMap,b=[],g=null,f=!1,m=null,M=null,w=null,x=null,y=null,_=null,v=null,S=new Ge(0,0,0),R=0,T=!1,I=null,D=null,P=null,L=null,B=null,k=i.getParameter(i.MAX_COMBINED_TEXTURE_IMAGE_UNITS),N=!1,G=0,j=i.getParameter(i.VERSION);j.indexOf("WebGL")!==-1?(G=parseFloat(/^WebGL (\d)/.exec(j)[1]),N=G>=1):j.indexOf("OpenGL ES")!==-1&&(G=parseFloat(/^OpenGL ES (\d)/.exec(j)[1]),N=G>=2);let W=null,te={},ce=i.getParameter(i.SCISSOR_BOX),he=i.getParameter(i.VIEWPORT),X=new rt().fromArray(ce),ne=new rt().fromArray(he);function K(F,Y,se,de){let _e=new Uint8Array(4),we=i.createTexture();i.bindTexture(F,we),i.texParameteri(F,i.TEXTURE_MIN_FILTER,i.NEAREST),i.texParameteri(F,i.TEXTURE_MAG_FILTER,i.NEAREST);for(let Be=0;Be<se;Be++)F===i.TEXTURE_3D||F===i.TEXTURE_2D_ARRAY?i.texImage3D(Y,0,i.RGBA,1,1,de,0,i.RGBA,i.UNSIGNED_BYTE,_e):i.texImage2D(Y+Be,0,i.RGBA,1,1,0,i.RGBA,i.UNSIGNED_BYTE,_e);return we}let le={};le[i.TEXTURE_2D]=K(i.TEXTURE_2D,i.TEXTURE_2D,1),le[i.TEXTURE_CUBE_MAP]=K(i.TEXTURE_CUBE_MAP,i.TEXTURE_CUBE_MAP_POSITIVE_X,6),le[i.TEXTURE_2D_ARRAY]=K(i.TEXTURE_2D_ARRAY,i.TEXTURE_2D_ARRAY,1,1),le[i.TEXTURE_3D]=K(i.TEXTURE_3D,i.TEXTURE_3D,1,1),s.setClear(0,0,0,1),r.setClear(1),o.setClear(0),$(i.DEPTH_TEST),r.setFunc(di),Me(!1),Xe(ah),$(i.CULL_FACE),fe(an);function $(F){d[F]!==!0&&(i.enable(F),d[F]=!0)}function ue(F){d[F]!==!1&&(i.disable(F),d[F]=!1)}function Ue(F,Y){return F===i.FRAMEBUFFER?u[i.DRAW_FRAMEBUFFER]===Y&&u[i.READ_FRAMEBUFFER]===Y?!1:(i.bindFramebuffer(i.FRAMEBUFFER,Y),u[i.DRAW_FRAMEBUFFER]=Y,u[i.READ_FRAMEBUFFER]=Y,!0):u[F]===Y?!1:(i.bindFramebuffer(F,Y),u[F]=Y,!0)}function Ie(F){return F===i.FRAMEBUFFER&&(F=i.DRAW_FRAMEBUFFER),u[F]||null}function Ke(F,Y){let se=b,de=!1;if(F){se=l.get(Y),se===void 0&&(se=[],l.set(Y,se));let _e=F.textures;if(se.length!==_e.length||se[0]!==i.COLOR_ATTACHMENT0){for(let we=0,Be=_e.length;we<Be;we++)se[we]=i.COLOR_ATTACHMENT0+we;se.length=_e.length,de=!0}}else se[0]!==i.BACK&&(se[0]=i.BACK,de=!0);de&&i.drawBuffers(se)}function ot(F){return g!==F?(i.useProgram(F),g=F,!0):!1}let ae={[ja]:i.FUNC_ADD,[Hl]:i.FUNC_SUBTRACT,[Vl]:i.FUNC_REVERSE_SUBTRACT};ae[Wl]=i.MIN,ae[$r]=i.MAX;let me={[ql]:i.ZERO,[Gn]:i.ONE,[Xl]:i.SRC_COLOR,[rh]:i.SRC_ALPHA,[$l]:i.SRC_ALPHA_SATURATE,[Zl]:i.DST_COLOR,[Kl]:i.DST_ALPHA,[Jl]:i.ONE_MINUS_SRC_COLOR,[Ei]:i.ONE_MINUS_SRC_ALPHA,[Ql]:i.ONE_MINUS_DST_COLOR,[Yl]:i.ONE_MINUS_DST_ALPHA,[ed]:i.CONSTANT_COLOR,[td]:i.ONE_MINUS_CONSTANT_COLOR,[eo]:i.CONSTANT_ALPHA,[to]:i.ONE_MINUS_CONSTANT_ALPHA};function fe(F,Y,se,de,_e,we,Be,re,Ye,Fe){if(F===an){f===!0&&(ue(i.BLEND),f=!1);return}if(f===!1&&($(i.BLEND),f=!0),F!==Mn){if(F!==m||Fe!==T){if((M!==ja||y!==ja)&&(i.blendEquation(i.FUNC_ADD),M=ja,y=ja),Fe)switch(F){case Ai:i.blendFuncSeparate(i.ONE,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case nh:i.blendFunc(i.ONE,i.ONE);break;case ih:i.blendFuncSeparate(i.ZERO,i.ONE_MINUS_SRC_COLOR,i.ZERO,i.ONE);break;case sh:i.blendFuncSeparate(i.DST_COLOR,i.ONE_MINUS_SRC_ALPHA,i.ZERO,i.ONE);break;default:ze("WebGLState: Invalid blending: ",F);break}else switch(F){case Ai:i.blendFuncSeparate(i.SRC_ALPHA,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case nh:i.blendFuncSeparate(i.SRC_ALPHA,i.ONE,i.ONE,i.ONE);break;case ih:ze("WebGLState: SubtractiveBlending requires material.premultipliedAlpha = true");break;case sh:ze("WebGLState: MultiplyBlending requires material.premultipliedAlpha = true");break;default:ze("WebGLState: Invalid blending: ",F);break}w=null,x=null,_=null,v=null,S.set(0,0,0),R=0,m=F,T=Fe}return}_e=_e||Y,we=we||se,Be=Be||de,(Y!==M||_e!==y)&&(i.blendEquationSeparate(ae[Y],ae[_e]),M=Y,y=_e),(se!==w||de!==x||we!==_||Be!==v)&&(i.blendFuncSeparate(me[se],me[de],me[we],me[Be]),w=se,x=de,_=we,v=Be),(re.equals(S)===!1||Ye!==R)&&(i.blendColor(re.r,re.g,re.b,Ye),S.copy(re),R=Ye),m=F,T=!1}function Re(F,Y){F.side===jt?ue(i.CULL_FACE):$(i.CULL_FACE);let se=F.side===Wt;Y&&(se=!se),Me(se),F.blending===Ai&&F.transparent===!1?fe(an):fe(F.blending,F.blendEquation,F.blendSrc,F.blendDst,F.blendEquationAlpha,F.blendSrcAlpha,F.blendDstAlpha,F.blendColor,F.blendAlpha,F.premultipliedAlpha),r.setFunc(F.depthFunc),r.setTest(F.depthTest),r.setMask(F.depthWrite),s.setMask(F.colorWrite);let de=F.stencilWrite;o.setTest(de),de&&(o.setMask(F.stencilWriteMask),o.setFunc(F.stencilFunc,F.stencilRef,F.stencilFuncMask),o.setOp(F.stencilFail,F.stencilZFail,F.stencilZPass)),$e(F.polygonOffset,F.polygonOffsetFactor,F.polygonOffsetUnits),F.alphaToCoverage===!0?$(i.SAMPLE_ALPHA_TO_COVERAGE):ue(i.SAMPLE_ALPHA_TO_COVERAGE)}function Me(F){I!==F&&(F?i.frontFace(i.CW):i.frontFace(i.CCW),I=F)}function Xe(F){F!==Bl?($(i.CULL_FACE),F!==D&&(F===ah?i.cullFace(i.BACK):F===jl?i.cullFace(i.FRONT):i.cullFace(i.FRONT_AND_BACK))):ue(i.CULL_FACE),D=F}function De(F){F!==P&&(N&&i.lineWidth(F),P=F)}function $e(F,Y,se){F?($(i.POLYGON_OFFSET_FILL),(L!==Y||B!==se)&&(L=Y,B=se,r.getReversed()&&(Y=-Y,se=-se),i.polygonOffset(Y,se))):ue(i.POLYGON_OFFSET_FILL)}function nt(F){F?$(i.SCISSOR_TEST):ue(i.SCISSOR_TEST)}function lt(F){F===void 0&&(F=i.TEXTURE0+k-1),W!==F&&(i.activeTexture(F),W=F)}function O(F,Y,se){se===void 0&&(W===null?se=i.TEXTURE0+k-1:se=W);let de=te[se];de===void 0&&(de={type:void 0,texture:void 0},te[se]=de),(de.type!==F||de.texture!==Y)&&(W!==se&&(i.activeTexture(se),W=se),i.bindTexture(F,Y||le[F]),de.type=F,de.texture=Y)}function Et(){let F=te[W];F!==void 0&&F.type!==void 0&&(i.bindTexture(F.type,null),F.type=void 0,F.texture=void 0)}function et(){try{i.compressedTexImage2D(...arguments)}catch(F){ze("WebGLState:",F)}}function bt(){try{i.compressedTexImage3D(...arguments)}catch(F){ze("WebGLState:",F)}}function be(){try{i.texSubImage2D(...arguments)}catch(F){ze("WebGLState:",F)}}function St(){try{i.texSubImage3D(...arguments)}catch(F){ze("WebGLState:",F)}}function Oe(){try{i.compressedTexSubImage2D(...arguments)}catch(F){ze("WebGLState:",F)}}function Ve(){try{i.compressedTexSubImage3D(...arguments)}catch(F){ze("WebGLState:",F)}}function C(){try{i.texStorage2D(...arguments)}catch(F){ze("WebGLState:",F)}}function A(){try{i.texStorage3D(...arguments)}catch(F){ze("WebGLState:",F)}}function H(){try{i.texImage2D(...arguments)}catch(F){ze("WebGLState:",F)}}function ie(){try{i.texImage3D(...arguments)}catch(F){ze("WebGLState:",F)}}function ee(F){return p[F]!==void 0?p[F]:i.getParameter(F)}function pe(F,Y){p[F]!==Y&&(i.pixelStorei(F,Y),p[F]=Y)}function xe(F){X.equals(F)===!1&&(i.scissor(F.x,F.y,F.z,F.w),X.copy(F))}function Z(F){ne.equals(F)===!1&&(i.viewport(F.x,F.y,F.z,F.w),ne.copy(F))}function Q(F,Y){let se=h.get(Y);se===void 0&&(se=new WeakMap,h.set(Y,se));let de=se.get(F);de===void 0&&(de=i.getUniformBlockIndex(Y,F.name),i.uniformBlockBinding(Y,de,de),se.set(F,de))}function ge(F,Y,se){let _e=h.get(Y).get(F);c[_e]!==se&&(i.bindBufferBase(i.UNIFORM_BUFFER,_e,se),c[_e]=se)}function Ce(){i.disable(i.BLEND),i.disable(i.CULL_FACE),i.disable(i.DEPTH_TEST),i.disable(i.POLYGON_OFFSET_FILL),i.disable(i.SCISSOR_TEST),i.disable(i.STENCIL_TEST),i.disable(i.SAMPLE_ALPHA_TO_COVERAGE),i.blendEquation(i.FUNC_ADD),i.blendFunc(i.ONE,i.ZERO),i.blendFuncSeparate(i.ONE,i.ZERO,i.ONE,i.ZERO),i.blendColor(0,0,0,0),i.colorMask(!0,!0,!0,!0),i.clearColor(0,0,0,0),i.depthMask(!0),i.depthFunc(i.LESS),r.setReversed(!1),i.clearDepth(1),i.stencilMask(4294967295),i.stencilFunc(i.ALWAYS,0,4294967295),i.stencilOp(i.KEEP,i.KEEP,i.KEEP),i.clearStencil(0),i.cullFace(i.BACK),i.frontFace(i.CCW),i.polygonOffset(0,0),i.activeTexture(i.TEXTURE0),i.bindFramebuffer(i.FRAMEBUFFER,null),i.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),i.bindFramebuffer(i.READ_FRAMEBUFFER,null),i.useProgram(null),i.lineWidth(1),i.scissor(0,0,i.canvas.width,i.canvas.height),i.viewport(0,0,i.canvas.width,i.canvas.height),i.pixelStorei(i.PACK_ALIGNMENT,4),i.pixelStorei(i.UNPACK_ALIGNMENT,4),i.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,!1),i.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,!1),i.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,i.BROWSER_DEFAULT_WEBGL),i.pixelStorei(i.PACK_ROW_LENGTH,0),i.pixelStorei(i.PACK_SKIP_PIXELS,0),i.pixelStorei(i.PACK_SKIP_ROWS,0),i.pixelStorei(i.UNPACK_ROW_LENGTH,0),i.pixelStorei(i.UNPACK_IMAGE_HEIGHT,0),i.pixelStorei(i.UNPACK_SKIP_PIXELS,0),i.pixelStorei(i.UNPACK_SKIP_ROWS,0),i.pixelStorei(i.UNPACK_SKIP_IMAGES,0),d={},p={},W=null,te={},u={},c={},l=new WeakMap,b=[],g=null,f=!1,m=null,M=null,w=null,x=null,y=null,_=null,v=null,S=new Ge(0,0,0),R=0,T=!1,I=null,D=null,P=null,L=null,B=null,X.set(0,0,i.canvas.width,i.canvas.height),ne.set(0,0,i.canvas.width,i.canvas.height),s.reset(),r.reset(),o.reset()}return{buffers:{color:s,depth:r,stencil:o},enable:$,disable:ue,bindFramebuffer:Ue,getBoundFramebuffer:Ie,drawBuffers:Ke,useProgram:ot,setBlending:fe,setMaterial:Re,setFlipSided:Me,setCullFace:Xe,setLineWidth:De,setPolygonOffset:$e,setScissorTest:nt,activeTexture:lt,bindTexture:O,unbindTexture:Et,compressedTexImage2D:et,compressedTexImage3D:bt,texImage2D:H,texImage3D:ie,pixelStorei:pe,getParameter:ee,updateUBOMapping:Q,uniformBlockBinding:ge,texStorage2D:C,texStorage3D:A,texSubImage2D:be,texSubImage3D:St,compressedTexSubImage2D:Oe,compressedTexSubImage3D:Ve,scissor:xe,viewport:Z,reset:Ce}}function M0(i,e,t,a,n,s,r){let o=e.has("WEBGL_multisampled_render_to_texture")?e.get("WEBGL_multisampled_render_to_texture"):null,c=typeof navigator>"u"?!1:/OculusBrowser/g.test(navigator.userAgent),h=new oe,d=new WeakMap,p=new Set,u,l=new WeakMap,b=new Set,g=new FinalizationRegistry(C=>b.delete(C)),f=!1;try{f=typeof OffscreenCanvas<"u"&&new OffscreenCanvas(1,1).getContext("2d")!==null}catch{}function m(C,A){return f?new OffscreenCanvas(C,A):Ji("canvas")}function M(C,A,H){let ie=1,ee=Ve(C);if((ee.width>H||ee.height>H)&&(ie=H/Math.max(ee.width,ee.height)),ie<1)if(typeof HTMLImageElement<"u"&&C instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&C instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&C instanceof ImageBitmap||typeof VideoFrame<"u"&&C instanceof VideoFrame){let pe=Math.floor(ie*ee.width),xe=Math.floor(ie*ee.height);u===void 0&&(u=m(pe,xe));let Z=A?m(pe,xe):u;return Z.width=pe,Z.height=xe,Z.getContext("2d").drawImage(C,0,0,pe,xe),je("WebGLRenderer: Texture has been resized from ("+ee.width+"x"+ee.height+") to ("+pe+"x"+xe+")."),Z}else return"data"in C&&je("WebGLRenderer: Image in DataTexture is too big ("+ee.width+"x"+ee.height+")."),C;return C}function w(C){return C.type===ha&&(e.has("OES_texture_float_linear")===!1||e.has("EXT_color_buffer_float")===!1)?!1:C.generateMipmaps}function x(C){i.generateMipmap(C)}function y(C){return C.isWebGLCubeRenderTarget?i.TEXTURE_CUBE_MAP:C.isWebGL3DRenderTarget?i.TEXTURE_3D:C.isWebGLArrayRenderTarget||C.isCompressedArrayTexture?i.TEXTURE_2D_ARRAY:i.TEXTURE_2D}function _(C,A,H,ie,ee,pe=!1){if(C!==null){if(i[C]!==void 0)return i[C];je("WebGLRenderer: Attempt to use non-existing WebGL internal format '"+C+"'")}let xe;ie&&(xe=e.get("EXT_texture_norm16"),xe||je("WebGLRenderer: Unable to use normalized textures without EXT_texture_norm16 extension"));let Z=A;if(A===i.RED&&(H===i.FLOAT&&(Z=i.R32F),H===i.HALF_FLOAT&&(Z=i.R16F),H===i.UNSIGNED_BYTE&&(Z=i.R8),H===i.UNSIGNED_SHORT&&xe&&(Z=xe.R16_EXT),H===i.SHORT&&xe&&(Z=xe.R16_SNORM_EXT)),A===i.RED_INTEGER&&(H===i.UNSIGNED_BYTE&&(Z=i.R8UI),H===i.UNSIGNED_SHORT&&(Z=i.R16UI),H===i.UNSIGNED_INT&&(Z=i.R32UI),H===i.BYTE&&(Z=i.R8I),H===i.SHORT&&(Z=i.R16I),H===i.INT&&(Z=i.R32I)),A===i.RG&&(H===i.FLOAT&&(Z=i.RG32F),H===i.HALF_FLOAT&&(Z=i.RG16F),H===i.UNSIGNED_BYTE&&(Z=i.RG8),H===i.UNSIGNED_SHORT&&xe&&(Z=xe.RG16_EXT),H===i.SHORT&&xe&&(Z=xe.RG16_SNORM_EXT)),A===i.RG_INTEGER&&(H===i.UNSIGNED_BYTE&&(Z=i.RG8UI),H===i.UNSIGNED_SHORT&&(Z=i.RG16UI),H===i.UNSIGNED_INT&&(Z=i.RG32UI),H===i.BYTE&&(Z=i.RG8I),H===i.SHORT&&(Z=i.RG16I),H===i.INT&&(Z=i.RG32I)),A===i.RGB_INTEGER&&(H===i.UNSIGNED_BYTE&&(Z=i.RGB8UI),H===i.UNSIGNED_SHORT&&(Z=i.RGB16UI),H===i.UNSIGNED_INT&&(Z=i.RGB32UI),H===i.BYTE&&(Z=i.RGB8I),H===i.SHORT&&(Z=i.RGB16I),H===i.INT&&(Z=i.RGB32I)),A===i.RGBA_INTEGER&&(H===i.UNSIGNED_BYTE&&(Z=i.RGBA8UI),H===i.UNSIGNED_SHORT&&(Z=i.RGBA16UI),H===i.UNSIGNED_INT&&(Z=i.RGBA32UI),H===i.BYTE&&(Z=i.RGBA8I),H===i.SHORT&&(Z=i.RGBA16I),H===i.INT&&(Z=i.RGBA32I)),A===i.RGB&&(H===i.UNSIGNED_SHORT&&xe&&(Z=xe.RGB16_EXT),H===i.SHORT&&xe&&(Z=xe.RGB16_SNORM_EXT),H===i.UNSIGNED_INT_5_9_9_9_REV&&(Z=i.RGB9_E5),H===i.UNSIGNED_INT_10F_11F_11F_REV&&(Z=i.R11F_G11F_B10F)),A===i.RGBA){let Q=pe?Xi:st.getTransfer(ee);H===i.FLOAT&&(Z=i.RGBA32F),H===i.HALF_FLOAT&&(Z=i.RGBA16F),H===i.UNSIGNED_BYTE&&(Z=Q===ut?i.SRGB8_ALPHA8:i.RGBA8),H===i.UNSIGNED_SHORT&&xe&&(Z=xe.RGBA16_EXT),H===i.SHORT&&xe&&(Z=xe.RGBA16_SNORM_EXT),H===i.UNSIGNED_SHORT_4_4_4_4&&(Z=i.RGBA4),H===i.UNSIGNED_SHORT_5_5_5_1&&(Z=i.RGB5_A1)}return(Z===i.R16F||Z===i.R32F||Z===i.RG16F||Z===i.RG32F||Z===i.RGBA16F||Z===i.RGBA32F)&&e.get("EXT_color_buffer_float"),Z}function v(C,A){let H;return C?A===null||A===ca||A===Hn?H=i.DEPTH24_STENCIL8:A===ha?H=i.DEPTH32F_STENCIL8:A===Ti&&(H=i.DEPTH24_STENCIL8,je("DepthTexture: 16 bit depth attachment is not supported with stencil. Using 24-bit attachment.")):A===null||A===ca||A===Hn?H=i.DEPTH_COMPONENT24:A===ha?H=i.DEPTH_COMPONENT32F:A===Ti&&(H=i.DEPTH_COMPONENT16),H}function S(C,A){return w(C)===!0||C.isFramebufferTexture&&C.minFilter!==gt&&C.minFilter!==_t?Math.log2(Math.max(A.width,A.height))+1:C.mipmaps.length>0?C.mipmaps.length:C.isCompressedTexture&&Array.isArray(C.image)?A.mipmaps.length:1}function R(C){let A=new WeakRef(C);a.get(C).__ref=A,b.add(A),g.register(C,A,A)}function T(C){let A=a.get(C).__ref;A!==void 0&&(b.delete(A),g.unregister(A))}function I(C){P(C.target)}function D(C){L(C.target)}function P(C){C.removeEventListener("dispose",I),T(C),k(C),C.isVideoTexture&&d.delete(C),C.isHTMLTexture&&p.delete(C)}function L(C){C.removeEventListener("dispose",D),T(C),G(C)}function B(){for(let C of b){let A=C.deref();A!==void 0&&(A.isRenderTarget===!0?L(A):P(A))}b.clear(),p.clear()}function k(C){let A=a.get(C);if(A.__webglInit===void 0)return;let H=C.source,ie=l.get(H);if(ie){let ee=ie[A.__cacheKey];ee.usedTimes--,ee.usedTimes===0&&N(C),Object.keys(ie).length===0&&l.delete(H)}a.remove(C)}function N(C){let A=a.get(C);i.deleteTexture(A.__webglTexture);let H=C.source,ie=l.get(H);delete ie[A.__cacheKey],r.memory.textures--}function G(C){let A=a.get(C);A.__depthDisposeCallback&&A.__depthDisposeCallback();let H=C.depthTexture;if(H&&H.renderTarget===C&&P(H),C.isWebGLCubeRenderTarget)for(let ee=0;ee<6;ee++){if(Array.isArray(A.__webglFramebuffer[ee]))for(let pe=0;pe<A.__webglFramebuffer[ee].length;pe++)i.deleteFramebuffer(A.__webglFramebuffer[ee][pe]);else i.deleteFramebuffer(A.__webglFramebuffer[ee]);A.__webglDepthbuffer&&i.deleteRenderbuffer(A.__webglDepthbuffer[ee])}else{if(Array.isArray(A.__webglFramebuffer))for(let ee=0;ee<A.__webglFramebuffer.length;ee++)i.deleteFramebuffer(A.__webglFramebuffer[ee]);else i.deleteFramebuffer(A.__webglFramebuffer);if(A.__webglDepthbuffer&&i.deleteRenderbuffer(A.__webglDepthbuffer),A.__webglMultisampledFramebuffer&&i.deleteFramebuffer(A.__webglMultisampledFramebuffer),A.__webglColorRenderbuffer)for(let ee=0;ee<A.__webglColorRenderbuffer.length;ee++)A.__webglColorRenderbuffer[ee]&&i.deleteRenderbuffer(A.__webglColorRenderbuffer[ee]);A.__webglDepthRenderbuffer&&i.deleteRenderbuffer(A.__webglDepthRenderbuffer)}let ie=C.textures;for(let ee=0,pe=ie.length;ee<pe;ee++){let xe=a.get(ie[ee]);xe.__webglTexture&&(i.deleteTexture(xe.__webglTexture),r.memory.textures--),a.remove(ie[ee])}a.remove(C)}let j=0;function W(){j=0}function te(){return j}function ce(C){j=C}function he(){let C=j;return C>=n.maxTextures&&je("WebGLTextures: Trying to use "+(C+1)+" texture units while this GPU supports only "+n.maxTextures),j+=1,C}function X(C){let A=[];return A.push(C.wrapS),A.push(C.wrapT),A.push(C.wrapR||0),A.push(C.magFilter),A.push(C.minFilter),A.push(C.anisotropy),A.push(C.internalFormat),A.push(C.format),A.push(C.type),A.push(C.generateMipmaps),A.push(C.mipmapsAutoUpdate),A.push(C.premultiplyAlpha),A.push(C.flipY),A.push(C.unpackAlignment),A.push(C.colorSpace),A.join()}function ne(C,A){let H=a.get(C);if(C.isVideoTexture&&St(C),C.isRenderTargetTexture===!1&&C.isExternalTexture!==!0&&C.version>0&&H.__version!==C.version){let ie=C.image;if(ie===null)je("WebGLRenderer: Texture marked for update but no image data found.");else if(ie.complete===!1)je("WebGLRenderer: Texture marked for update but image is incomplete");else{fe(H,C,A);return}}else C.isExternalTexture&&(H.__webglTexture=C.sourceTexture?C.sourceTexture:null);t.bindTexture(i.TEXTURE_2D,H.__webglTexture,i.TEXTURE0+A)}function K(C,A){let H=a.get(C);if(C.isRenderTargetTexture===!1&&C.version>0&&H.__version!==C.version){fe(H,C,A);return}else C.isExternalTexture&&(H.__webglTexture=C.sourceTexture?C.sourceTexture:null);t.bindTexture(i.TEXTURE_2D_ARRAY,H.__webglTexture,i.TEXTURE0+A)}function le(C,A){let H=a.get(C);if(C.isRenderTargetTexture===!1&&C.version>0&&H.__version!==C.version){fe(H,C,A);return}t.bindTexture(i.TEXTURE_3D,H.__webglTexture,i.TEXTURE0+A)}function $(C,A){let H=a.get(C);if(C.version>0&&H.__version!==C.version){Re(H,C,A);return}t.bindTexture(i.TEXTURE_CUBE_MAP,H.__webglTexture,i.TEXTURE0+A)}let ue={[fi]:i.REPEAT,[Da]:i.CLAMP_TO_EDGE,[ui]:i.MIRRORED_REPEAT},Ue={[gt]:i.NEAREST,[ao]:i.NEAREST_MIPMAP_NEAREST,[mh]:i.NEAREST_MIPMAP_LINEAR,[_t]:i.LINEAR,[id]:i.LINEAR_MIPMAP_NEAREST,[ka]:i.LINEAR_MIPMAP_LINEAR},Ie={[cd]:i.NEVER,[Sh]:i.ALWAYS,[hd]:i.LESS,[As]:i.LEQUAL,[ld]:i.EQUAL,[wh]:i.GEQUAL,[dd]:i.GREATER,[fd]:i.NOTEQUAL};function Ke(C,A){let H=A.magFilter,ie=A.minFilter;if(A.type===ha&&A.format!==La&&A.format!==Ga&&e.has("OES_texture_float_linear")===!1&&((H!==gt||ie!==gt&&ie!==ao)&&ma("WebGLRenderer: Unable to use linear filtering with floating point textures. OES_texture_float_linear not supported on this device. Falling back to nearest filtering."),H=gt,ie=ie!==gt&&ie!==_t&&A.mipmaps.length>0?ao:gt),i.texParameteri(C,i.TEXTURE_WRAP_S,ue[A.wrapS]),i.texParameteri(C,i.TEXTURE_WRAP_T,ue[A.wrapT]),(C===i.TEXTURE_3D||C===i.TEXTURE_2D_ARRAY)&&i.texParameteri(C,i.TEXTURE_WRAP_R,ue[A.wrapR]),i.texParameteri(C,i.TEXTURE_MAG_FILTER,Ue[H]),i.texParameteri(C,i.TEXTURE_MIN_FILTER,Ue[ie]),A.compareFunction&&(i.texParameteri(C,i.TEXTURE_COMPARE_MODE,i.COMPARE_REF_TO_TEXTURE),i.texParameteri(C,i.TEXTURE_COMPARE_FUNC,Ie[A.compareFunction])),e.has("EXT_texture_filter_anisotropic")===!0){if(A.magFilter===gt||A.minFilter!==mh&&A.minFilter!==ka||A.type===ha&&e.has("OES_texture_float_linear")===!1)return;if(A.anisotropy>1||a.get(A).__currentAnisotropy){let ee=e.get("EXT_texture_filter_anisotropic");i.texParameterf(C,ee.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(A.anisotropy,n.getMaxAnisotropy())),a.get(A).__currentAnisotropy=A.anisotropy}}}function ot(C,A){let H=!1;C.__webglInit===void 0&&(C.__webglInit=!0,A.addEventListener("dispose",I),R(A));let ie=A.source,ee=l.get(ie);ee===void 0&&(ee={},l.set(ie,ee));let pe=X(A);if(pe!==C.__cacheKey){ee[pe]===void 0&&(ee[pe]={texture:i.createTexture(),usedTimes:0},r.memory.textures++,H=!0),ee[pe].usedTimes++;let xe=ee[C.__cacheKey];xe!==void 0&&(ee[C.__cacheKey].usedTimes--,xe.usedTimes===0&&N(A)),C.__cacheKey=pe,C.__webglTexture=ee[pe].texture}return H}function ae(C,A,H){return Math.floor(Math.floor(C/H)/A)}function me(C,A,H,ie){let pe=C.updateRanges;if(pe.length===0)t.texSubImage2D(i.TEXTURE_2D,0,0,0,A.width,A.height,H,ie,A.data);else{pe.sort((Ce,F)=>Ce.start-F.start);let xe=0;for(let Ce=1;Ce<pe.length;Ce++){let F=pe[xe],Y=pe[Ce],se=F.start+F.count,de=ae(Y.start,A.width,4),_e=ae(F.start,A.width,4);Y.start<=se+1&&de===_e&&ae(Y.start+Y.count-1,A.width,4)===de?F.count=Math.max(F.count,Y.start+Y.count-F.start):(++xe,pe[xe]=Y)}pe.length=xe+1;let Z=t.getParameter(i.UNPACK_ROW_LENGTH),Q=t.getParameter(i.UNPACK_SKIP_PIXELS),ge=t.getParameter(i.UNPACK_SKIP_ROWS);t.pixelStorei(i.UNPACK_ROW_LENGTH,A.width);for(let Ce=0,F=pe.length;Ce<F;Ce++){let Y=pe[Ce],se=Math.floor(Y.start/4),de=Math.ceil(Y.count/4),_e=se%A.width,we=Math.floor(se/A.width),Be=de,re=1;t.pixelStorei(i.UNPACK_SKIP_PIXELS,_e),t.pixelStorei(i.UNPACK_SKIP_ROWS,we),t.texSubImage2D(i.TEXTURE_2D,0,_e,we,Be,re,H,ie,A.data)}C.clearUpdateRanges(),t.pixelStorei(i.UNPACK_ROW_LENGTH,Z),t.pixelStorei(i.UNPACK_SKIP_PIXELS,Q),t.pixelStorei(i.UNPACK_SKIP_ROWS,ge)}}function fe(C,A,H){let ie=i.TEXTURE_2D;(A.isDataArrayTexture||A.isCompressedArrayTexture)&&(ie=i.TEXTURE_2D_ARRAY),A.isData3DTexture&&(ie=i.TEXTURE_3D);let ee=ot(C,A),pe=A.source;t.bindTexture(ie,C.__webglTexture,i.TEXTURE0+H);let xe=a.get(pe);if(pe.version!==xe.__version||ee===!0){if(t.activeTexture(i.TEXTURE0+H),(typeof ImageBitmap<"u"&&A.image instanceof ImageBitmap)===!1){let re=st.getPrimaries(st.workingColorSpace),Ye=A.colorSpace===fa?null:st.getPrimaries(A.colorSpace),Fe=A.colorSpace===fa||re===Ye?i.NONE:i.BROWSER_DEFAULT_WEBGL;t.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,A.flipY),t.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,A.premultiplyAlpha),t.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,Fe)}t.pixelStorei(i.UNPACK_ALIGNMENT,A.unpackAlignment);let Q=M(A.image,!1,n.maxTextureSize);Q=Oe(A,Q);let ge=s.convert(A.format,A.colorSpace),Ce=s.convert(A.type),F=_(A.internalFormat,ge,Ce,A.normalized,A.colorSpace,A.isVideoTexture);Ke(ie,A);let Y,se=A.mipmaps,de=A.isVideoTexture!==!0,_e=xe.__version===void 0||ee===!0,we=pe.dataReady,Be=S(A,Q);if(A.isDepthTexture)F=v(A.format===Ga,A.type),_e&&(de?t.texStorage2D(i.TEXTURE_2D,1,F,Q.width,Q.height):t.texImage2D(i.TEXTURE_2D,0,F,Q.width,Q.height,0,ge,Ce,null));else if(A.isDataTexture)if(se.length>0){de&&_e&&t.texStorage2D(i.TEXTURE_2D,Be,F,se[0].width,se[0].height);for(let re=0,Ye=se.length;re<Ye;re++)Y=se[re],de?we&&t.texSubImage2D(i.TEXTURE_2D,re,0,0,Y.width,Y.height,ge,Ce,Y.data):t.texImage2D(i.TEXTURE_2D,re,F,Y.width,Y.height,0,ge,Ce,Y.data);A.generateMipmaps=!1}else de?(_e&&t.texStorage2D(i.TEXTURE_2D,Be,F,Q.width,Q.height),we&&me(A,Q,ge,Ce)):t.texImage2D(i.TEXTURE_2D,0,F,Q.width,Q.height,0,ge,Ce,Q.data);else if(A.isCompressedTexture)if(A.isCompressedArrayTexture){de&&_e&&t.texStorage3D(i.TEXTURE_2D_ARRAY,Be,F,se[0].width,se[0].height,Q.depth);for(let re=0,Ye=se.length;re<Ye;re++)if(Y=se[re],A.format!==da)if(ge!==null)if(de){if(we)if(A.layerUpdates.size>0){let Fe=kh(Y.width,Y.height,A.format,A.type);for(let Se of A.layerUpdates){let Ze=Y.data.subarray(Se*Fe/Y.data.BYTES_PER_ELEMENT,(Se+1)*Fe/Y.data.BYTES_PER_ELEMENT);t.compressedTexSubImage3D(i.TEXTURE_2D_ARRAY,re,0,0,Se,Y.width,Y.height,1,ge,Ze)}}else t.compressedTexSubImage3D(i.TEXTURE_2D_ARRAY,re,0,0,0,Y.width,Y.height,Q.depth,ge,Y.data)}else t.compressedTexImage3D(i.TEXTURE_2D_ARRAY,re,F,Y.width,Y.height,Q.depth,0,Y.data,0,0);else je("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()");else de?we&&t.texSubImage3D(i.TEXTURE_2D_ARRAY,re,0,0,0,Y.width,Y.height,Q.depth,ge,Ce,Y.data):t.texImage3D(i.TEXTURE_2D_ARRAY,re,F,Y.width,Y.height,Q.depth,0,ge,Ce,Y.data);A.layerUpdates.size>0&&A.clearLayerUpdates()}else{de&&_e&&t.texStorage2D(i.TEXTURE_2D,Be,F,se[0].width,se[0].height);for(let re=0,Ye=se.length;re<Ye;re++)Y=se[re],A.format!==da?ge!==null?de?we&&t.compressedTexSubImage2D(i.TEXTURE_2D,re,0,0,Y.width,Y.height,ge,Y.data):t.compressedTexImage2D(i.TEXTURE_2D,re,F,Y.width,Y.height,0,Y.data):je("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()"):de?we&&t.texSubImage2D(i.TEXTURE_2D,re,0,0,Y.width,Y.height,ge,Ce,Y.data):t.texImage2D(i.TEXTURE_2D,re,F,Y.width,Y.height,0,ge,Ce,Y.data)}else if(A.isDataArrayTexture)if(de){if(_e&&t.texStorage3D(i.TEXTURE_2D_ARRAY,Be,F,Q.width,Q.height,Q.depth),we)if(A.layerUpdates.size>0){let re=kh(Q.width,Q.height,A.format,A.type);for(let Ye of A.layerUpdates){let Fe=Q.data.subarray(Ye*re/Q.data.BYTES_PER_ELEMENT,(Ye+1)*re/Q.data.BYTES_PER_ELEMENT);t.texSubImage3D(i.TEXTURE_2D_ARRAY,0,0,0,Ye,Q.width,Q.height,1,ge,Ce,Fe)}A.clearLayerUpdates()}else t.texSubImage3D(i.TEXTURE_2D_ARRAY,0,0,0,0,Q.width,Q.height,Q.depth,ge,Ce,Q.data)}else t.texImage3D(i.TEXTURE_2D_ARRAY,0,F,Q.width,Q.height,Q.depth,0,ge,Ce,Q.data);else if(A.isData3DTexture)de?(_e&&t.texStorage3D(i.TEXTURE_3D,Be,F,Q.width,Q.height,Q.depth),we&&t.texSubImage3D(i.TEXTURE_3D,0,0,0,0,Q.width,Q.height,Q.depth,ge,Ce,Q.data)):t.texImage3D(i.TEXTURE_3D,0,F,Q.width,Q.height,Q.depth,0,ge,Ce,Q.data);else if(A.isFramebufferTexture){if(_e)if(de)t.texStorage2D(i.TEXTURE_2D,Be,F,Q.width,Q.height);else{let re=Q.width,Ye=Q.height;for(let Fe=0;Fe<Be;Fe++)t.texImage2D(i.TEXTURE_2D,Fe,F,re,Ye,0,ge,Ce,null),re>>=1,Ye>>=1}}else if(A.isHTMLTexture){if(typeof i.texElementSubImage2D=="function"){let re=i.canvas;if(re.getAttribute("content")!=="drawable"&&re.setAttribute("content","drawable"),Q.hasAttribute("drawable")||Q.setAttribute("drawable",""),Q.parentNode!==re){re.appendChild(Q),p.add(A),re.onpaint=Ze=>{let Tt=Ze.changedElements;for(let Ma of p)Tt.includes(Ma.image)&&(Ma.needsUpdate=!0)},re.requestPaint();return}let Ye;try{Ye=re.getElementImageDefaultSize(Q)}catch(Ze){if(Ze.name!=="InvalidStateError")throw Ze;re.requestPaint();return}let Fe=Math.ceil(Ye.width),Se=Math.ceil(Ye.height);if(Fe===0||Se===0)return;(_e||C.__width!==Fe||C.__height!==Se)&&(t.texImage2D(i.TEXTURE_2D,0,i.RGBA8,Fe,Se,0,i.RGBA,i.UNSIGNED_BYTE,null),C.__width=Fe,C.__height=Se),i.texElementSubImage2D(i.TEXTURE_2D,0,0,0,Q,{width:Fe,height:Se}),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_MIN_FILTER,i.LINEAR),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_WRAP_S,i.CLAMP_TO_EDGE),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_WRAP_T,i.CLAMP_TO_EDGE)}}else if(se.length>0){if(de&&_e){let re=Ve(se[0]);t.texStorage2D(i.TEXTURE_2D,Be,F,re.width,re.height)}for(let re=0,Ye=se.length;re<Ye;re++)Y=se[re],de?we&&t.texSubImage2D(i.TEXTURE_2D,re,0,0,ge,Ce,Y):t.texImage2D(i.TEXTURE_2D,re,F,ge,Ce,Y);A.generateMipmaps=!1}else if(de){if(_e){let re=Ve(Q);t.texStorage2D(i.TEXTURE_2D,Be,F,re.width,re.height)}we&&t.texSubImage2D(i.TEXTURE_2D,0,0,0,ge,Ce,Q)}else t.texImage2D(i.TEXTURE_2D,0,F,ge,Ce,Q);w(A)&&A.mipmapsAutoUpdate===!0&&x(ie),xe.__version=pe.version,A.onUpdate&&A.onUpdate(A)}C.__version=A.version}function Re(C,A,H){if(A.image.length!==6)return;let ie=ot(C,A),ee=A.source;t.bindTexture(i.TEXTURE_CUBE_MAP,C.__webglTexture,i.TEXTURE0+H);let pe=a.get(ee);if(ee.version!==pe.__version||ie===!0){t.activeTexture(i.TEXTURE0+H);let xe=st.getPrimaries(st.workingColorSpace),Z=A.colorSpace===fa?null:st.getPrimaries(A.colorSpace),Q=A.colorSpace===fa||xe===Z?i.NONE:i.BROWSER_DEFAULT_WEBGL;t.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,A.flipY),t.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,A.premultiplyAlpha),t.pixelStorei(i.UNPACK_ALIGNMENT,A.unpackAlignment),t.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,Q);let ge=A.isCompressedTexture||A.image[0].isCompressedTexture,Ce=A.image[0]&&A.image[0].isDataTexture,F=[];for(let Se=0;Se<6;Se++)!ge&&!Ce?F[Se]=M(A.image[Se],!0,n.maxCubemapSize):F[Se]=Ce?A.image[Se].image:A.image[Se],F[Se]=Oe(A,F[Se]);let Y=F[0],se=s.convert(A.format,A.colorSpace),de=s.convert(A.type),_e=_(A.internalFormat,se,de,A.normalized,A.colorSpace),we=A.isVideoTexture!==!0,Be=pe.__version===void 0||ie===!0,re=ee.dataReady,Ye=S(A,Y);Ke(i.TEXTURE_CUBE_MAP,A);let Fe;if(A.isDepthTexture){if(_e=v(A.format===Ga,A.type),Be)if(we)t.texStorage2D(i.TEXTURE_CUBE_MAP,1,_e,Y.width,Y.height);else for(let Se=0;Se<6;Se++)t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Se,0,_e,Y.width,Y.height,0,se,de,null)}else if(ge){we&&Be&&t.texStorage2D(i.TEXTURE_CUBE_MAP,Ye,_e,Y.width,Y.height);for(let Se=0;Se<6;Se++){Fe=F[Se].mipmaps;for(let Ze=0;Ze<Fe.length;Ze++){let Tt=Fe[Ze];A.format!==da?se!==null?we?re&&t.compressedTexSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Se,Ze,0,0,Tt.width,Tt.height,se,Tt.data):t.compressedTexImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Se,Ze,_e,Tt.width,Tt.height,0,Tt.data):je("WebGLRenderer: Attempt to load unsupported compressed texture format in .setTextureCube()"):we?re&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Se,Ze,0,0,Tt.width,Tt.height,se,de,Tt.data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Se,Ze,_e,Tt.width,Tt.height,0,se,de,Tt.data)}}}else{if(Fe=A.mipmaps,we&&Be){Fe.length>0&&Ye++;let Se=Ve(F[0]);t.texStorage2D(i.TEXTURE_CUBE_MAP,Ye,_e,Se.width,Se.height)}for(let Se=0;Se<6;Se++)if(Ce){we?re&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Se,0,0,0,F[Se].width,F[Se].height,se,de,F[Se].data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Se,0,_e,F[Se].width,F[Se].height,0,se,de,F[Se].data);for(let Ze=0;Ze<Fe.length;Ze++){let Ma=Fe[Ze].image[Se].image;we?re&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Se,Ze+1,0,0,Ma.width,Ma.height,se,de,Ma.data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Se,Ze+1,_e,Ma.width,Ma.height,0,se,de,Ma.data)}}else{we?re&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Se,0,0,0,se,de,F[Se]):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Se,0,_e,se,de,F[Se]);for(let Ze=0;Ze<Fe.length;Ze++){let Tt=Fe[Ze];we?re&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Se,Ze+1,0,0,se,de,Tt.image[Se]):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Se,Ze+1,_e,se,de,Tt.image[Se])}}}w(A)&&A.mipmapsAutoUpdate===!0&&x(i.TEXTURE_CUBE_MAP),pe.__version=ee.version,A.onUpdate&&A.onUpdate(A)}C.__version=A.version}function Me(C,A,H,ie,ee,pe){let xe=s.convert(H.format,H.colorSpace),Z=s.convert(H.type),Q=_(H.internalFormat,xe,Z,H.normalized,H.colorSpace),ge=a.get(A),Ce=a.get(H);if(Ce.__renderTarget=A,!ge.__hasExternalTextures){let F=Math.max(1,A.width>>pe),Y=Math.max(1,A.height>>pe);ee===i.TEXTURE_3D||ee===i.TEXTURE_2D_ARRAY?t.texImage3D(ee,pe,Q,F,Y,A.depth,0,xe,Z,null):t.texImage2D(ee,pe,Q,F,Y,0,xe,Z,null)}t.bindFramebuffer(i.FRAMEBUFFER,C),be(A)?o.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,ie,ee,Ce.__webglTexture,0,bt(A)):(ee===i.TEXTURE_2D||ee>=i.TEXTURE_CUBE_MAP_POSITIVE_X&&ee<=i.TEXTURE_CUBE_MAP_NEGATIVE_Z)&&i.framebufferTexture2D(i.FRAMEBUFFER,ie,ee,Ce.__webglTexture,pe),t.bindFramebuffer(i.FRAMEBUFFER,null)}function Xe(C,A,H){if(i.bindRenderbuffer(i.RENDERBUFFER,C),A.depthBuffer){let ie=A.depthTexture,ee=ie&&ie.isDepthTexture?ie.type:null,pe=v(A.stencilBuffer,ee),xe=A.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;be(A)?o.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,bt(A),pe,A.width,A.height):H?i.renderbufferStorageMultisample(i.RENDERBUFFER,bt(A),pe,A.width,A.height):i.renderbufferStorage(i.RENDERBUFFER,pe,A.width,A.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,xe,i.RENDERBUFFER,C)}else{let ie=A.textures;for(let ee=0;ee<ie.length;ee++){let pe=ie[ee],xe=s.convert(pe.format,pe.colorSpace),Z=s.convert(pe.type),Q=_(pe.internalFormat,xe,Z,pe.normalized,pe.colorSpace);be(A)?o.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,bt(A),Q,A.width,A.height):H?i.renderbufferStorageMultisample(i.RENDERBUFFER,bt(A),Q,A.width,A.height):i.renderbufferStorage(i.RENDERBUFFER,Q,A.width,A.height)}}i.bindRenderbuffer(i.RENDERBUFFER,null)}function De(C,A,H){let ie=A.isWebGLCubeRenderTarget===!0;if(t.bindFramebuffer(i.FRAMEBUFFER,C),!(A.depthTexture&&A.depthTexture.isDepthTexture))throw new Error("THREE.WebGLTextures: renderTarget.depthTexture must be an instance of THREE.DepthTexture.");let ee=a.get(A.depthTexture);ee.__renderTarget=A;let pe=ie?A.depthTexture.image[0]:A.depthTexture.image;(!ee.__webglTexture||pe.width!==A.width||pe.height!==A.height)&&(pe.width=A.width,pe.height=A.height,A.depthTexture.needsUpdate=!0),ie?$(A.depthTexture,0):ne(A.depthTexture,0);let xe=ee.__webglTexture,Z=bt(A),Q=ie?i.TEXTURE_CUBE_MAP_POSITIVE_X+H:i.TEXTURE_2D,ge=A.depthTexture.format===Ga?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;if(A.depthTexture.format===La)be(A)?o.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,ge,Q,xe,0,Z):i.framebufferTexture2D(i.FRAMEBUFFER,ge,Q,xe,0);else if(A.depthTexture.format===Ga)be(A)?o.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,ge,Q,xe,0,Z):i.framebufferTexture2D(i.FRAMEBUFFER,ge,Q,xe,0);else throw new Error("THREE.WebGLTextures: Unknown depthTexture format.")}function $e(C){let A=a.get(C),H=C.isWebGLCubeRenderTarget===!0;if(A.__boundDepthTexture!==C.depthTexture){let ie=C.depthTexture;if(A.__depthDisposeCallback&&A.__depthDisposeCallback(),ie){let ee=()=>{delete A.__boundDepthTexture,delete A.__depthDisposeCallback,ie.removeEventListener("dispose",ee)};ie.addEventListener("dispose",ee),A.__depthDisposeCallback=ee}A.__boundDepthTexture=ie}if(C.depthTexture&&!A.__autoAllocateDepthBuffer)if(H)for(let ie=0;ie<6;ie++)De(A.__webglFramebuffer[ie],C,ie);else C.texture.mipmaps.length>0?De(A.__webglFramebuffer[0],C,0):De(A.__webglFramebuffer,C,0);else if(H){A.__webglDepthbuffer=[];for(let ie=0;ie<6;ie++)if(t.bindFramebuffer(i.FRAMEBUFFER,A.__webglFramebuffer[ie]),A.__webglDepthbuffer[ie]===void 0)A.__webglDepthbuffer[ie]=i.createRenderbuffer(),Xe(A.__webglDepthbuffer[ie],C,!1);else{let ee=C.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,pe=A.__webglDepthbuffer[ie];i.bindRenderbuffer(i.RENDERBUFFER,pe),i.framebufferRenderbuffer(i.FRAMEBUFFER,ee,i.RENDERBUFFER,pe)}}else if(C.texture.mipmaps.length>0?t.bindFramebuffer(i.FRAMEBUFFER,A.__webglFramebuffer[0]):t.bindFramebuffer(i.FRAMEBUFFER,A.__webglFramebuffer),A.__webglDepthbuffer===void 0)A.__webglDepthbuffer=i.createRenderbuffer(),Xe(A.__webglDepthbuffer,C,!1);else{let ee=C.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,pe=A.__webglDepthbuffer;i.bindRenderbuffer(i.RENDERBUFFER,pe),i.framebufferRenderbuffer(i.FRAMEBUFFER,ee,i.RENDERBUFFER,pe)}t.bindFramebuffer(i.FRAMEBUFFER,null)}function nt(C,A,H){let ie=a.get(C);A!==void 0&&Me(ie.__webglFramebuffer,C,C.texture,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,0),H!==void 0&&$e(C)}function lt(C){let A=C.texture,H=a.get(C),ie=a.get(A);C.addEventListener("dispose",D),R(C);let ee=C.textures,pe=C.isWebGLCubeRenderTarget===!0,xe=ee.length>1;if(xe||(ie.__webglTexture===void 0&&(ie.__webglTexture=i.createTexture()),ie.__version=A.version,r.memory.textures++),pe){H.__webglFramebuffer=[];for(let Z=0;Z<6;Z++)if(A.mipmaps.length>0){H.__webglFramebuffer[Z]=[];for(let Q=0;Q<A.mipmaps.length;Q++)H.__webglFramebuffer[Z][Q]=i.createFramebuffer()}else H.__webglFramebuffer[Z]=i.createFramebuffer()}else{if(A.mipmaps.length>0){H.__webglFramebuffer=[];for(let Z=0;Z<A.mipmaps.length;Z++)H.__webglFramebuffer[Z]=i.createFramebuffer()}else H.__webglFramebuffer=i.createFramebuffer();if(xe)for(let Z=0,Q=ee.length;Z<Q;Z++){let ge=a.get(ee[Z]);ge.__webglTexture===void 0&&(ge.__webglTexture=i.createTexture(),r.memory.textures++)}if(C.samples>0&&be(C)===!1){H.__webglMultisampledFramebuffer=i.createFramebuffer(),H.__webglColorRenderbuffer=[],t.bindFramebuffer(i.FRAMEBUFFER,H.__webglMultisampledFramebuffer);for(let Z=0;Z<ee.length;Z++){let Q=ee[Z];H.__webglColorRenderbuffer[Z]=i.createRenderbuffer(),i.bindRenderbuffer(i.RENDERBUFFER,H.__webglColorRenderbuffer[Z]);let ge=s.convert(Q.format,Q.colorSpace),Ce=s.convert(Q.type),F=_(Q.internalFormat,ge,Ce,Q.normalized,Q.colorSpace,C.isXRRenderTarget===!0),Y=bt(C);i.renderbufferStorageMultisample(i.RENDERBUFFER,Y,F,C.width,C.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+Z,i.RENDERBUFFER,H.__webglColorRenderbuffer[Z])}i.bindRenderbuffer(i.RENDERBUFFER,null),C.depthBuffer&&(H.__webglDepthRenderbuffer=i.createRenderbuffer(),Xe(H.__webglDepthRenderbuffer,C,!0)),t.bindFramebuffer(i.FRAMEBUFFER,null)}}if(pe){t.bindTexture(i.TEXTURE_CUBE_MAP,ie.__webglTexture),Ke(i.TEXTURE_CUBE_MAP,A);for(let Z=0;Z<6;Z++)if(A.mipmaps.length>0)for(let Q=0;Q<A.mipmaps.length;Q++)Me(H.__webglFramebuffer[Z][Q],C,A,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+Z,Q);else Me(H.__webglFramebuffer[Z],C,A,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+Z,0);w(A)?x(i.TEXTURE_CUBE_MAP):A.mipmaps.length>0&&i.texParameteri(i.TEXTURE_CUBE_MAP,i.TEXTURE_MAX_LEVEL,A.mipmaps.length-1),t.unbindTexture()}else if(xe){for(let Z=0,Q=ee.length;Z<Q;Z++){let ge=ee[Z],Ce=a.get(ge),F=i.TEXTURE_2D;(C.isWebGL3DRenderTarget||C.isWebGLArrayRenderTarget)&&(F=C.isWebGL3DRenderTarget?i.TEXTURE_3D:i.TEXTURE_2D_ARRAY),t.bindTexture(F,Ce.__webglTexture),Ke(F,ge),Me(H.__webglFramebuffer,C,ge,i.COLOR_ATTACHMENT0+Z,F,0),w(ge)&&x(F)}t.unbindTexture()}else{let Z=i.TEXTURE_2D;if((C.isWebGL3DRenderTarget||C.isWebGLArrayRenderTarget)&&(Z=C.isWebGL3DRenderTarget?i.TEXTURE_3D:i.TEXTURE_2D_ARRAY),t.bindTexture(Z,ie.__webglTexture),Ke(Z,A),A.mipmaps.length>0)for(let Q=0;Q<A.mipmaps.length;Q++)Me(H.__webglFramebuffer[Q],C,A,i.COLOR_ATTACHMENT0,Z,Q);else Me(H.__webglFramebuffer,C,A,i.COLOR_ATTACHMENT0,Z,0);w(A)?x(Z):A.mipmaps.length>0&&i.texParameteri(Z,i.TEXTURE_MAX_LEVEL,A.mipmaps.length-1),t.unbindTexture()}C.depthBuffer&&$e(C)}function O(C){let A=C.textures;for(let H=0,ie=A.length;H<ie;H++){let ee=A[H];if(w(ee)&&ee.mipmapsAutoUpdate===!0){let pe=y(C),xe=a.get(ee).__webglTexture;t.bindTexture(pe,xe),x(pe),t.unbindTexture()}}}let Et=[];function et(C){if(C.samples>0){if(be(C)===!1){let A=C.textures,H=C.width,ie=C.height,ee=i.COLOR_BUFFER_BIT,pe=C.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,xe=a.get(C),Z=A.length>1;if(Z)for(let ge=0;ge<A.length;ge++)t.bindFramebuffer(i.FRAMEBUFFER,xe.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+ge,i.RENDERBUFFER,null),t.bindFramebuffer(i.FRAMEBUFFER,xe.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+ge,i.TEXTURE_2D,null,0);t.bindFramebuffer(i.READ_FRAMEBUFFER,xe.__webglMultisampledFramebuffer),C.texture.mipmaps.length>0?t.bindFramebuffer(i.DRAW_FRAMEBUFFER,xe.__webglFramebuffer[0]):t.bindFramebuffer(i.DRAW_FRAMEBUFFER,xe.__webglFramebuffer);for(let ge=0;ge<A.length;ge++){if(C.resolveDepthBuffer&&(C.depthBuffer&&(ee|=i.DEPTH_BUFFER_BIT),C.stencilBuffer&&C.resolveStencilBuffer&&(ee|=i.STENCIL_BUFFER_BIT)),Z){i.framebufferRenderbuffer(i.READ_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.RENDERBUFFER,xe.__webglColorRenderbuffer[ge]);let Ce=a.get(A[ge]).__webglTexture;i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,Ce,0)}i.blitFramebuffer(0,0,H,ie,0,0,H,ie,ee,i.NEAREST),c===!0&&(Et.length=0,Et.push(i.COLOR_ATTACHMENT0+ge),C.depthBuffer&&C.storeMultisampledDepthBuffer===!1&&Et.push(pe),i.invalidateFramebuffer(i.READ_FRAMEBUFFER,Et))}if(t.bindFramebuffer(i.READ_FRAMEBUFFER,null),t.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),Z)for(let ge=0;ge<A.length;ge++){t.bindFramebuffer(i.FRAMEBUFFER,xe.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+ge,i.RENDERBUFFER,xe.__webglColorRenderbuffer[ge]);let Ce=a.get(A[ge]).__webglTexture;t.bindFramebuffer(i.FRAMEBUFFER,xe.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+ge,i.TEXTURE_2D,Ce,0)}t.bindFramebuffer(i.DRAW_FRAMEBUFFER,xe.__webglMultisampledFramebuffer)}else if(C.depthBuffer&&C.storeMultisampledDepthBuffer===!1&&c){let A=C.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;i.invalidateFramebuffer(i.DRAW_FRAMEBUFFER,[A])}}}function bt(C){return Math.min(n.maxSamples,C.samples)}function be(C){let A=a.get(C);return C.samples>0&&e.has("WEBGL_multisampled_render_to_texture")===!0&&A.__useRenderToTexture!==!1}function St(C){let A=r.render.frame;d.get(C)!==A&&(d.set(C,A),C.update())}function Oe(C,A){let H=C.colorSpace,ie=C.format,ee=C.type;return C.isCompressedTexture===!0||C.isVideoTexture===!0||H!==Ln&&H!==fa&&(st.getTransfer(H)===ut?(ie!==da||ee!==ta)&&je("WebGLTextures: sRGB encoded textures have to use RGBAFormat and UnsignedByteType."):ze("WebGLTextures: Unsupported texture color space:",H)),A}function Ve(C){return typeof HTMLImageElement<"u"&&C instanceof HTMLImageElement?(h.width=C.naturalWidth||C.width,h.height=C.naturalHeight||C.height):typeof VideoFrame<"u"&&C instanceof VideoFrame?(h.width=C.displayWidth,h.height=C.displayHeight):(h.width=C.width,h.height=C.height),h}this.allocateTextureUnit=he,this.resetTextureUnits=W,this.getTextureUnits=te,this.setTextureUnits=ce,this.setTexture2D=ne,this.setTexture2DArray=K,this.setTexture3D=le,this.setTextureCube=$,this.rebindTextures=nt,this.setupRenderTarget=lt,this.updateRenderTargetMipmap=O,this.updateMultisampleRenderTarget=et,this.setupDepthRenderbuffer=$e,this.setupFrameBufferTexture=Me,this.useMultisampledRTT=be,this.dispose=B}function _0(i,e){function t(a,n=fa){let s,r=st.getTransfer(n);if(a===ta)return i.UNSIGNED_BYTE;if(a===io)return i.UNSIGNED_SHORT_4_4_4_4;if(a===so)return i.UNSIGNED_SHORT_5_5_5_1;if(a===vh)return i.UNSIGNED_INT_5_9_9_9_REV;if(a===yh)return i.UNSIGNED_INT_10F_11F_11F_REV;if(a===gh)return i.BYTE;if(a===xh)return i.SHORT;if(a===Ti)return i.UNSIGNED_SHORT;if(a===no)return i.INT;if(a===ca)return i.UNSIGNED_INT;if(a===ha)return i.FLOAT;if(a===la)return i.HALF_FLOAT;if(a===Mh)return i.ALPHA;if(a===_h)return i.RGB;if(a===da)return i.RGBA;if(a===La)return i.DEPTH_COMPONENT;if(a===Ga)return i.DEPTH_STENCIL;if(a===ro)return i.RED;if(a===oo)return i.RED_INTEGER;if(a===wn)return i.RG;if(a===co)return i.RG_INTEGER;if(a===ho)return i.RGBA_INTEGER;if(a===vs||a===ys||a===Ms||a===_s)if(r===ut)if(s=e.get("WEBGL_compressed_texture_s3tc_srgb"),s!==null){if(a===vs)return s.COMPRESSED_SRGB_S3TC_DXT1_EXT;if(a===ys)return s.COMPRESSED_SRGB_ALPHA_S3TC_DXT1_EXT;if(a===Ms)return s.COMPRESSED_SRGB_ALPHA_S3TC_DXT3_EXT;if(a===_s)return s.COMPRESSED_SRGB_ALPHA_S3TC_DXT5_EXT}else return null;else if(s=e.get("WEBGL_compressed_texture_s3tc"),s!==null){if(a===vs)return s.COMPRESSED_RGB_S3TC_DXT1_EXT;if(a===ys)return s.COMPRESSED_RGBA_S3TC_DXT1_EXT;if(a===Ms)return s.COMPRESSED_RGBA_S3TC_DXT3_EXT;if(a===_s)return s.COMPRESSED_RGBA_S3TC_DXT5_EXT}else return null;if(a===lo||a===fo||a===uo||a===bo)if(s=e.get("WEBGL_compressed_texture_pvrtc"),s!==null){if(a===lo)return s.COMPRESSED_RGB_PVRTC_4BPPV1_IMG;if(a===fo)return s.COMPRESSED_RGB_PVRTC_2BPPV1_IMG;if(a===uo)return s.COMPRESSED_RGBA_PVRTC_4BPPV1_IMG;if(a===bo)return s.COMPRESSED_RGBA_PVRTC_2BPPV1_IMG}else return null;if(a===po||a===mo||a===go||a===xo||a===vo||a===ws||a===yo)if(s=e.get("WEBGL_compressed_texture_etc"),s!==null){if(a===po||a===mo)return r===ut?s.COMPRESSED_SRGB8_ETC2:s.COMPRESSED_RGB8_ETC2;if(a===go)return r===ut?s.COMPRESSED_SRGB8_ALPHA8_ETC2_EAC:s.COMPRESSED_RGBA8_ETC2_EAC;if(a===xo)return s.COMPRESSED_R11_EAC;if(a===vo)return s.COMPRESSED_SIGNED_R11_EAC;if(a===ws)return s.COMPRESSED_RG11_EAC;if(a===yo)return s.COMPRESSED_SIGNED_RG11_EAC}else return null;if(a===Mo||a===_o||a===wo||a===So||a===Ao||a===Eo||a===To||a===Ro||a===Io||a===Co||a===ko||a===Po||a===No||a===Fo)if(s=e.get("WEBGL_compressed_texture_astc"),s!==null){if(a===Mo)return r===ut?s.COMPRESSED_SRGB8_ALPHA8_ASTC_4x4_KHR:s.COMPRESSED_RGBA_ASTC_4x4_KHR;if(a===_o)return r===ut?s.COMPRESSED_SRGB8_ALPHA8_ASTC_5x4_KHR:s.COMPRESSED_RGBA_ASTC_5x4_KHR;if(a===wo)return r===ut?s.COMPRESSED_SRGB8_ALPHA8_ASTC_5x5_KHR:s.COMPRESSED_RGBA_ASTC_5x5_KHR;if(a===So)return r===ut?s.COMPRESSED_SRGB8_ALPHA8_ASTC_6x5_KHR:s.COMPRESSED_RGBA_ASTC_6x5_KHR;if(a===Ao)return r===ut?s.COMPRESSED_SRGB8_ALPHA8_ASTC_6x6_KHR:s.COMPRESSED_RGBA_ASTC_6x6_KHR;if(a===Eo)return r===ut?s.COMPRESSED_SRGB8_ALPHA8_ASTC_8x5_KHR:s.COMPRESSED_RGBA_ASTC_8x5_KHR;if(a===To)return r===ut?s.COMPRESSED_SRGB8_ALPHA8_ASTC_8x6_KHR:s.COMPRESSED_RGBA_ASTC_8x6_KHR;if(a===Ro)return r===ut?s.COMPRESSED_SRGB8_ALPHA8_ASTC_8x8_KHR:s.COMPRESSED_RGBA_ASTC_8x8_KHR;if(a===Io)return r===ut?s.COMPRESSED_SRGB8_ALPHA8_ASTC_10x5_KHR:s.COMPRESSED_RGBA_ASTC_10x5_KHR;if(a===Co)return r===ut?s.COMPRESSED_SRGB8_ALPHA8_ASTC_10x6_KHR:s.COMPRESSED_RGBA_ASTC_10x6_KHR;if(a===ko)return r===ut?s.COMPRESSED_SRGB8_ALPHA8_ASTC_10x8_KHR:s.COMPRESSED_RGBA_ASTC_10x8_KHR;if(a===Po)return r===ut?s.COMPRESSED_SRGB8_ALPHA8_ASTC_10x10_KHR:s.COMPRESSED_RGBA_ASTC_10x10_KHR;if(a===No)return r===ut?s.COMPRESSED_SRGB8_ALPHA8_ASTC_12x10_KHR:s.COMPRESSED_RGBA_ASTC_12x10_KHR;if(a===Fo)return r===ut?s.COMPRESSED_SRGB8_ALPHA8_ASTC_12x12_KHR:s.COMPRESSED_RGBA_ASTC_12x12_KHR}else return null;if(a===Do||a===Lo||a===Uo)if(s=e.get("EXT_texture_compression_bptc"),s!==null){if(a===Do)return r===ut?s.COMPRESSED_SRGB_ALPHA_BPTC_UNORM_EXT:s.COMPRESSED_RGBA_BPTC_UNORM_EXT;if(a===Lo)return s.COMPRESSED_RGB_BPTC_SIGNED_FLOAT_EXT;if(a===Uo)return s.COMPRESSED_RGB_BPTC_UNSIGNED_FLOAT_EXT}else return null;if(a===Oo||a===zo||a===Ss||a===Bo)if(s=e.get("EXT_texture_compression_rgtc"),s!==null){if(a===Oo)return s.COMPRESSED_RED_RGTC1_EXT;if(a===zo)return s.COMPRESSED_SIGNED_RED_RGTC1_EXT;if(a===Ss)return s.COMPRESSED_RED_GREEN_RGTC2_EXT;if(a===Bo)return s.COMPRESSED_SIGNED_RED_GREEN_RGTC2_EXT}else return null;return a===Hn?i.UNSIGNED_INT_24_8:i[a]!==void 0?i[a]:null}return{convert:t}}var w0=`
void main() {

	gl_Position = vec4( position, 1.0 );

}`,S0=`
uniform sampler2DArray depthColor;
uniform float depthWidth;
uniform float depthHeight;

void main() {

	vec2 coord = vec2( gl_FragCoord.x / depthWidth, gl_FragCoord.y / depthHeight );

	if ( coord.x >= 1.0 ) {

		gl_FragDepth = texture( depthColor, vec3( coord.x - 1.0, coord.y, 1 ) ).r;

	} else {

		gl_FragDepth = texture( depthColor, vec3( coord.x, coord.y, 0 ) ).r;

	}

}`,jh=class{constructor(){this.texture=null,this.mesh=null,this.depthNear=0,this.depthFar=0}init(e,t){if(this.texture===null){let a=new is(e.texture);(e.depthNear!==t.depthNear||e.depthFar!==t.depthFar)&&(this.depthNear=e.depthNear,this.depthFar=e.depthFar),this.texture=a}}getMesh(e){if(this.texture!==null&&this.mesh===null){let t=e.cameras[0].viewport,a=new $t({vertexShader:w0,fragmentShader:S0,uniforms:{depthColor:{value:this.texture},depthWidth:{value:t.z},depthHeight:{value:t.w}}});this.mesh=new ct(new tn(20,20),a)}return this.mesh}reset(){this.texture=null,this.mesh=null}getDepthTexture(){return this.texture}},Gh=class extends Ua{constructor(e,t){super();let a=this,n=null,s=1,r=null,o="local-floor",c=1,h=null,d=null,p=null,u=null,l=null,b=null,g=typeof XRWebGLBinding<"u",f=new jh,m={},M=t.getContextAttributes(),w=null,x=null,y=[],_=[],v=new oe,S=null,R=null,T=new Qt;T.viewport=new rt;let I=new Qt;I.viewport=new rt;let D=[T,I],P=new Qr,L=null,B=null;this.cameraAutoUpdate=!0,this.enabled=!1,this.isPresenting=!1,this.getController=function(X){let ne=y[X];return ne===void 0&&(ne=new gi,y[X]=ne),ne.getTargetRaySpace()},this.getControllerGrip=function(X){let ne=y[X];return ne===void 0&&(ne=new gi,y[X]=ne),ne.getGripSpace()},this.getHand=function(X){let ne=y[X];return ne===void 0&&(ne=new gi,y[X]=ne),ne.getHandSpace()};function k(X){let ne=_.indexOf(X.inputSource);if(ne===-1)return;let K=y[ne];K!==void 0&&(K.update(X.inputSource,X.frame,h||r),K.dispatchEvent({type:X.type,data:X.inputSource}))}function N(){n.removeEventListener("select",k),n.removeEventListener("selectstart",k),n.removeEventListener("selectend",k),n.removeEventListener("squeeze",k),n.removeEventListener("squeezestart",k),n.removeEventListener("squeezeend",k),n.removeEventListener("end",N),n.removeEventListener("inputsourceschange",G);for(let X=0;X<y.length;X++){let ne=_[X];ne!==null&&(_[X]=null,y[X].disconnect(ne))}L=null,B=null,f.reset();for(let X in m)delete m[X];if(e.setRenderTarget(w),l=null,u=null,p=null,n=null,x=null,he.stop(),a.isPresenting=!1,e.setPixelRatio(S),e.setSize(v.width,v.height,!1),R!==null){let X=R.camera;X.fov=R.fov,X.zoom=R.zoom,X.updateProjectionMatrix(),R=null}a.dispatchEvent({type:"sessionend"})}this.setFramebufferScaleFactor=function(X){s=X,a.isPresenting===!0&&je("WebXRManager: Cannot change framebuffer scale while presenting.")},this.setReferenceSpaceType=function(X){o=X,a.isPresenting===!0&&je("WebXRManager: Cannot change reference space type while presenting.")},this.getReferenceSpace=function(){return h||r},this.setReferenceSpace=function(X){h=X},this.getBaseLayer=function(){return u!==null?u:l},this.getBinding=function(){return p===null&&g&&(p=new XRWebGLBinding(n,t)),p},this.getFrame=function(){return b},this.getSession=function(){return n},this.setSession=async function(X){if(n=X,n!==null){if(w=e.getRenderTarget(),n.addEventListener("select",k),n.addEventListener("selectstart",k),n.addEventListener("selectend",k),n.addEventListener("squeeze",k),n.addEventListener("squeezestart",k),n.addEventListener("squeezeend",k),n.addEventListener("end",N),n.addEventListener("inputsourceschange",G),M.xrCompatible!==!0&&await t.makeXRCompatible(),S=e.getPixelRatio(),e.getSize(v),g&&"createProjectionLayer"in XRWebGLBinding.prototype){let K=null,le=null,$=null;M.depth&&($=M.stencil?t.DEPTH24_STENCIL8:t.DEPTH_COMPONENT24,K=M.stencil?Ga:La,le=M.stencil?Hn:ca);let ue={colorFormat:t.RGBA8,depthFormat:$,scaleFactor:s};p=this.getBinding(),u=p.createProjectionLayer(ue),n.updateRenderState({layers:[u]}),e.setPixelRatio(1),e.setSize(u.textureWidth,u.textureHeight,!1),x=new Bt(u.textureWidth,u.textureHeight,{format:da,type:ta,depthTexture:new Ca(u.textureWidth,u.textureHeight,le,void 0,void 0,void 0,void 0,void 0,void 0,K),stencilBuffer:M.stencil,colorSpace:e.outputColorSpace,samples:M.antialias?4:0,resolveDepthBuffer:u.ignoreDepthValues===!1,resolveStencilBuffer:u.ignoreDepthValues===!1,storeMultisampledDepthBuffer:u.ignoreDepthValues===!1,storeMultisampledStencilBuffer:u.ignoreDepthValues===!1})}else{let K={antialias:M.antialias,alpha:!0,depth:M.depth,stencil:M.stencil,framebufferScaleFactor:s};l=new XRWebGLLayer(n,t,K),n.updateRenderState({baseLayer:l}),e.setPixelRatio(1),e.setSize(l.framebufferWidth,l.framebufferHeight,!1),x=new Bt(l.framebufferWidth,l.framebufferHeight,{format:da,type:ta,colorSpace:e.outputColorSpace,stencilBuffer:M.stencil,resolveDepthBuffer:l.ignoreDepthValues===!1,resolveStencilBuffer:l.ignoreDepthValues===!1,storeMultisampledDepthBuffer:l.ignoreDepthValues===!1,storeMultisampledStencilBuffer:l.ignoreDepthValues===!1})}x.isXRRenderTarget=!0,this.setFoveation(c),h=null,r=await n.requestReferenceSpace(o),he.setContext(n),he.start(),a.isPresenting=!0,a.dispatchEvent({type:"sessionstart"})}},this.getEnvironmentBlendMode=function(){if(n!==null)return n.environmentBlendMode},this.getDepthTexture=function(){return f.getDepthTexture()};function G(X){for(let ne=0;ne<X.removed.length;ne++){let K=X.removed[ne],le=_.indexOf(K);le>=0&&(_[le]=null,y[le].disconnect(K))}for(let ne=0;ne<X.added.length;ne++){let K=X.added[ne],le=_.indexOf(K);if(le===-1){for(let ue=0;ue<y.length;ue++)if(ue>=_.length){_.push(K),le=ue;break}else if(_[ue]===null){_[ue]=K,le=ue;break}if(le===-1)break}let $=y[le];$&&$.connect(K)}}function j(X,ne){ne===null?X.matrixWorld.copy(X.matrix):X.matrixWorld.multiplyMatrices(ne.matrixWorld,X.matrix),X.matrixWorldInverse.copy(X.matrixWorld).invert()}this.updateCamera=function(X){if(n===null)return;let ne=X.near,K=X.far;f.texture!==null&&(f.depthNear>0&&(ne=f.depthNear),f.depthFar>0&&(K=f.depthFar)),P.near=I.near=T.near=ne,P.far=I.far=T.far=K,(L!==P.near||B!==P.far)&&(n.updateRenderState({depthNear:P.near,depthFar:P.far}),L=P.near,B=P.far),P.layers.mask=X.layers.mask|6,T.layers.mask=P.layers.mask&-5,I.layers.mask=P.layers.mask&-3;let le=X.parent,$=P.cameras;j(P,le);for(let ue=0;ue<$.length;ue++)j($[ue],le);P.projectionMatrix.copy(T.projectionMatrix),P.projectionMatrixInverse.copy(T.projectionMatrixInverse),R===null&&X.isPerspectiveCamera&&(R={camera:X,fov:X.fov,zoom:X.zoom}),W(X,P,le)};function W(X,ne,K){K===null?X.matrix.copy(ne.matrixWorld):(X.matrix.copy(K.matrixWorld),X.matrix.invert(),X.matrix.multiply(ne.matrixWorld)),X.matrix.decompose(X.position,X.quaternion,X.scale),X.updateMatrixWorld(!0),X.projectionMatrix.copy(ne.projectionMatrix),X.projectionMatrixInverse.copy(ne.projectionMatrixInverse),X.isPerspectiveCamera&&(X.fov=Sr*2*Math.atan(1/X.projectionMatrix.elements[5]),X.zoom=1)}this.getCamera=function(){return P},this.getFoveation=function(){if(!(u===null&&l===null))return c},this.setFoveation=function(X){c=X,u!==null&&(u.fixedFoveation=X),l!==null&&l.fixedFoveation!==void 0&&(l.fixedFoveation=X)},this.hasDepthSensing=function(){return f.texture!==null},this.getDepthSensingMesh=function(){return f.getMesh(P)},this.getCameraTexture=function(X){return m[X]};let te=null;function ce(X,ne){if(d=ne.getViewerPose(h||r),b=ne,d!==null){let K=d.views;l!==null&&(e.setRenderTargetFramebuffer(x,l.framebuffer),e.setRenderTarget(x));let le=!1;K.length!==P.cameras.length&&(P.cameras.length=0,le=!0);for(let Ie=0;Ie<K.length;Ie++){let Ke=K[Ie],ot=null;if(l!==null)ot=l.getViewport(Ke);else{let me=p.getViewSubImage(u,Ke);ot=me.viewport,Ie===0&&(e.setRenderTargetTextures(x,me.colorTexture,me.depthStencilTexture),e.setRenderTarget(x))}let ae=D[Ie];ae===void 0&&(ae=new Qt,ae.layers.enable(Ie),ae.viewport=new rt,D[Ie]=ae),ae.matrix.fromArray(Ke.transform.matrix),ae.matrix.decompose(ae.position,ae.quaternion,ae.scale),ae.projectionMatrix.fromArray(Ke.projectionMatrix),ae.projectionMatrixInverse.copy(ae.projectionMatrix).invert(),ae.viewport.set(ot.x,ot.y,ot.width,ot.height),Ie===0&&(P.matrix.copy(ae.matrix),P.matrix.decompose(P.position,P.quaternion,P.scale)),le===!0&&P.cameras.push(ae)}let $=n.enabledFeatures;if($&&$.includes("depth-sensing")&&n.depthUsage=="gpu-optimized"&&g){p=a.getBinding();let Ie=p.getDepthInformation(K[0]);Ie&&Ie.isValid&&Ie.texture&&f.init(Ie,n.renderState)}if($&&$.includes("camera-access")&&g){e.state.unbindTexture(),p=a.getBinding();for(let Ie=0;Ie<K.length;Ie++){let Ke=K[Ie].camera;if(Ke){let ot=m[Ke];ot||(ot=new is,m[Ke]=ot);let ae=p.getCameraImage(Ke);ot.sourceTexture=ae}}}}for(let K=0;K<y.length;K++){let le=_[K],$=y[K];le!==null&&$!==void 0&&$.update(le,ne,h||r)}te&&te(X,ne),ne.detectedPlanes&&a.dispatchEvent({type:"planesdetected",data:ne}),b=null}let he=new Xd;he.setAnimationLoop(ce),this.setAnimationLoop=function(X){te=X},this.dispose=function(){}}},A0=new dt,nf=new We;nf.set(-1,0,0,0,1,0,0,0,1);function E0(i,e){function t(f,m){f.matrixAutoUpdate===!0&&f.updateMatrix(),m.value.copy(f.matrix)}function a(f,m){m.color.getRGB(f.fogColor.value,Rh(i)),m.isFog?(f.fogNear.value=m.near,f.fogFar.value=m.far):m.isFogExp2&&(f.fogDensity.value=m.density)}function n(f,m,M,w,x){m.isNodeMaterial?m.uniformsNeedUpdate=!1:m.isMeshBasicMaterial?s(f,m):m.isMeshLambertMaterial?(s(f,m),m.envMap&&(f.envMapIntensity.value=m.envMapIntensity)):m.isMeshToonMaterial?(s(f,m),p(f,m)):m.isMeshPhongMaterial?(s(f,m),d(f,m),m.envMap&&(f.envMapIntensity.value=m.envMapIntensity)):m.isMeshStandardMaterial?(s(f,m),u(f,m),m.isMeshPhysicalMaterial&&l(f,m,x)):m.isMeshMatcapMaterial?(s(f,m),b(f,m)):m.isMeshDepthMaterial?s(f,m):m.isMeshDistanceMaterial?(s(f,m),g(f,m)):m.isMeshNormalMaterial?s(f,m):m.isLineBasicMaterial?(r(f,m),m.isLineDashedMaterial&&o(f,m)):m.isPointsMaterial?c(f,m,M,w):m.isSpriteMaterial?h(f,m):m.isShadowMaterial?(f.color.value.copy(m.color),f.opacity.value=m.opacity):m.isShaderMaterial&&(m.uniformsNeedUpdate=!1)}function s(f,m){f.opacity.value=m.opacity,m.color&&f.diffuse.value.copy(m.color),m.emissive&&f.emissive.value.copy(m.emissive).multiplyScalar(m.emissiveIntensity),m.map&&(f.map.value=m.map,t(m.map,f.mapTransform)),m.alphaMap&&(f.alphaMap.value=m.alphaMap,t(m.alphaMap,f.alphaMapTransform)),m.bumpMap&&(f.bumpMap.value=m.bumpMap,t(m.bumpMap,f.bumpMapTransform),f.bumpScale.value=m.bumpScale,m.side===Wt&&(f.bumpScale.value*=-1)),m.normalMap&&(f.normalMap.value=m.normalMap,t(m.normalMap,f.normalMapTransform),f.normalScale.value.copy(m.normalScale),m.side===Wt&&f.normalScale.value.negate()),m.displacementMap&&(f.displacementMap.value=m.displacementMap,t(m.displacementMap,f.displacementMapTransform),f.displacementScale.value=m.displacementScale,f.displacementBias.value=m.displacementBias),m.emissiveMap&&(f.emissiveMap.value=m.emissiveMap,t(m.emissiveMap,f.emissiveMapTransform)),m.specularMap&&(f.specularMap.value=m.specularMap,t(m.specularMap,f.specularMapTransform)),m.alphaTest>0&&(f.alphaTest.value=m.alphaTest);let M=e.get(m),w=M.envMap,x=M.envMapRotation;w&&(f.envMap.value=w,f.envMapRotation.value.setFromMatrix4(A0.makeRotationFromEuler(x)).transpose(),w.isCubeTexture&&w.isRenderTargetTexture===!1&&f.envMapRotation.value.premultiply(nf),f.reflectivity.value=m.reflectivity,f.ior.value=m.ior,f.refractionRatio.value=m.refractionRatio),m.lightMap&&(f.lightMap.value=m.lightMap,f.lightMapIntensity.value=m.lightMapIntensity,t(m.lightMap,f.lightMapTransform)),m.aoMap&&(f.aoMap.value=m.aoMap,f.aoMapIntensity.value=m.aoMapIntensity,t(m.aoMap,f.aoMapTransform))}function r(f,m){f.diffuse.value.copy(m.color),f.opacity.value=m.opacity,m.map&&(f.map.value=m.map,t(m.map,f.mapTransform))}function o(f,m){f.dashSize.value=m.dashSize,f.totalSize.value=m.dashSize+m.gapSize,f.scale.value=m.scale}function c(f,m,M,w){f.diffuse.value.copy(m.color),f.opacity.value=m.opacity,f.size.value=m.size*M,f.scale.value=w*.5,m.map&&(f.map.value=m.map,t(m.map,f.uvTransform)),m.alphaMap&&(f.alphaMap.value=m.alphaMap,t(m.alphaMap,f.alphaMapTransform)),m.alphaTest>0&&(f.alphaTest.value=m.alphaTest)}function h(f,m){f.diffuse.value.copy(m.color),f.opacity.value=m.opacity,f.rotation.value=m.rotation,m.map&&(f.map.value=m.map,t(m.map,f.mapTransform)),m.alphaMap&&(f.alphaMap.value=m.alphaMap,t(m.alphaMap,f.alphaMapTransform)),m.alphaTest>0&&(f.alphaTest.value=m.alphaTest)}function d(f,m){f.specular.value.copy(m.specular),f.shininess.value=Math.max(m.shininess,1e-4)}function p(f,m){m.gradientMap&&(f.gradientMap.value=m.gradientMap)}function u(f,m){f.metalness.value=m.metalness,m.metalnessMap&&(f.metalnessMap.value=m.metalnessMap,t(m.metalnessMap,f.metalnessMapTransform)),f.roughness.value=m.roughness,m.roughnessMap&&(f.roughnessMap.value=m.roughnessMap,t(m.roughnessMap,f.roughnessMapTransform)),m.envMap&&(f.envMapIntensity.value=m.envMapIntensity)}function l(f,m,M){f.ior.value=m.ior,m.diffuseRoughness>0&&(f.diffuseRoughness.value=m.diffuseRoughness,m.diffuseRoughnessMap&&(f.diffuseRoughnessMap.value=m.diffuseRoughnessMap,t(m.diffuseRoughnessMap,f.diffuseRoughnessMapTransform))),m.sheen>0&&(f.sheenColor.value.copy(m.sheenColor).multiplyScalar(m.sheen),f.sheenRoughness.value=m.sheenRoughness,m.sheenColorMap&&(f.sheenColorMap.value=m.sheenColorMap,t(m.sheenColorMap,f.sheenColorMapTransform)),m.sheenRoughnessMap&&(f.sheenRoughnessMap.value=m.sheenRoughnessMap,t(m.sheenRoughnessMap,f.sheenRoughnessMapTransform))),m.clearcoat>0&&(f.clearcoat.value=m.clearcoat,f.clearcoatRoughness.value=m.clearcoatRoughness,m.clearcoatMap&&(f.clearcoatMap.value=m.clearcoatMap,t(m.clearcoatMap,f.clearcoatMapTransform)),m.clearcoatRoughnessMap&&(f.clearcoatRoughnessMap.value=m.clearcoatRoughnessMap,t(m.clearcoatRoughnessMap,f.clearcoatRoughnessMapTransform)),m.clearcoatNormalMap&&(f.clearcoatNormalMap.value=m.clearcoatNormalMap,t(m.clearcoatNormalMap,f.clearcoatNormalMapTransform),f.clearcoatNormalScale.value.copy(m.clearcoatNormalScale),m.side===Wt&&f.clearcoatNormalScale.value.negate())),m.dispersion>0&&(f.dispersion.value=m.dispersion),m.retroreflectivity>0&&(f.retroreflectivity.value=m.retroreflectivity),m.iridescence>0&&(f.iridescence.value=m.iridescence,f.iridescenceIOR.value=m.iridescenceIOR,f.iridescenceThicknessMinimum.value=m.iridescenceThicknessMinimum,f.iridescenceThicknessMaximum.value=m.iridescenceThicknessMaximum,m.iridescenceMap&&(f.iridescenceMap.value=m.iridescenceMap,t(m.iridescenceMap,f.iridescenceMapTransform)),m.iridescenceThicknessMap&&(f.iridescenceThicknessMap.value=m.iridescenceThicknessMap,t(m.iridescenceThicknessMap,f.iridescenceThicknessMapTransform))),m.transmission>0&&(f.transmission.value=m.transmission,f.transmissionSamplerMap.value=M.texture,f.transmissionSamplerSize.value.set(M.width,M.height),m.transmissionMap&&(f.transmissionMap.value=m.transmissionMap,t(m.transmissionMap,f.transmissionMapTransform)),f.thickness.value=m.thickness,m.thicknessMap&&(f.thicknessMap.value=m.thicknessMap,t(m.thicknessMap,f.thicknessMapTransform)),f.attenuationDistance.value=m.attenuationDistance,f.attenuationColor.value.copy(m.attenuationColor)),m.anisotropy>0&&(f.anisotropyVector.value.set(m.anisotropy*Math.cos(m.anisotropyRotation),m.anisotropy*Math.sin(m.anisotropyRotation)),m.anisotropyMap&&(f.anisotropyMap.value=m.anisotropyMap,t(m.anisotropyMap,f.anisotropyMapTransform))),f.specularIntensity.value=m.specularIntensity,f.specularColor.value.copy(m.specularColor),m.specularColorMap&&(f.specularColorMap.value=m.specularColorMap,t(m.specularColorMap,f.specularColorMapTransform)),m.specularIntensityMap&&(f.specularIntensityMap.value=m.specularIntensityMap,t(m.specularIntensityMap,f.specularIntensityMapTransform))}function b(f,m){m.matcap&&(f.matcap.value=m.matcap)}function g(f,m){let M=e.get(m).light;f.referencePosition.value.setFromMatrixPosition(M.matrixWorld),f.nearDistance.value=M.shadow.camera.near,f.farDistance.value=M.shadow.camera.far}return{refreshFogUniforms:a,refreshMaterialUniforms:n}}function T0(i,e,t,a){let n={},s={};function r(M,w){let x=w.program;a.uniformBlockBinding(M,x,n[M.id])}function o(M,w){let x=n[M.id];x===void 0&&(b(M),x=c(M),n[M.id]=x,M.addEventListener("dispose",f));let y=w.program;a.updateUBOMapping(M,y);let _=e.render.frame;s[M.id]!==_&&(h(M),s[M.id]=_)}function c(M){let w=i.createBuffer(),x=M.__size,y=M.usage;return i.bindBuffer(i.UNIFORM_BUFFER,w),i.bufferData(i.UNIFORM_BUFFER,x,y),i.bindBuffer(i.UNIFORM_BUFFER,null),w}function h(M){let w=n[M.id],x=M.uniforms,y=M.__cache;i.bindBuffer(i.UNIFORM_BUFFER,w);for(let _=0,v=x.length;_<v;_++){let S=x[_];if(Array.isArray(S))for(let R=0,T=S.length;R<T;R++)d(S[R],_,R,y);else d(S,_,0,y)}i.bindBuffer(i.UNIFORM_BUFFER,null)}function d(M,w,x,y){if(u(M,w,x,y)===!0){let _=M.__offset,v=M.value;if(Array.isArray(v)){let S=0;for(let R=0;R<v.length;R++){let T=v[R],I=g(T,!0);p(T,M.__data,S),S+=I.storage/Float32Array.BYTES_PER_ELEMENT}}else p(v,M.__data,0);i.bufferSubData(i.UNIFORM_BUFFER,_,M.__data)}}function p(M,w,x){typeof M=="number"||typeof M=="boolean"?w[x]=M:M.isMatrix3?(w[x]=M.elements[0],w[x+1]=M.elements[1],w[x+2]=M.elements[2],w[x+3]=0,w[x+4]=M.elements[3],w[x+5]=M.elements[4],w[x+6]=M.elements[5],w[x+7]=0,w[x+8]=M.elements[6],w[x+9]=M.elements[7],w[x+10]=M.elements[8],w[x+11]=0):ArrayBuffer.isView(M)?w.set(M.subarray(0,w.length-x),x):M.toArray(w,x)}function u(M,w,x,y){let _=M.value,v=w+"_"+x;if(Array.isArray(_)){y[v]===void 0&&(y[v]=[]);let S=y[v],R=!1;for(let T=0;T<_.length;T++)l(_[T],S,T)===!0&&(R=!0);return R}return l(_,y,v)}function l(M,w,x){if(w[x]===void 0)return typeof M=="number"||typeof M=="boolean"?w[x]=M:ArrayBuffer.isView(M)?w[x]=M.slice():w[x]=M.clone(),!0;{let y=w[x];if(typeof M=="number"||typeof M=="boolean"){if(y!==M)return w[x]=M,!0}else{if(ArrayBuffer.isView(M))return!0;if(y.equals(M)===!1)return y.copy(M),!0}}return!1}function b(M){let w=M.uniforms,x=0,y=16;for(let v=0,S=w.length;v<S;v++){let R=Array.isArray(w[v])?w[v]:[w[v]];for(let T=0,I=R.length;T<I;T++){let D=R[T],P=Array.isArray(D.value)?D.value:[D.value],L=Array.isArray(w[v])||Array.isArray(D.value),B=x;for(let N=0,G=P.length;N<G;N++){let j=P[N],W=g(j,L),te=x%y,ce=te%W.boundary,he=te+ce;x+=ce,he!==0&&y-he<W.storage&&(x+=y-he),N===0&&(B=x),x+=W.storage}let k=D.type==="int"?Int32Array:D.type==="uint"?Uint32Array:Float32Array;D.__data=new k((x-B)/Float32Array.BYTES_PER_ELEMENT),D.__offset=B}}let _=x%y;return _>0&&(x+=y-_),M.__size=x,M.__cache={},this}function g(M,w){let x={boundary:0,storage:0};return typeof M=="number"||typeof M=="boolean"?(x.boundary=4,x.storage=4):M.isVector2?(x.boundary=8,x.storage=8):M.isVector3||M.isColor?(x.boundary=16,x.storage=12):M.isVector4?(x.boundary=16,x.storage=16):M.isMatrix3?(x.boundary=16,x.storage=48):M.isMatrix4?(x.boundary=16,x.storage=64):M.isTexture?je("WebGLRenderer: Texture samplers can not be part of an uniforms group."):ArrayBuffer.isView(M)?(x.boundary=16,x.storage=M.byteLength):je("WebGLRenderer: Unsupported uniform value type.",M),w===!0&&(x.boundary=16,x.storage=Math.ceil(x.storage/16)*16),x}function f(M){let w=M.target;w.removeEventListener("dispose",f),i.deleteBuffer(n[w.id]),delete n[w.id],delete s[w.id]}function m(){for(let M in n)i.deleteBuffer(n[M]);n={},s={}}return{bind:r,update:o,dispose:m}}var R0=new Uint16Array([12469,15057,12620,14925,13266,14620,13807,14376,14323,13990,14545,13625,14713,13328,14840,12882,14931,12528,14996,12233,15039,11829,15066,11525,15080,11295,15085,10976,15082,10705,15073,10495,13880,14564,13898,14542,13977,14430,14158,14124,14393,13732,14556,13410,14702,12996,14814,12596,14891,12291,14937,11834,14957,11489,14958,11194,14943,10803,14921,10506,14893,10278,14858,9960,14484,14039,14487,14025,14499,13941,14524,13740,14574,13468,14654,13106,14743,12678,14818,12344,14867,11893,14889,11509,14893,11180,14881,10751,14852,10428,14812,10128,14765,9754,14712,9466,14764,13480,14764,13475,14766,13440,14766,13347,14769,13070,14786,12713,14816,12387,14844,11957,14860,11549,14868,11215,14855,10751,14825,10403,14782,10044,14729,9651,14666,9352,14599,9029,14967,12835,14966,12831,14963,12804,14954,12723,14936,12564,14917,12347,14900,11958,14886,11569,14878,11247,14859,10765,14828,10401,14784,10011,14727,9600,14660,9289,14586,8893,14508,8533,15111,12234,15110,12234,15104,12216,15092,12156,15067,12010,15028,11776,14981,11500,14942,11205,14902,10752,14861,10393,14812,9991,14752,9570,14682,9252,14603,8808,14519,8445,14431,8145,15209,11449,15208,11451,15202,11451,15190,11438,15163,11384,15117,11274,15055,10979,14994,10648,14932,10343,14871,9936,14803,9532,14729,9218,14645,8742,14556,8381,14461,8020,14365,7603,15273,10603,15272,10607,15267,10619,15256,10631,15231,10614,15182,10535,15118,10389,15042,10167,14963,9787,14883,9447,14800,9115,14710,8665,14615,8318,14514,7911,14411,7507,14279,7198,15314,9675,15313,9683,15309,9712,15298,9759,15277,9797,15229,9773,15166,9668,15084,9487,14995,9274,14898,8910,14800,8539,14697,8234,14590,7790,14479,7409,14367,7067,14178,6621,15337,8619,15337,8631,15333,8677,15325,8769,15305,8871,15264,8940,15202,8909,15119,8775,15022,8565,14916,8328,14804,8009,14688,7614,14569,7287,14448,6888,14321,6483,14088,6171,15350,7402,15350,7419,15347,7480,15340,7613,15322,7804,15287,7973,15229,8057,15148,8012,15046,7846,14933,7611,14810,7357,14682,7069,14552,6656,14421,6316,14251,5948,14007,5528,15356,5942,15356,5977,15353,6119,15348,6294,15332,6551,15302,6824,15249,7044,15171,7122,15070,7050,14949,6861,14818,6611,14679,6349,14538,6067,14398,5651,14189,5311,13935,4958,15359,4123,15359,4153,15356,4296,15353,4646,15338,5160,15311,5508,15263,5829,15188,6042,15088,6094,14966,6001,14826,5796,14678,5543,14527,5287,14377,4985,14133,4586,13869,4257,15360,1563,15360,1642,15358,2076,15354,2636,15341,3350,15317,4019,15273,4429,15203,4732,15105,4911,14981,4932,14836,4818,14679,4621,14517,4386,14359,4156,14083,3795,13808,3437,15360,122,15360,137,15358,285,15355,636,15344,1274,15322,2177,15281,2765,15215,3223,15120,3451,14995,3569,14846,3567,14681,3466,14511,3305,14344,3121,14037,2800,13753,2467,15360,0,15360,1,15359,21,15355,89,15346,253,15325,479,15287,796,15225,1148,15133,1492,15008,1749,14856,1882,14685,1886,14506,1783,14324,1608,13996,1398,13702,1183]),Ha=null;function I0(){return Ha===null&&(Ha=new es(R0,16,16,wn,la),Ha.name="DFG_LUT",Ha.minFilter=_t,Ha.magFilter=_t,Ha.wrapS=Da,Ha.wrapT=Da,Ha.generateMipmaps=!1,Ha.needsUpdate=!0),Ha}var Xo=class{constructor(e={}){let{canvas:t=bd(),context:a=null,depth:n=!0,stencil:s=!1,alpha:r=!1,antialias:o=!1,premultipliedAlpha:c=!0,preserveDrawingBuffer:h=!1,powerPreference:d="default",failIfMajorPerformanceCaveat:p=!1,reversedDepthBuffer:u=!1,outputBufferType:l=ta}=e;this.isWebGLRenderer=!0;let b;if(a!==null){if(typeof WebGLRenderingContext<"u"&&a instanceof WebGLRenderingContext)throw new Error("THREE.WebGLRenderer: WebGL 1 is not supported since r163.");b=a.getContextAttributes().alpha}else b=r;let g=l,f=new Set([ho,co,oo]),m=new Set([ta,ca,Ti,Hn,io,so]),M=new Uint32Array(4),w=new Int32Array(4),x={textures:[],min:[],max:[],resolution:[],intensity:[]},y=null,_=null,v=[],S=[],R=null;this.domElement=t,this.debug={checkShaderErrors:!0,diagnostics:{keywords:!1},onShaderError:null},this.autoClear=!0,this.autoClearColor=!0,this.autoClearDepth=!0,this.autoClearStencil=!0,this.sortObjects=!0,this.clippingPlanes=[],this.localClippingEnabled=!1,this.toneMapping=xa,this.toneMappingExposure=1,this.transmissionResolutionScale=1;let T=this,I=!1,D=null,P=null,L=null,B=null;this._outputColorSpace=Ht;let k=0,N=0,G=null,j=-1,W=null,te=new rt,ce=new rt,he=null,X=new Ge(0),ne=0,K=t.width,le=t.height,$=1,ue=null,Ue=null,Ie=new rt(0,0,K,le),Ke=new rt(0,0,K,le),ot=!1,ae=new mn,me=new Ir,fe=!1,Re=!1,Me=new dt,Xe=new z,De=new rt,$e={background:null,fog:null,environment:null,overrideMaterial:null,isScene:!0},nt=!1;function lt(){return G===null?$:1}let O=a;function Et(E,U){return t.getContext(E,U)}let et,bt,be,St,Oe,Ve,C,A,H,ie,ee,pe,xe,Z,Q,ge,Ce,F,Y,se,de,_e,we;try{let E={alpha:!0,depth:n,stencil:s,antialias:o,premultipliedAlpha:c,preserveDrawingBuffer:h,powerPreference:d,failIfMajorPerformanceCaveat:p};if("setAttribute"in t&&t.setAttribute("data-engine",`three.js r${"188"}`),t.addEventListener("webglcontextlost",Ye,!1),t.addEventListener("webglcontextrestored",Fe,!1),t.addEventListener("webglcontextcreationerror",Se,!1),O===null){let U="webgl2";if(O=Et(U,E),O===null)throw Et(U)?new Error("THREE.WebGLRenderer: Error creating WebGL context with your selected attributes."):new Error("THREE.WebGLRenderer: Error creating WebGL context.")}Be()}catch(E){throw t.removeEventListener("webglcontextlost",Ye,!1),t.removeEventListener("webglcontextrestored",Fe,!1),t.removeEventListener("webglcontextcreationerror",Se,!1),ze("WebGLRenderer: "+E.message),E}function Be(){et=new Bm(O),et.init(),de=new _0(O,et),bt=new Im(O,et,e,de),be=new y0(O,et),bt.reversedDepthBuffer&&u&&be.buffers.depth.setReversed(!0),P=O.createFramebuffer(),L=O.createFramebuffer(),B=O.createFramebuffer(),St=new Hm(O),Oe=new r0,Ve=new M0(O,et,be,Oe,bt,de,St),C=new zm(T),A=new Gu(O),_e=new Tm(O,A),H=new jm(O,A,St,_e),ie=new Wm(O,H,A,_e,St),F=new Vm(O,bt,Ve),Q=new Cm(Oe),ee=new s0(T,C,et,bt,_e,Q),pe=new E0(T,Oe),xe=new c0,Z=new b0(et),Ce=new Em(T,C,be,ie,b,c),ge=new v0(T,ie,bt),we=new T0(O,St,bt,be),Y=new Rm(O,et,St),se=new Gm(O,et,St),St.programs=ee.programs,T.capabilities=bt,T.extensions=et,T.properties=Oe,T.renderLists=xe,T.shadowMap=ge,T.state=be,T.info=St}g!==ta&&(R=new Xm(g,t.width,t.height,o,n,s));let re=new Gh(T,O);this.xr=re,this.getContext=function(){return O},this.getContextAttributes=function(){return O.getContextAttributes()},this.forceContextLoss=function(){let E=et.get("WEBGL_lose_context");E&&E.loseContext()},this.forceContextRestore=function(){let E=et.get("WEBGL_lose_context");E&&E.restoreContext()},this.getPixelRatio=function(){return $},this.setPixelRatio=function(E){E===void 0||E===$||($=E,this.setSize(K,le,!1))},this.getSize=function(E){return E.set(K,le)},this.setSize=function(E,U,J=!0){if(re.isPresenting){je("WebGLRenderer: Can't change size while VR device is presenting.");return}K=E,le=U,t.width=Math.floor(E*$),t.height=Math.floor(U*$),J===!0&&(t.style.width=E+"px",t.style.height=U+"px"),R!==null&&R.setSize(t.width,t.height),this.setViewport(0,0,E,U)},this.getDrawingBufferSize=function(E){return E.set(K*$,le*$).floor()},this.setDrawingBufferSize=function(E,U,J){K=E,le=U,$=J,t.width=Math.floor(E*J),t.height=Math.floor(U*J),R!==null&&R.setSize(t.width,t.height),this.setViewport(0,0,E,U)},this.setEffects=function(E){if(g===ta){ze("WebGLRenderer: setEffects() requires outputBufferType set to HalfFloatType or FloatType.");return}if(E){for(let U=0;U<E.length;U++)if(E[U].isOutputPass===!0){je("WebGLRenderer: OutputPass is not needed in setEffects(). Tone mapping and color space conversion are applied automatically.");break}}R.setEffects(E||[])},this.getCurrentViewport=function(E){return E.copy(te)},this.getViewport=function(E){return E.copy(Ie)},this.setViewport=function(E,U,J,V){E.isVector4?Ie.set(E.x,E.y,E.z,E.w):Ie.set(E,U,J,V),be.viewport(te.copy(Ie).multiplyScalar(lt()).round())},this.getScissor=function(E){return E.copy(Ke)},this.setScissor=function(E,U,J,V){E.isVector4?Ke.set(E.x,E.y,E.z,E.w):Ke.set(E,U,J,V),be.scissor(ce.copy(Ke).multiplyScalar(lt()).round())},this.getScissorTest=function(){return ot},this.setScissorTest=function(E){be.setScissorTest(ot=E)},this.setOpaqueSort=function(E){ue=E},this.setTransparentSort=function(E){Ue=E},this.getClearColor=function(E){return E.copy(Ce.getClearColor())},this.setClearColor=function(){Ce.setClearColor(...arguments)},this.getClearAlpha=function(){return Ce.getClearAlpha()},this.setClearAlpha=function(){Ce.setClearAlpha(...arguments)},this.clear=function(E=!0,U=!0,J=!0){let V=0;if(E){let q=!1;if(G!==null){let ve=G.texture.format;q=f.has(ve)}if(q){let ve=G.texture.type,ke=m.has(ve),ye=Ce.getClearColor(),Ee=Ce.getClearAlpha(),Le=ye.r,He=ye.g,it=ye.b;ke?(M[0]=Le,M[1]=He,M[2]=it,M[3]=Ee,O.clearBufferuiv(O.COLOR,0,M)):(w[0]=Le,w[1]=He,w[2]=it,w[3]=Ee,O.clearBufferiv(O.COLOR,0,w))}else V|=O.COLOR_BUFFER_BIT}U&&(V|=O.DEPTH_BUFFER_BIT,this.state.buffers.depth.setMask(!0)),J&&(V|=O.STENCIL_BUFFER_BIT,this.state.buffers.stencil.setMask(4294967295)),V!==0&&O.clear(V)},this.clearColor=function(){this.clear(!0,!1,!1)},this.clearDepth=function(){this.clear(!1,!0,!1)},this.clearStencil=function(){this.clear(!1,!1,!0)},this.setNodesHandler=function(E){E.setRenderer(this),D=E},this.dispose=function(){t.removeEventListener("webglcontextlost",Ye,!1),t.removeEventListener("webglcontextrestored",Fe,!1),t.removeEventListener("webglcontextcreationerror",Se,!1),R!==null&&R.dispose(),Ce.dispose(),xe.dispose(),Z.dispose(),Ve.dispose(),Oe.dispose(),C.dispose(),ie.dispose(),H.dispose(),_e.dispose(),we.dispose(),ee.dispose(),re.dispose(),re.removeEventListener("sessionstart",Yh),re.removeEventListener("sessionend",Zh),Tn.stop()};function Ye(E){E.preventDefault(),Ah("WebGLRenderer: Context Lost."),I=!0}function Fe(){Ah("WebGLRenderer: Context Restored."),I=!1;let E=St.autoReset,U=ge.enabled,J=ge.autoUpdate,V=ge.needsUpdate,q=ge.type;Be(),St.autoReset=E,ge.enabled=U,ge.autoUpdate=J,ge.needsUpdate=V,ge.type=q}function Se(E){ze("WebGLRenderer: A WebGL context could not be created. Reason: ",E.statusMessage)}function Ze(E){let U=E.target;U.removeEventListener("dispose",Ze),Tt(U)}function Tt(E){Ma(E),Oe.remove(E)}function Ma(E){let U=Oe.get(E).programs;U!==void 0&&(U.forEach(function(J){ee.releaseProgram(J)}),(E.isShaderMaterial||E.isNodeMaterial)&&ee.releaseShaderCache(E))}this.renderBufferDirect=function(E,U,J,V,q,ve){U===null&&(U=$e);let ke=q.isMesh&&q.matrixWorld.determinantAffine()<0,ye=Ef(E,U,J,V,q);be.setMaterial(V,ke);let Ee=J.index,Le=1;if(V.wireframe===!0){if(Ee=H.getWireframeAttribute(J),Ee===void 0)return;Le=2}let He=J.drawRange,it=J.attributes.position,Ne=He.start*Le,tt=(He.start+He.count)*Le;ve!==null&&(Ne=Math.max(Ne,ve.start*Le),tt=Math.min(tt,(ve.start+ve.count)*Le)),Ee!==null?(Ne=Math.max(Ne,0),tt=Math.min(tt,Ee.count)):it!=null&&(Ne=Math.max(Ne,0),tt=Math.min(tt,it.count));let At=tt-Ne;if(At<0||At===1/0)return;_e.setup(q,V,ye,J,Ee);let mt,pt=Y;if(Ee!==null&&(mt=A.get(Ee),pt=se,pt.setIndex(mt)),q.isMesh)V.wireframe===!0?(be.setLineWidth(V.wireframeLinewidth*lt()),pt.setMode(O.LINES)):pt.setMode(O.TRIANGLES);else if(q.isLine){let qt=V.linewidth;qt===void 0&&(qt=1),be.setLineWidth(qt*lt()),q.isLineSegments?pt.setMode(O.LINES):q.isLineLoop?pt.setMode(O.LINE_LOOP):pt.setMode(O.LINE_STRIP)}else q.isPoints?pt.setMode(O.POINTS):q.isSprite&&pt.setMode(O.TRIANGLES);if(q.isBatchedMesh)if(et.get("WEBGL_multi_draw"))pt.renderMultiDraw(q._multiDrawStarts,q._multiDrawCounts,q._multiDrawCount);else{let qt=q._multiDrawStarts,Pe=q._multiDrawCounts,Zt=q._multiDrawCount,ft=Ee?A.get(Ee).bytesPerElement:1,Rn=Oe.get(V).currentProgram.getUniforms();for(let Xt=0;Xt<Zt;Xt++)Rn.setValue(O,"_gl_DrawID",Xt),pt.render(qt[Xt]/ft,Pe[Xt])}else if(q.isInstancedMesh)pt.renderInstances(Ne,At,q.count);else if(J.isInstancedBufferGeometry){let qt=J._maxInstanceCount!==void 0?J._maxInstanceCount:1/0,Pe=Math.min(J.instanceCount,qt);pt.renderInstances(Ne,At,Pe)}else pt.render(Ne,At)};function Kh(E,U,J,V){D!==null&&E.isNodeMaterial&&D.setObject(V,E),fe===!0&&Q.setState(E,J,!1),E.transparent===!0&&E.side===jt&&E.forceSinglePass===!1?(E.side=Wt,E.needsUpdate=!0,Li(E,U,V),E.side=yn,E.needsUpdate=!0,Li(E,U,V),E.side=jt):Li(E,U,V)}this.compile=function(E,U,J=null){J===null&&(J=E),D!==null&&D.renderStart(E,U,J),_=Z.get(J),_.init(U),S.push(_),J.traverseVisible(function(q){q.isLight&&q.layers.test(U.layers)&&(_.pushLight(q),q.castShadow&&_.pushShadow(q))}),E!==J&&E.traverseVisible(function(q){q.isLight&&q.layers.test(U.layers)&&(_.pushLight(q),q.castShadow&&_.pushShadow(q))}),_.setupLights(),D!==null&&D.updateLights(_.state.lightsArray),Re=this.localClippingEnabled,fe=Q.init(this.clippingPlanes,Re),fe===!0&&Q.setGlobalState(this.clippingPlanes,U),D!==null&&ge.render(_.state.shadowsArray,J,U);let V=new Set;return E.traverse(function(q){if(!(q.isMesh||q.isPoints||q.isLine||q.isSprite))return;let ve=q.material;if(ve)if(Array.isArray(ve))for(let ke=0;ke<ve.length;ke++){let ye=ve[ke];Kh(ye,J,U,q),V.add(ye)}else Kh(ve,J,U,q),V.add(ve)}),_=S.pop(),D!==null&&D.renderEnd(),V},this.compileAsync=function(E,U,J=null){let V=this.compile(E,U,J);return new Promise(q=>{function ve(){if(V.forEach(function(ke){let Ee=Oe.get(ke).currentProgram;(Ee===void 0||Ee.isReady())&&V.delete(ke)}),V.size===0){q(E);return}setTimeout(ve,10)}et.get("KHR_parallel_shader_compile")!==null?ve():setTimeout(ve,10)})};let mc=null;function Sf(E){mc&&mc(E)}function Yh(){Tn.stop()}function Zh(){Tn.start()}let Tn=new Xd;Tn.setAnimationLoop(Sf),typeof self<"u"&&Tn.setContext(self),this.setAnimationLoop=function(E){mc=E,re.setAnimationLoop(E),E===null?Tn.stop():Tn.start()},re.addEventListener("sessionstart",Yh),re.addEventListener("sessionend",Zh),this.render=function(E,U){if(U!==void 0&&U.isCamera!==!0){ze("WebGLRenderer.render: camera is not an instance of THREE.Camera.");return}if(I===!0)return;D!==null&&D.renderStart(E,U);let J=re.enabled===!0&&re.isPresenting===!0,V=R!==null&&(G===null||J)&&R.begin(T,G);if(E.matrixWorldAutoUpdate===!0&&E.updateMatrixWorld(),U.parent===null&&U.matrixWorldAutoUpdate===!0&&U.updateMatrixWorld(),re.enabled===!0&&re.isPresenting===!0&&(R===null||R.isCompositing()===!1)&&(re.cameraAutoUpdate===!0&&re.updateCamera(U),U=re.getCamera()),E.isScene===!0&&E.onBeforeRender(T,E,U,G),_=Z.get(E,S.length),_.init(U),_.state.textureUnits=Ve.getTextureUnits(),S.push(_),Me.multiplyMatrices(U.projectionMatrix,U.matrixWorldInverse),U.isArrayCamera?me.setFromArrayCamera(U):ae.setFromProjectionMatrix(Me,pa,U.reversedDepth),Re=this.localClippingEnabled,fe=Q.init(this.clippingPlanes,Re),y=xe.get(E,v.length),y.init(),v.push(y),this.info.render.frame++,re.enabled===!0&&re.isPresenting===!0){let ke=T.xr.getDepthSensingMesh();ke!==null&&gc(ke,U,-1/0,T.sortObjects)}gc(E,U,0,T.sortObjects),y.finish(),D!==null&&D.updateLights(_.state.lightsArray),T.sortObjects===!0&&y.sort(ue,Ue),nt=re.enabled===!1||re.isPresenting===!1||re.hasDepthSensing()===!1,nt&&Ce.addToRenderList(y,E),this.info.autoReset===!0&&this.info.reset(),fe===!0&&Q.beginShadows();let q=_.state.shadowsArray;if(ge.render(q,E,U),fe===!0&&Q.endShadows(),(V&&R.hasRenderPass())===!1){let ke=y.opaque,ye=y.transmissive;if(_.setupLights(),U.isArrayCamera){let Ee=U.cameras;if(ye.length>0)for(let Le=0,He=Ee.length;Le<He;Le++){let it=Ee[Le];$h(ke,ye,E,it)}nt&&Ce.render(E);for(let Le=0,He=Ee.length;Le<He;Le++){let it=Ee[Le];Qh(y,E,it,it.viewport)}}else ye.length>0&&$h(ke,ye,E,U),nt&&Ce.render(E),Qh(y,E,U)}G!==null&&N===0&&(Ve.updateMultisampleRenderTarget(G),Ve.updateRenderTargetMipmap(G)),V&&R.end(T),E.isScene===!0&&E.onAfterRender(T,E,U),_e.resetDefaultState(),j=-1,W=null,S.pop(),S.length>0?(_=S[S.length-1],Ve.setTextureUnits(_.state.textureUnits),fe===!0&&Q.setGlobalState(T.clippingPlanes,_.state.camera)):_=null,v.pop(),v.length>0?y=v[v.length-1]:y=null,D!==null&&D.renderEnd()};function gc(E,U,J,V){if(E.visible===!1)return;if(E.layers.test(U.layers)){if(E.isGroup)J=E.renderOrder;else if(E.isLOD)E.autoUpdate===!0&&E.update(U);else if(E.isLight)_.pushLight(E),E.castShadow&&_.pushShadow(E);else if(E.isSprite){let ke=U.isArrayCamera?me:ae;if(!E.frustumCulled||E.intersectsFrustum(ke)){V&&De.setFromMatrixPosition(E.matrixWorld).applyMatrix4(Me);let ye=ie.update(E),Ee=E.material;Ee.visible&&y.push(E,ye,Ee,J,De.z,null,U)}}else if(E.isMesh||E.isLine||E.isPoints){let ke=U.isArrayCamera?me:ae;if(!E.frustumCulled||E.intersectsFrustum(ke)){let ye=ie.update(E),Ee=E.material;if(V&&(E.boundingSphere!==void 0?(E.boundingSphere===null&&E.computeBoundingSphere(),De.copy(E.boundingSphere.center)):(ye.boundingSphere===null&&ye.computeBoundingSphere(),De.copy(ye.boundingSphere.center)),De.applyMatrix4(E.matrixWorld).applyMatrix4(Me)),Array.isArray(Ee)){let Le=ye.groups;for(let He=0,it=Le.length;He<it;He++){let Ne=Le[He],tt=Ee[Ne.materialIndex];tt&&tt.visible&&y.push(E,ye,tt,J,De.z,Ne,U)}}else Ee.visible&&y.push(E,ye,Ee,J,De.z,null,U)}}}let ve=E.children;for(let ke=0,ye=ve.length;ke<ye;ke++)gc(ve[ke],U,J,V)}function Qh(E,U,J,V){let{opaque:q,transmissive:ve,transparent:ke}=E;_.setupLightsView(J),fe===!0&&Q.setGlobalState(T.clippingPlanes,J),V&&be.viewport(te.copy(V)),q.length>0&&Os(q,U,J),ve.length>0&&Os(ve,U,J),ke.length>0&&Os(ke,U,J),be.buffers.depth.setTest(!0),be.buffers.depth.setMask(!0),be.buffers.color.setMask(!0),be.setPolygonOffset(!1)}function $h(E,U,J,V){if((J.isScene===!0?J.overrideMaterial:null)!==null)return;if(_.state.transmissionRenderTarget[V.id]===void 0){let Ne=et.has("EXT_color_buffer_half_float")||et.has("EXT_color_buffer_float");_.state.transmissionRenderTarget[V.id]=new Bt(1,1,{generateMipmaps:!0,type:Ne?la:ta,minFilter:ka,samples:Math.max(4,bt.samples),stencilBuffer:s,resolveDepthBuffer:!1,resolveStencilBuffer:!1,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,colorSpace:st.workingColorSpace})}let ve=_.state.transmissionRenderTarget[V.id],ke=V.viewport||te;ve.setSize(ke.z*T.transmissionResolutionScale,ke.w*T.transmissionResolutionScale);let ye=T.getRenderTarget(),Ee=T.getActiveCubeFace(),Le=T.getActiveMipmapLevel();T.setRenderTarget(ve),T.getClearColor(X),ne=T.getClearAlpha(),ne<1&&T.setClearColor(16777215,.5),T.clear(),nt&&Ce.render(J);let He=T.toneMapping;T.toneMapping=xa;let it=V.viewport;if(V.viewport!==void 0&&(V.viewport=void 0),_.setupLightsView(V),fe===!0&&Q.setGlobalState(T.clippingPlanes,V),Os(E,J,V),Ve.updateMultisampleRenderTarget(ve),Ve.updateRenderTargetMipmap(ve),et.has("WEBGL_multisampled_render_to_texture")===!1){let Ne=!1;for(let tt=0,At=U.length;tt<At;tt++){let mt=U[tt],{object:pt,geometry:qt,material:Pe,group:Zt}=mt;if(Pe.side===jt&&pt.layers.test(V.layers)){let ft=Pe.side;Pe.side=Wt,Pe.needsUpdate=!0,el(pt,J,V,qt,Pe,Zt),Pe.side=ft,Pe.needsUpdate=!0,Ne=!0}}Ne===!0&&(Ve.updateMultisampleRenderTarget(ve),Ve.updateRenderTargetMipmap(ve))}T.setRenderTarget(ye,Ee,Le),T.setClearColor(X,ne),it!==void 0&&(V.viewport=it),T.toneMapping=He}function Os(E,U,J){let V=U.isScene===!0?U.overrideMaterial:null;for(let q=0,ve=E.length;q<ve;q++){let ke=E[q],{object:ye,geometry:Ee,group:Le}=ke,He=ke.material;He.allowOverride===!0&&V!==null&&(He=V),ye.layers.test(J.layers)&&el(ye,U,J,Ee,He,Le)}}function el(E,U,J,V,q,ve){D!==null&&q.isNodeMaterial&&D.setObject(E,q),E.onBeforeRender(T,U,J,V,q,ve),E.modelViewMatrix.multiplyMatrices(J.matrixWorldInverse,E.matrixWorld),E.normalMatrix.getNormalMatrix(E.modelViewMatrix),q.onBeforeRender(T,U,J,V,E,ve),q.transparent===!0&&q.side===jt&&q.forceSinglePass===!1?(q.side=Wt,q.needsUpdate=!0,T.renderBufferDirect(J,U,V,q,E,ve),q.side=yn,q.needsUpdate=!0,T.renderBufferDirect(J,U,V,q,E,ve),q.side=jt):T.renderBufferDirect(J,U,V,q,E,ve),E.onAfterRender(T,U,J,V,q,ve)}function tl(E){let U=0;for(let J of E)J.texture!==null&&U++;return U}function Li(E,U,J){U.isScene!==!0&&(U=$e);let V=Oe.get(E),q=_.state.lights,ve=_.state.shadowsArray,ke=q.state.version,ye=ee.getParameters(E,q.state,ve,U,J,_.state.lightProbeGridArray),Ee=ee.getProgramCacheKey(ye),Le=V.programs;V.environment=E.isMeshStandardMaterial||E.isMeshLambertMaterial||E.isMeshPhongMaterial?U.environment:null,V.fog=U.fog;let He=E.isMeshStandardMaterial||E.isMeshLambertMaterial&&!E.envMap||E.isMeshPhongMaterial&&!E.envMap;V.envMap=C.get(E.envMap||V.environment,He),V.envMapRotation=V.environment!==null&&E.envMap===null?U.environmentRotation:E.envMapRotation,Le===void 0&&(E.addEventListener("dispose",Ze),Le=new Map,V.programs=Le,V.programVariants=new Map);let it=Le.get(Ee);if(it!==void 0){if(V.currentProgram===it&&V.lightsStateVersion===ke)return nl(E,ye),it}else ye.uniforms=ee.getUniforms(E),D!==null&&E.isNodeMaterial&&D.build(E,J,ye),E.onBeforeCompile(ye,T),it=ee.acquireProgram(ye,Ee),Le.set(Ee,it),V.uniforms=ye.uniforms;let Ne=V.uniforms;return(!E.isShaderMaterial&&!E.isRawShaderMaterial||E.clipping===!0)&&(Ne.clippingPlanes=Q.uniform),nl(E,ye),V.needsLights=Rf(E),V.lightsStateVersion=ke,V.needsLights&&(Ne.ambientLightColor.value=q.state.ambient,Ne.sunLights.value=q.state.sun,Ne.sunLightShadows.value=q.state.sunShadow,Ne.directionalLights.value=q.state.directional,Ne.directionalLightShadows.value=q.state.directionalShadow,Ne.spotLights.value=q.state.spot,Ne.spotLightShadows.value=q.state.spotShadow,Ne.rectAreaLights.value=q.state.rectArea,Ne.ltc_1.value=q.state.rectAreaLTC1,Ne.ltc_2.value=q.state.rectAreaLTC2,Ne.pointLights.value=q.state.point,Ne.pointLightShadows.value=q.state.pointShadow,Ne.hemisphereLights.value=q.state.hemi,Ne.sunShadowMatrix.value=q.state.sunShadowMatrix,Ne.sunShadowCascade.value=q.state.sunShadowCascade,Ne.directionalShadowMatrix.value=q.state.directionalShadowMatrix,Ne.spotLightMatrix.value=q.state.spotLightMatrix,Ne.spotLightMap.value=q.state.spotLightMap,Ne.pointShadowMatrix.value=q.state.pointShadowMatrix),V.numLightProbeGrids=tl(_.state.lightProbeGridArray),V.currentProgram=it,V.uniformsList=null,it}function Af(E,U,J,V,q){let ve=Oe.get(E),ke=ve.currentProgram.id+","+V+","+q,ye=ve.programVariants.get(ke);return ye===void 0?(ye=Li(E,U,J),ve.programVariants.set(ke,ye)):(ve.currentProgram=ye,ve.uniformsList=null,ve.outputColorSpace=V,ve.toneMapping=q),ye}function al(E){if(E.uniformsList===null){let U=E.currentProgram.getUniforms();E.uniformsList=Ci.seqWithValue(U.seq,E.uniforms)}return E.uniformsList}function nl(E,U){let J=Oe.get(E);J.outputColorSpace=U.outputColorSpace,J.batching=U.batching,J.batchingColor=U.batchingColor,J.instancing=U.instancing,J.instancingColor=U.instancingColor,J.instancingMorph=U.instancingMorph,J.skinning=U.skinning,J.morphTargets=U.morphTargets,J.morphNormals=U.morphNormals,J.morphColors=U.morphColors,J.morphTargetsCount=U.morphTargetsCount,J.numClippingPlanes=U.numClippingPlanes,J.numIntersection=U.numClipIntersection,J.vertexAlphas=U.vertexAlphas,J.vertexTangents=U.vertexTangents,J.toneMapping=U.toneMapping}function Ef(E,U,J,V,q){U.isScene!==!0&&(U=$e),Ve.resetTextureUnits();let ve=U.fog,ke=V.isMeshStandardMaterial||V.isMeshLambertMaterial||V.isMeshPhongMaterial?U.environment:null,ye=G===null?T.outputColorSpace:G.isXRRenderTarget===!0?G.texture.colorSpace:st.workingColorSpace,Ee=V.isMeshStandardMaterial||V.isMeshLambertMaterial&&!V.envMap||V.isMeshPhongMaterial&&!V.envMap,Le=C.get(V.envMap||ke,Ee),He=V.vertexColors===!0&&!!J.attributes.color&&J.attributes.color.itemSize===4,it=!!J.attributes.tangent&&(!!V.normalMap||V.anisotropy>0),Ne=!!J.morphAttributes.position,tt=!!J.morphAttributes.normal,At=!!J.morphAttributes.color,mt=xa;V.toneMapped&&(G===null||G.isXRRenderTarget===!0)&&(mt=T.toneMapping);let pt=J.morphAttributes.position||J.morphAttributes.normal||J.morphAttributes.color,qt=pt!==void 0?pt.length:0,Pe=Oe.get(V),Zt=_.state.lights;if(fe===!0&&(Re===!0||E!==W)){let vt=E===W&&V.id===j;Q.setState(V,E,vt)}let ft=!1,Rn=!1;V.version===Pe.__version?Pe.needsLights&&Pe.lightsStateVersion!==Zt.state.version||q.isBatchedMesh&&Pe.batching===!1||!q.isBatchedMesh&&Pe.batching===!0||q.isBatchedMesh&&Pe.batchingColor===!0&&q._colorsTexture===null||q.isBatchedMesh&&Pe.batchingColor===!1&&q._colorsTexture!==null||q.isInstancedMesh&&Pe.instancing===!1||!q.isInstancedMesh&&Pe.instancing===!0||q.isSkinnedMesh&&Pe.skinning===!1||!q.isSkinnedMesh&&Pe.skinning===!0||q.isInstancedMesh&&Pe.instancingColor===!0&&q.instanceColor===null||q.isInstancedMesh&&Pe.instancingColor===!1&&q.instanceColor!==null||q.isInstancedMesh&&Pe.instancingMorph===!0&&q.morphTexture===null||q.isInstancedMesh&&Pe.instancingMorph===!1&&q.morphTexture!==null||Pe.envMap!==Le||V.fog===!0&&Pe.fog!==ve||Pe.numClippingPlanes!==void 0&&(Pe.numClippingPlanes!==Q.numPlanes||Pe.numIntersection!==Q.numIntersection)||Pe.vertexAlphas!==He||Pe.vertexTangents!==it||Pe.morphTargets!==Ne||Pe.morphNormals!==tt||Pe.morphColors!==At||Pe.morphTargetsCount!==qt||Pe.numLightProbeGrids!==tl(_.state.lightProbeGridArray)?ft=!0:(Pe.outputColorSpace!==ye||Pe.toneMapping!==mt)&&(Rn=!0):(ft=!0,Pe.__version=V.version);let Xt=Pe.currentProgram;(ft===!0||Rn===!0)&&(Xt=Rn===!0?Af(V,U,q,ye,mt):Li(V,U,q),D&&V.isNodeMaterial&&D.onUpdateProgram(V,Xt,Pe));let zs=!1,ln=!1,In=!1,ht=Xt.getUniforms(),Ot=Pe.uniforms;if(be.useProgram(Xt.program)&&(zs=!0,ln=!0,In=!0),V.id!==j&&(j=V.id,ln=!0),zs||W!==E){be.buffers.depth.getReversed()&&E.reversedDepth!==!0&&(E._reversedDepth=!0,E.updateProjectionMatrix()),ht.setValue(O,"projectionMatrix",E.projectionMatrix),ht.setValue(O,"viewMatrix",E.matrixWorldInverse);let Pt=ht.map.cameraPosition;Pt!==void 0&&Pt.setValue(O,Xe.setFromMatrixPosition(E.matrixWorld)),bt.logarithmicDepthBuffer&&ht.setValue(O,"logDepthBufFC",2/(Math.log(E.far+1)/Math.LN2)),(V.isMeshPhongMaterial||V.isMeshToonMaterial||V.isMeshLambertMaterial||V.isMeshBasicMaterial||V.isMeshStandardMaterial||V.isShaderMaterial)&&ht.setValue(O,"isOrthographic",E.isOrthographicCamera===!0),W!==E&&(W=E,ln=!0,In=!0)}if(Pe.needsLights&&(Zt.state.sunShadowMap.length>0&&ht.setValue(O,"sunShadowMap",Zt.state.sunShadowMap,Ve),Zt.state.directionalShadowMap.length>0&&ht.setValue(O,"directionalShadowMap",Zt.state.directionalShadowMap,Ve),Zt.state.spotShadowMap.length>0&&ht.setValue(O,"spotShadowMap",Zt.state.spotShadowMap,Ve),Zt.state.pointShadowMap.length>0&&ht.setValue(O,"pointShadowMap",Zt.state.pointShadowMap,Ve)),q.isSkinnedMesh){ht.setOptional(O,q,"bindMatrix"),ht.setOptional(O,q,"bindMatrixInverse");let vt=q.skeleton;vt&&(vt.boneTexture===null&&vt.computeBoneTexture(),ht.setValue(O,"boneTexture",vt.boneTexture,Ve))}q.isBatchedMesh&&(ht.setOptional(O,q,"batchingTexture"),ht.setValue(O,"batchingTexture",q._matricesTexture,Ve),ht.setOptional(O,q,"batchingIdTexture"),ht.setValue(O,"batchingIdTexture",q._indirectTexture,Ve),ht.setOptional(O,q,"batchingColorTexture"),q._colorsTexture!==null&&ht.setValue(O,"batchingColorTexture",q._colorsTexture,Ve));let _a=J.morphAttributes;if((_a.position!==void 0||_a.normal!==void 0||_a.color!==void 0)&&F.update(q,J,Xt),(ln||Pe.receiveShadow!==q.receiveShadow)&&(Pe.receiveShadow=q.receiveShadow,ht.setValue(O,"receiveShadow",q.receiveShadow)),(V.isMeshStandardMaterial||V.isMeshLambertMaterial||V.isMeshPhongMaterial)&&V.envMap===null&&U.environment!==null&&(Ot.envMapIntensity.value=U.environmentIntensity),Ot.dfgLUT!==void 0&&(Ot.dfgLUT.value=I0()),ln){if(ht.setValue(O,"toneMappingExposure",T.toneMappingExposure),Pe.needsLights&&Tf(Ot,In),ve&&V.fog===!0&&pe.refreshFogUniforms(Ot,ve),pe.refreshMaterialUniforms(Ot,V,$,le,_.state.transmissionRenderTarget[E.id]),Pe.needsLights&&Pe.numLightProbeGrids>0){let vt=x,Pt=0;for(let Pa of _.state.lightProbeGridArray)Pa.texture!==null&&(vt.textures[Pt]=Pa.texture,vt.min[Pt]=Pa.boundingBox.min,vt.max[Pt]=Pa.boundingBox.max,vt.resolution[Pt]=Pa.resolution,vt.intensity[Pt]=Pa.intensity,Pt++);for(let Pa in vt)vt[Pa].length=Pt;Ot.probesSH.value=vt.textures,Ot.probesMin.value=vt.min,Ot.probesMax.value=vt.max,Ot.probesResolution.value=vt.resolution,Ot.probesIntensity.value=vt.intensity}Ci.upload(O,al(Pe),Ot,Ve)}if(V.isShaderMaterial&&V.uniformsNeedUpdate===!0&&(Ci.upload(O,al(Pe),Ot,Ve),V.uniformsNeedUpdate=!1),V.isSpriteMaterial&&ht.setValue(O,"center",q.center),ht.setValue(O,"modelViewMatrix",q.modelViewMatrix),ht.setValue(O,"normalMatrix",q.normalMatrix),ht.setValue(O,"modelMatrix",q.matrixWorld),V.uniformsGroups!==void 0){let vt=V.uniformsGroups;for(let Pt=0,Pa=vt.length;Pt<Pa;Pt++){let sl=vt[Pt];we.update(sl,Xt),we.bind(sl,Xt)}}return Xt}function Tf(E,U){E.ambientLightColor.needsUpdate=U,E.sunLights.needsUpdate=U,E.sunLightShadows.needsUpdate=U,E.directionalLights.needsUpdate=U,E.directionalLightShadows.needsUpdate=U,E.pointLights.needsUpdate=U,E.pointLightShadows.needsUpdate=U,E.spotLights.needsUpdate=U,E.spotLightShadows.needsUpdate=U,E.rectAreaLights.needsUpdate=U,E.hemisphereLights.needsUpdate=U}function Rf(E){return E.isMeshLambertMaterial||E.isMeshToonMaterial||E.isMeshPhongMaterial||E.isMeshStandardMaterial||E.isShadowMaterial||E.isShaderMaterial&&E.lights===!0}this.getActiveCubeFace=function(){return k},this.getActiveMipmapLevel=function(){return N},this.getRenderTarget=function(){return G},this.setRenderTargetTextures=function(E,U,J){let V=Oe.get(E);V.__autoAllocateDepthBuffer=E.resolveDepthBuffer===!1,V.__autoAllocateDepthBuffer===!1&&(V.__useRenderToTexture=!1),Oe.get(E.texture).__webglTexture=U,Oe.get(E.depthTexture).__webglTexture=V.__autoAllocateDepthBuffer?void 0:J,V.__hasExternalTextures=!0},this.setRenderTargetFramebuffer=function(E,U){let J=Oe.get(E);J.__webglFramebuffer=U,J.__useDefaultFramebuffer=U===void 0},this.setRenderTarget=function(E,U=0,J=0){G=E,k=U,N=J;let V=null,q=!1,ve=!1;if(E){let ye=Oe.get(E);if(ye.__useDefaultFramebuffer!==void 0){be.bindFramebuffer(O.FRAMEBUFFER,ye.__webglFramebuffer),te.copy(E.viewport),ce.copy(E.scissor),he=E.scissorTest,be.viewport(te),be.scissor(ce),be.setScissorTest(he),j=-1;return}else if(ye.__webglFramebuffer===void 0)Ve.setupRenderTarget(E);else if(ye.__hasExternalTextures)Ve.rebindTextures(E,Oe.get(E.texture).__webglTexture,Oe.get(E.depthTexture).__webglTexture);else if(E.depthBuffer){let He=E.depthTexture;if(ye.__boundDepthTexture!==He){if(He!==null&&Oe.has(He)&&(E.width!==He.image.width||E.height!==He.image.height))throw new Error("THREE.WebGLRenderer: Attached DepthTexture is initialized to the incorrect size.");Ve.setupDepthRenderbuffer(E)}}let Ee=E.texture;(Ee.isData3DTexture||Ee.isDataArrayTexture||Ee.isCompressedArrayTexture)&&(ve=!0);let Le=Oe.get(E).__webglFramebuffer;E.isWebGLCubeRenderTarget?(Array.isArray(Le[U])?V=Le[U][J]:V=Le[U],q=!0):E.samples>0&&Ve.useMultisampledRTT(E)===!1?V=Oe.get(E).__webglMultisampledFramebuffer:Array.isArray(Le)?V=Le[J]:V=Le,te.copy(E.viewport),ce.copy(E.scissor),he=E.scissorTest}else te.copy(Ie).multiplyScalar($).round(),ce.copy(Ke).multiplyScalar($).round(),he=ot;if(J!==0&&(V=P),be.bindFramebuffer(O.FRAMEBUFFER,V)&&be.drawBuffers(E,V),be.viewport(te),be.scissor(ce),be.setScissorTest(he),q){let ye=Oe.get(E.texture);O.framebufferTexture2D(O.FRAMEBUFFER,O.COLOR_ATTACHMENT0,O.TEXTURE_CUBE_MAP_POSITIVE_X+U,ye.__webglTexture,J)}else if(ve){let ye=U;for(let Ee=0;Ee<E.textures.length;Ee++){let Le=Oe.get(E.textures[Ee]);O.framebufferTextureLayer(O.FRAMEBUFFER,O.COLOR_ATTACHMENT0+Ee,Le.__webglTexture,J,ye)}}else if(E!==null&&J!==0){let ye=Oe.get(E.texture);O.framebufferTexture2D(O.FRAMEBUFFER,O.COLOR_ATTACHMENT0,O.TEXTURE_2D,ye.__webglTexture,J)}j=-1};function il(E){let U=Oe.get(E);return(U.__readFormat!==E.format||U.__readType!==E.type)&&(U.__readFormat=E.format,U.__readType=E.type,U.__formatReadable=bt.textureFormatReadable(E.format),U.__typeReadable=bt.textureTypeReadable(E.type)),U}this.readRenderTargetPixels=function(E,U,J,V,q,ve,ke,ye=0){if(!(E&&E.isWebGLRenderTarget)){ze("WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");return}let Ee=Oe.get(E).__webglFramebuffer;if(E.isWebGLCubeRenderTarget&&ke!==void 0&&(Ee=Ee[ke]),Array.isArray(Ee)&&(Ee=Ee[0]),Ee){let Le=be.getBoundFramebuffer(O.READ_FRAMEBUFFER);be.bindFramebuffer(O.READ_FRAMEBUFFER,Ee);try{let He=E.textures[ye],it=He.format,Ne=He.type;E.textures.length>1&&O.readBuffer(O.COLOR_ATTACHMENT0+ye);let tt=il(He);if(tt.__formatReadable===!1){ze("WebGLRenderer.readRenderTargetPixels: renderTarget is not in RGBA or implementation defined format.");return}if(tt.__typeReadable===!1){ze("WebGLRenderer.readRenderTargetPixels: renderTarget is not in UnsignedByteType or implementation defined type.");return}U>=0&&U<=E.width-V&&J>=0&&J<=E.height-q&&O.readPixels(U,J,V,q,de.convert(it),de.convert(Ne),ve)}finally{be.bindFramebuffer(O.READ_FRAMEBUFFER,Le)}}},this.readRenderTargetPixelsAsync=async function(E,U,J,V,q,ve,ke,ye=0){if(!(E&&E.isWebGLRenderTarget))throw new Error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");let Ee=Oe.get(E).__webglFramebuffer;if(E.isWebGLCubeRenderTarget&&ke!==void 0&&(Ee=Ee[ke]),Array.isArray(Ee)&&(Ee=Ee[0]),Ee)if(U>=0&&U<=E.width-V&&J>=0&&J<=E.height-q){let Le=be.getBoundFramebuffer(O.READ_FRAMEBUFFER);be.bindFramebuffer(O.READ_FRAMEBUFFER,Ee);let He=E.textures[ye],it=He.format,Ne=He.type;E.textures.length>1&&O.readBuffer(O.COLOR_ATTACHMENT0+ye);let tt=il(He);if(tt.__formatReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in RGBA or implementation defined format.");if(tt.__typeReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in UnsignedByteType or implementation defined type.");let At=O.createBuffer();O.bindBuffer(O.PIXEL_PACK_BUFFER,At),O.bufferData(O.PIXEL_PACK_BUFFER,ve.byteLength,O.STREAM_READ),O.readPixels(U,J,V,q,de.convert(it),de.convert(Ne),0),O.bindBuffer(O.PIXEL_PACK_BUFFER,null),be.bindFramebuffer(O.READ_FRAMEBUFFER,Le);let mt=O.fenceSync(O.SYNC_GPU_COMMANDS_COMPLETE,0);return O.flush(),await md(O,mt,4),O.bindBuffer(O.PIXEL_PACK_BUFFER,At),O.getBufferSubData(O.PIXEL_PACK_BUFFER,0,ve),O.bindBuffer(O.PIXEL_PACK_BUFFER,null),O.deleteBuffer(At),O.deleteSync(mt),ve}else throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: requested read bounds are out of range.")},this.copyFramebufferToTexture=function(E,U=null,J=0){let V=Math.pow(2,-J),q=Math.floor(E.image.width*V),ve=Math.floor(E.image.height*V),ke=U!==null?U.x:0,ye=U!==null?U.y:0;Ve.setTexture2D(E,0),be.activeTexture(O.TEXTURE0),O.copyTexSubImage2D(O.TEXTURE_2D,J,0,0,ke,ye,q,ve),be.unbindTexture()},this.copyTextureToTexture=function(E,U,J=null,V=null,q=0,ve=0){let ke,ye,Ee,Le,He,it,Ne,tt,At,mt=E.isCompressedTexture?E.mipmaps[ve]:E.image;if(J!==null)ke=J.max.x-J.min.x,ye=J.max.y-J.min.y,Ee=J.isBox3?J.max.z-J.min.z:1,Le=J.min.x,He=J.min.y,it=J.isBox3?J.min.z:0;else{let ht=Math.pow(2,-q);ke=Math.floor(E.width*ht),ye=Math.floor(E.height*ht),E.isDataArrayTexture?Ee=mt.depth:E.isData3DTexture?Ee=Math.floor(mt.depth*ht):Ee=1,Le=0,He=0,it=0}V!==null?(Ne=V.x,tt=V.y,At=V.z):(Ne=0,tt=0,At=0);let pt=de.convert(U.format),qt=de.convert(U.type),Pe;U.isData3DTexture?(Ve.setTexture3D(U,0),Pe=O.TEXTURE_3D):U.isDataArrayTexture||U.isCompressedArrayTexture?(Ve.setTexture2DArray(U,0),Pe=O.TEXTURE_2D_ARRAY):(Ve.setTexture2D(U,0),Pe=O.TEXTURE_2D),be.activeTexture(O.TEXTURE0),be.pixelStorei(O.UNPACK_FLIP_Y_WEBGL,U.flipY),be.pixelStorei(O.UNPACK_PREMULTIPLY_ALPHA_WEBGL,U.premultiplyAlpha),be.pixelStorei(O.UNPACK_ALIGNMENT,U.unpackAlignment);let Zt=be.getParameter(O.UNPACK_ROW_LENGTH),ft=be.getParameter(O.UNPACK_IMAGE_HEIGHT),Rn=be.getParameter(O.UNPACK_SKIP_PIXELS),Xt=be.getParameter(O.UNPACK_SKIP_ROWS),zs=be.getParameter(O.UNPACK_SKIP_IMAGES);be.pixelStorei(O.UNPACK_ROW_LENGTH,mt.width),be.pixelStorei(O.UNPACK_IMAGE_HEIGHT,mt.height),be.pixelStorei(O.UNPACK_SKIP_PIXELS,Le),be.pixelStorei(O.UNPACK_SKIP_ROWS,He),be.pixelStorei(O.UNPACK_SKIP_IMAGES,it);let ln=E.isDataArrayTexture||E.isData3DTexture,In=U.isDataArrayTexture||U.isData3DTexture;if(E.isDepthTexture){let ht=Oe.get(E),Ot=Oe.get(U),_a=Oe.get(ht.__renderTarget),vt=Oe.get(Ot.__renderTarget);be.bindFramebuffer(O.READ_FRAMEBUFFER,_a.__webglFramebuffer),be.bindFramebuffer(O.DRAW_FRAMEBUFFER,vt.__webglFramebuffer);for(let Pt=0;Pt<Ee;Pt++)ln&&(O.framebufferTextureLayer(O.READ_FRAMEBUFFER,O.COLOR_ATTACHMENT0,Oe.get(E).__webglTexture,q,it+Pt),O.framebufferTextureLayer(O.DRAW_FRAMEBUFFER,O.COLOR_ATTACHMENT0,Oe.get(U).__webglTexture,ve,At+Pt)),O.blitFramebuffer(Le,He,Le+ke,He+ye,Ne,tt,Ne+ke,tt+ye,O.DEPTH_BUFFER_BIT,O.NEAREST);be.bindFramebuffer(O.READ_FRAMEBUFFER,null),be.bindFramebuffer(O.DRAW_FRAMEBUFFER,null)}else if(q!==0||E.isRenderTargetTexture||Oe.has(E)){let ht=Oe.get(E),Ot=Oe.get(U);be.bindFramebuffer(O.READ_FRAMEBUFFER,L),be.bindFramebuffer(O.DRAW_FRAMEBUFFER,B);for(let _a=0;_a<Ee;_a++)ln?O.framebufferTextureLayer(O.READ_FRAMEBUFFER,O.COLOR_ATTACHMENT0,ht.__webglTexture,q,it+_a):O.framebufferTexture2D(O.READ_FRAMEBUFFER,O.COLOR_ATTACHMENT0,O.TEXTURE_2D,ht.__webglTexture,q),In?O.framebufferTextureLayer(O.DRAW_FRAMEBUFFER,O.COLOR_ATTACHMENT0,Ot.__webglTexture,ve,At+_a):O.framebufferTexture2D(O.DRAW_FRAMEBUFFER,O.COLOR_ATTACHMENT0,O.TEXTURE_2D,Ot.__webglTexture,ve),q!==0?O.blitFramebuffer(Le,He,Le+ke,He+ye,Ne,tt,Ne+ke,tt+ye,O.COLOR_BUFFER_BIT,O.NEAREST):In?O.copyTexSubImage3D(Pe,ve,Ne,tt,At+_a,Le,He,ke,ye):O.copyTexSubImage2D(Pe,ve,Ne,tt,Le,He,ke,ye);be.bindFramebuffer(O.READ_FRAMEBUFFER,null),be.bindFramebuffer(O.DRAW_FRAMEBUFFER,null)}else In?E.isDataTexture||E.isData3DTexture?O.texSubImage3D(Pe,ve,Ne,tt,At,ke,ye,Ee,pt,qt,mt.data):U.isCompressedArrayTexture?O.compressedTexSubImage3D(Pe,ve,Ne,tt,At,mt.width,mt.height,Ee,pt,mt.data):O.texSubImage3D(Pe,ve,Ne,tt,At,ke,ye,Ee,pt,qt,mt):E.isDataTexture?O.texSubImage2D(O.TEXTURE_2D,ve,Ne,tt,ke,ye,pt,qt,mt.data):E.isCompressedTexture?O.compressedTexSubImage2D(O.TEXTURE_2D,ve,Ne,tt,mt.width,mt.height,pt,mt.data):O.texSubImage2D(O.TEXTURE_2D,ve,Ne,tt,ke,ye,pt,qt,mt);be.pixelStorei(O.UNPACK_ROW_LENGTH,Zt),be.pixelStorei(O.UNPACK_IMAGE_HEIGHT,ft),be.pixelStorei(O.UNPACK_SKIP_PIXELS,Rn),be.pixelStorei(O.UNPACK_SKIP_ROWS,Xt),be.pixelStorei(O.UNPACK_SKIP_IMAGES,zs),ve===0&&U.generateMipmaps===!0&&U.mipmapsAutoUpdate===!0&&O.generateMipmap(Pe),be.unbindTexture()},this.initRenderTarget=function(E){Oe.get(E).__webglFramebuffer===void 0&&Ve.setupRenderTarget(E)},this.initTexture=function(E){E.isCubeTexture?Ve.setTextureCube(E,0):E.isData3DTexture?Ve.setTexture3D(E,0):E.isDataArrayTexture||E.isCompressedArrayTexture?Ve.setTexture2DArray(E,0):Ve.setTexture2D(E,0),be.unbindTexture()},this.resetState=function(){k=0,N=0,G=null,be.reset(),_e.reset()},typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}get coordinateSystem(){return pa}get outputColorSpace(){return this._outputColorSpace}set outputColorSpace(e){this._outputColorSpace=e;let t=this.getContext();t.drawingBufferColorSpace=st._getDrawingBufferColorSpace(e),t.unpackColorSpace=st._getUnpackColorSpace()}};var An=14,va=i=>{let e=new Ge(i);return new z(e.r,e.g,e.b)},Cs=new z(-.56,.52,.645).normalize(),xt={uV:{value:0},uRes:{value:new oe(1,1)},uDpr:{value:1},uD:{value:1900},uSun:{value:Cs.clone()},uS:{value:1},uSunC:{value:new z(.47,.435,.375)},uAmb:{value:new z(.555,.568,.592)},uPl:{value:null},uSh:{value:null},uAo:{value:null},uPc:{value:Array.from({length:An},()=>new rt(1,1,1,1e9))},uPg:{value:Array.from({length:An},()=>new rt(1,.5,0,0))},uSM:{value:new dt},uSMap:{value:null},uSTx:{value:1/2048},uOpen:{value:0},uFlr:{value:-1e9},uJit:{value:new oe}},Zo=`
uniform float uV,uDpr,uD,uOpen,uS; uniform vec2 uRes; uniform vec3 uSun,uSunC,uAmb; uniform vec4 uPc[${An}],uPg[${An}]; uniform sampler2D uPl;
// paint: colour blocks down the page (rgb, start y) with a taped edge
int band(float y){ int k=0; for(int i=1;i<${An};i++){ if(y>=uPc[i].w) k=i; } return k; }
// daylight through a tall side window: slanted bands, two uprights, olive leaves outside
// the last wall: a window with slats, uOpen turns them from shut to open
float slats(vec2 p,float soft,int k){
  float s=uS; vec2 q=vec2(p.x,p.y-uPc[k].w)/s; float t=q.y-q.x*.34+452.; t=t>873.?t-888.:t; float w=15.*soft; float win=smoothstep(-w,w,t-14.)*(1.-smoothstep(-w,w,t-846.)); float X=q.x+q.y*.10; float mu=min(abs(X-478.),abs(X-1004.)); win*=smoothstep(9.-w*.4,9.+w*.8,mu); win*=smoothstep(6.-w*.4,6.+w*.8,abs(t-430.));
  float P=37.; float f=fract(t/P); float d=mix(.0,1.10,uOpen); float e=4.2*soft/P; float c=.5; float h=d*.5; float lit=smoothstep(c-h-e,c-h+e,f)*(1.-smoothstep(c+h-e,c+h+e,f)); lit=mix(lit,1.,smoothstep(.86,1.,uOpen))*smoothstep(0.,.06,uOpen);
  return win*lit*mix(1.55,2.35,smoothstep(.80,1.,uOpen)); }
float gob(vec2 p,float soft,int k){
  vec4 g=uPg[k]; if(g.x>1.5) return slats(p,soft,k); float s=uS; vec2 q=vec2(p.x,p.y-uV*g.z)/s; float t=q.y-q.x*.56+g.w; float w=30.*soft;
  float P=840.; float a=mod(t,P); float b1=smoothstep(-w,w,a)*(1.-smoothstep(330.-w,330.+w,a)),b2=smoothstep(376.-w,376.+w,a)*(1.-smoothstep(706.-w,706.+w,a)),b3=smoothstep(P-w,P+w,a);
  float band=max(max(b1,b2),b3); float X=mod(q.x+q.y*.05+250.,430.); band*=1.-(1.-smoothstep(13.-w*.6,13.+w*.9,abs(X-215.)))*.82;
  return mix(1.,band,g.x);
}
vec3 toOut(vec3 c){ // Khronos PBR Neutral, so brand colours stay themselves
  float x=min(c.r,min(c.g,c.b)); float o=x<.08?x-6.25*x*x:.04; c-=o; float p=max(c.r,max(c.g,c.b)); const float s=.76,d=.24;
  if(p>=s){ float n=1.-d*d/(p+d-s); c*=n/p; float g=1.-1./(.15*(p-n)+1.); c=mix(c,vec3(n),g); }
  c=clamp(c,0.,1.); return mix(c*12.92,1.055*pow(c,vec3(1./2.4))-.055,step(.0031308,c)); }
`,sf=`
vec3 wallOut(vec3 c){ c=mix(c,.90+.10*(1.-exp(-(c-.90)/.10)),step(.90,c)); c=clamp(c,0.,1.); c=mix(c*12.92,1.055*pow(c,vec3(1./2.4))-.055,step(.0031308,c)); return c+(fract(52.9829189*fract(dot(floor(gl_FragCoord.xy),vec2(.06711056,.00583715))))-.5)/255.; }
`,C0="void main(){ gl_Position=vec4(position.xy,0.,1.); }",rf=`
vec3 shadeWall(vec2 p,vec3 alb,float thick){
  vec2 u=p/512.; vec3 n1=texture(uPl,u).rgb,n2=texture(uPl,vec2(u.y,-u.x)*.193+.31).rgb; vec2 g=(n1.xy-.5)*.13+(n2.xy-.5)*.20; float hgt=(n1.z-.5)*.6+(n2.z-.5);
  vec2 L=texture(uSh,gl_FragCoord.xy/uRes).rg; vec3 n=normalize(vec3(g+vec2(0.,thick),1.)); float nl=max(dot(n,uSun),0.)/uSun.z;
  float sun=L.r*1.6*nl; float amb=L.g*(1.+.18*dot(g,vec2(-.4,.9))); float lu=dot(alb,vec3(.3,.6,.1)); alb*=1.+hgt*.022;
  vec3 c=alb*(uSunC*sun+uAmb*amb); c+=.012*sun*pow(max(nl-.62,0.),2.)*(1.-lu); return c; }
`,k0=Zo+sf+"uniform sampler2D uSh; layout(location=0) out highp vec4 o;"+rf+`
void main(){ vec2 f=gl_FragCoord.xy/uDpr; vec2 p=vec2(f.x,uRes.y/uDpr-f.y+uV);
  int k=band(p.y); float e=1e9; vec3 a=uPc[k].rgb; float d0=p.y-uPc[k].w; float wob=(texture(uPl,vec2(p.x/900.,.37)).z-.5)*2.4+(texture(uPl,vec2(p.x/170.,.71)).z-.5)*.7;
  float aa=.55; if(k>0){ float t=clamp((d0+wob*.5)/aa+.5,0.,1.); a=mix(uPc[k-1].rgb,a,t); e=d0+wob*.5; }
  if(k<${An-1}){ float d1=p.y-uPc[k+1].w; if(d1>-4.){ float t=clamp((d1+wob*.5)/aa+.5,0.,1.); a=mix(a,uPc[k+1].rgb,t); if(-d1<abs(e)) e=d1+wob*.5; } }
  float lip=exp(-e*e/1.6)*.22; o=vec4(wallOut(shadeWall(p,a,lip)),1.); }`,P0="out vec2 vP; out vec2 vT; uniform vec4 uBox; uniform float uV; uniform vec2 uRes; uniform float uDpr; void main(){ vT=uv; vP=vec2(uBox.x+uv.x*uBox.z,uBox.y+(1.-uv.y)*uBox.w); vec2 s=uRes/uDpr; gl_Position=vec4(vP.x/s.x*2.-1.,1.-(vP.y-uV)/s.y*2.,0.,1.); }",N0=Zo+sf+"uniform sampler2D uSh,uMask; uniform vec3 uInk,uInk2; uniform float uAl; in vec2 vP; in vec2 vT; layout(location=0) out highp vec4 o;"+rf+`
void main(){ vec2 m=texture(uMask,vT).rg; float a=m.r; if(a<.004) discard; vec3 ink=mix(uInk,uInk2,m.g/max(m.r,.001)); vec3 c=wallOut(shadeWall(vP,ink,0.)); o=vec4(c*a*uAl,a*uAl); }`,F0=Zo+`uniform sampler2D tM,uAo; uniform vec2 uT; uniform float uZ; out vec4 o; const int N=26;
void main(){ vec2 uv=gl_FragCoord.xy*uT; vec2 p=vec2(uv.x*uRes.x,(1.-uv.y)*uRes.y)/uDpr; p.y+=uV; int k=band(p.y); vec2 lo=texture(uAo,uv).rg; float sh=0.;
  if(lo.r>.0015){ float s=0.,t=0.; const float R=9.; float zA=lo.g/max(lo.r,.002)*uZ, pA=clamp(zA*.019,1.9,R);
    for(int i=0;i<N;i++){ float fi=float(i)+.5; float r=R*sqrt(fi/float(N)); float a=fi*2.399963; vec2 q=texture(tM,uv+vec2(cos(a),sin(a))*r*uT).rg; float pr=q.r<.01?pA:clamp(q.g/q.r*uZ*.019,1.9,R); float w=smoothstep(pr+1.1,pr-1.1,r)/(pr*pr); s+=q.r*w; t+=w; }
    sh=s/max(t,1e-4); float fr=smoothstep(200.,330.,zA); sh=mix(sh,smoothstep(0.,1.,lo.r)*.74,fr); }
  float amb=1.-lo.r*.30; if(uPg[k].x>1.5) amb*=mix(.62,.92,uOpen);
  o=vec4(gob(p,1.,k)*(1.-sh)/1.6,amb,0.,1.); }`,D0="precision highp float; uniform sampler2D tM; uniform vec2 uT,uDir; out vec4 o; void main(){ vec2 uv=gl_FragCoord.xy*uT; vec2 s=vec2(0.); float w=0.; for(int i=-7;i<=7;i++){ float k=exp(-float(i*i)/22.); s+=texture(tM,uv+uDir*uT*float(i)).rg*k; w+=k; } o=vec4(s/w,0.,1.); }",L0="precision highp float; uniform sampler2D tM; uniform vec2 uT; out vec4 o; void main(){ vec2 s=vec2(0.); for(int i=0;i<4;i++) for(int j=0;j<4;j++) s+=texture(tM,(gl_FragCoord.xy+(vec2(i,j)-1.5)*.25)*uT).rg; o=vec4(s/16.,0.,1.); }",U0="precision highp float; uniform sampler2D tM; uniform vec2 uT; out vec4 o; void main(){ o=texture(tM,gl_FragCoord.xy*uT); }",O0=new z,of=new z(0,1,0).cross(Cs).normalize(),z0=Cs.clone().cross(of).normalize(),Yo=class{constructor(e){this.r=new Xo({canvas:e,antialias:!1,alpha:!1,depth:!1,stencil:!1,powerPreference:"high-performance",preserveDrawingBuffer:!1}),this.r.autoClear=!1,this.r.outputColorSpace=Ln,this.r.toneMapping=xa,this.r.shadowMap.enabled=!1,this.r.info.autoReset=!1,this.scene=new $a,this.scene.matrixWorldAutoUpdate=!0,this.cam=new Qt(24,1.8,100,6e3),this.sunCam=new jn(-1,1,1,-1,0,3e3),this.casters=new Set,this.fs=new ct(new tn(2,2),null),this.fs.frustumCulled=!1,this.fsS=new $a,this.fsS.add(this.fs),this.fsC=new Bn;let t=(o,c,h={})=>new $t({glslVersion:Ri,vertexShader:C0,fragmentShader:o,uniforms:c,depthTest:!1,depthWrite:!1,toneMapped:!1,...h});this.mWall=t(k0,xt),this.mBlur=t(F0,{...xt,tM:{value:null},uT:{value:new oe},uZ:{value:640}}),this.mGaus=t(D0,{tM:{value:null},uT:{value:new oe},uDir:{value:new oe}}),this.mBox=t(L0,{tM:{value:null},uT:{value:new oe}}),this.mAcc=t("precision highp float; uniform sampler2D tM; uniform vec2 uT; uniform float uK; out vec4 o; void main(){ vec4 c=texture(tM,gl_FragCoord.xy*uT); o=vec4(c.rgb,c.a); }",{tM:{value:null},uT:{value:new oe},uK:{value:1}},{transparent:!0,blending:Mn,blendSrc:eo,blendDst:to,blendEquation:ja}),this.mComp=t(U0,{tM:{value:null},uT:{value:new oe}},{transparent:!0,blending:Mn,blendSrc:Gn,blendDst:Ei,blendEquation:ja});let a=o=>new Bt(4,4,{depthBuffer:!1,minFilter:_t,magFilter:_t,generateMipmaps:!1,...o});this.tMask=a({samples:4,format:da,resolveDepthBuffer:!1});let n=this.r.extensions.has("EXT_color_buffer_float")||this.r.extensions.has("EXT_color_buffer_half_float")?{type:la}:{};this.hf=n,this.tSh=a(n),this.tA=a(n),this.tB=a(n),this.tAcc=null,this.nAcc=0,this.tObj=a({samples:4,depthBuffer:!0,resolveDepthBuffer:!1});let s=this.SN=2048,r=new Ca(s,s,ca);r.compareFunction=As,r.minFilter=r.magFilter=_t,this.tSun=new Bt(s,s,{depthTexture:r,depthBuffer:!0,minFilter:gt,magFilter:gt}),xt.uSMap.value=r,xt.uSTx.value=1/s,xt.uSh.value=this.tSh.texture,xt.uAo.value=this.tA.texture,this.sunLight=new ps(16777215,1),this.sunLight.position.copy(Cs).multiplyScalar(1e3),this.scene.add(this.sunLight),this.scene.add(this.sunLight.target),this.texts=[],this.textS=new $a,this.lv=0,this.kx=this.ky=1}resize(e,t,a){this.w=e,this.h=t,this.dpr=a,this.r.setPixelRatio(a),this.r.setSize(e,t,!1);let n=Math.round(e*a),s=Math.round(t*a);xt.uRes.value.set(n,s),xt.uDpr.value=a;let r=t*2.3;xt.uD.value=r,this.D=r,this.cam.fov=2*Math.atan(t/2/r)*180/Math.PI,this.cam.aspect=e/t,this.cam.near=60,this.cam.far=r+60,this.cam.updateProjectionMatrix();let o=this.sd=Math.min(1.25,a);this.tMask.setSize(Math.round(e*o),Math.round(t*o)),this.tSh.setSize(Math.round(e*o),Math.round(t*o)),this.tA.setSize(Math.ceil(e/8),Math.ceil(t/8)),this.tB.setSize(Math.ceil(e/8),Math.ceil(t/8)),this.tObj.setSize(n,s),this.dirty=!0}cast(e){e.traverse(t=>{t.isMesh&&this.casters.add(t)})}uncast(e){e.traverse(t=>this.casters.delete(t))}pass(e,t){this.fs.material=e,this.r.setRenderTarget(t),this.r.render(this.fsS,this.fsC)}prof(e){let t=this.P;if(!t)return;let a=this.r.getContext();if(t.cur&&(a.endQuery(t.x.TIME_ELAPSED_EXT),t.cur=null),e){let n=a.createQuery();a.beginQuery(t.x.TIME_ELAPSED_EXT,n),t.cur=n,t.w.push([e,n])}else t.w=t.w.filter(([n,s])=>a.getQueryParameter(s,a.QUERY_RESULT_AVAILABLE)?((t.r[n]=t.r[n]||[]).push(a.getQueryParameter(s,a.QUERY_RESULT)/1e6),a.deleteQuery(s),!1):!0)}async prep(e){let t=[];e.traverse(n=>{n.isMesh&&t.push(n)});let a=[];for(let n of[0,1,2]){let s=t.map(o=>o.material);t.forEach(o=>{n&&(o.material=this.casters.has(o)?o.userData[n>1?"maskMat":"depthMat"]||this[(o.isInstancedMesh?"i":"")+(n>1?"maskMat":"depthMat")]:o.material)});let r=e.visible;e.visible=!0,a.push(this.r.compileAsync(e,this.cam,this.scene)),t.forEach((o,c)=>{o.material=s[c]}),e.visible=r}return Promise.all(a).catch(()=>0)}prepPage(){for(let t of[this.tSun,this.tObj,this.tMask,this.tSh,this.tA,this.tB])this.r.setRenderTarget(t),this.r.clear();this.r.setRenderTarget(null);let e=[this.mWall,this.mBlur,this.mBox,this.mGaus,this.mComp,this.mAcc].map(t=>(this.fs.material=t,this.r.compileAsync(this.fsS,this.fsC)));return this.textS.children.length&&e.push(this.r.compileAsync(this.textS,this.fsC)),Promise.all(e).catch(()=>0)}async warm(e,t){let a=this.r,n=[],s=new Set,r=this.tW=this.tW||new Bt(8,8,{samples:4,depthBuffer:!0,resolveDepthBuffer:!1});e.traverse(u=>{if(u.isMesh){n.push(u);for(let l in u.material){let b=u.material[l];b&&b.isTexture&&s.add(b)}for(let l of u.material.userData.tx||[])s.add(l)}});let o=window.__lg,c=()=>performance.now(),h=(u,l)=>o&&o.push([u,Math.round(performance.now()-l)]);for(let u of s){let l=c();a.initTexture(u),h("tex "+(u.image?.width||0),l),await t()}let d=(u,l,b,g,f)=>{let m=u.material,M=u.geometry,w=n.map(_=>_.visible),x=e.visible,y=this.scene.children.filter(_=>_!==e&&_.visible&&!_.isLight);for(let _ of y)_.visible=!1;e.visible=!0;for(let _ of n)_.visible=_===u;u.material=l||m,b&&(u.geometry=b),a.setRenderTarget(f),a.render(this.scene,g),u.material=m,u.geometry=M,n.forEach((_,v)=>{_.visible=w[v]}),e.visible=x;for(let _ of y)_.visible=!0;a.setRenderTarget(null)},p=u=>{let l=u.userData,b=u.isInstancedMesh?"i":"";return this.casters.has(u)?[l.depthMat||this[b+"depthMat"],l.maskMat||this[b+"maskMat"]]:[]};{let u=c();await this.prep(e),h("compile",u),await t()}for(let u of n){let l=c();d(u,null,null,this.cam,r),h("mesh "+(u.parent.name||"")+" "+(u.material.userData.key||""),l),await t();let[b,g]=p(u);b&&(l=c(),d(u,b,u.userData.lod,this.sunCam,this.tSun),d(u,g,u.userData.lod,this.cam,r),h("shade "+(u.parent.name||"")+" "+(u.material.userData.key||""),l),await t())}}async warmText(e){for(let t of this.textS.children.slice()){let a=t.material.uniforms.uMask.value;t.parent&&this.r.initTexture(a),await e()}}pace(e,t){let a=this.pc=this.pc||{b:1e9,e:0,n:0,q:[],wait:0};if(e>60||e<3){a.n=0;return}if(!t){a.n=0,a.q.push(e),a.q.length>21&&(a.q.sort((s,r)=>s-r),a.b=Math.min(a.b*1.02,Math.max(4,a.q[8])),a.q=[]);return}if(a.e=a.n++?a.e+(e-a.e)*.07:e,a.wait--,a.n<24||a.wait>0)return;let n=a.b<1e8?a.b:16.7;a.e>Math.max(n*1.32,10)&&this.lv<2?(this.lv++,a.wait=30):a.e<n*1.07&&this.lv>0&&(this.lv--,a.wait=a.drop&&performance.now()-a.drop<9e3?1800:420,a.drop=performance.now())}still(e){let t=this.r,a=this.cam,n=this.nAcc;if(n>=20)return!1;this.tAcc||(this.tAcc=new Bt(this.tObj.width,this.tObj.height,{depthBuffer:!1,minFilter:_t,magFilter:_t,generateMipmaps:!1,...this.hf})),(this.tAcc.width!==this.tObj.width||this.tAcc.height!==this.tObj.height)&&this.tAcc.setSize(this.tObj.width,this.tObj.height);let s=(p,u)=>{let l=1,b=0;for(;p>0;)l/=u,b+=l*(p%u),p=Math.floor(p/u);return b},r=s(n+1,2)-.5,o=s(n+1,3)-.5,c=n*2.39996,h=Math.sqrt((n+.5)/20)*.021;this.sunJ=[Math.cos(c)*h,Math.sin(c)*h],a.setViewOffset(this.tObj.width,this.tObj.height,r,o,this.tObj.width,this.tObj.height),this.things(e),a.clearViewOffset(),this.sunJ=null;let d=this.mAcc.uniforms;return d.tM.value=this.tObj.texture,d.uT.value.set(1/this.tObj.width,1/this.tObj.height),this.mAcc.blendAlpha=1/(n+1),this.mAcc.blending=n?Mn:an,this.pass(this.mAcc,this.tAcc),this.nAcc++,this.paint(this.nAcc>5?this.tAcc:null),this.nAcc<20}render(e){this.nAcc=0,this.things(e,!0),this.paint(null)}things(e,t){let a=this.r,n=this.cam;a.info.reset(),xt.uV.value=e,n.position.set(0,-(e+this.h/2),this.D),n.updateMatrixWorld(),this.scene.updateMatrixWorld();let s=this.sunCam,r=Math.hypot(this.w,this.h)*.56,o=this.sunJ,c=O0.copy(Cs);o&&c.addScaledVector(of,o[0]).addScaledVector(z0,o[1]).normalize(),s.left=-r,s.right=r,s.top=r,s.bottom=-r,s.near=1,s.far=3600;let h=n.position.y;s.position.set(c.x*1800,h+c.y*1800,90+c.z*1800),s.lookAt(0,h,90),s.updateProjectionMatrix(),s.updateMatrixWorld(),xt.uSM.value.multiplyMatrices(s.projectionMatrix,s.matrixWorldInverse);let d=[];for(let M of this.casters){let w=M,x=!0;for(;w;){if(!w.visible){x=!1;break}w=w.parent}x&&d.push(M)}let p=M=>{for(let w of d){let x=w.userData;x._m=w.material,x._g=w.geometry,x.lod&&(w.geometry=x.lod),w.material=x[M]||(w.isInstancedMesh?this["i"+M]:this[M])||w.material}},u=()=>{for(let M of d)M.material=M.userData._m,M.geometry=M.userData._g},l=[],b=d.filter(M=>M.userData.ghost),g=M=>{for(let w of b)w.visible=M};if(this.scene.traverse(M=>{M.isMesh&&M.visible&&!this.casters.has(M)&&(l.push(M),M.visible=!1)}),g(!1),this.prof("sun"),a.setClearColor(16777215,1),p("depthMat"),a.setRenderTarget(this.tSun),a.clear(),a.render(this.scene,s),u(),t){g(!0),this.prof("mask"),a.setClearColor(0,0),p("maskMat"),a.setRenderTarget(this.tMask),a.clear(),a.render(this.scene,n),u(),g(!1),this.prof("gaus");let M=[1/this.tA.width,1/this.tA.height],w=this.mBox.uniforms,x=this.mGaus.uniforms;w.uT.value.set(...M),w.tM.value=this.tMask.texture,this.pass(this.mBox,this.tA),x.uT.value.set(...M);for(let[_,v,S,R]of[[1,0,this.tA,this.tB],[0,1,this.tB,this.tA],[.9,.5,this.tA,this.tB],[-.5,.9,this.tB,this.tA]])x.tM.value=S.texture,x.uDir.value.set(_,v),this.pass(this.mGaus,R);this.prof("blur");let y=this.mBlur.uniforms;y.tM.value=this.tMask.texture,y.uT.value.set(1/this.tMask.width,1/this.tMask.height),this.pass(this.mBlur,this.tSh)}for(let M of l)M.visible=!0;this.prof("obj");let f=t?[1,.8,.62][this.lv]:1,m=this.tObj;this.kx=Math.round(m.width*f),this.ky=Math.round(m.height*f),m.viewport.set(0,0,this.kx,this.ky),a.setClearColor(0,0),a.setRenderTarget(m),a.clear(),a.render(this.scene,n),g(!0),this.tri=a.info.render.triangles}paint(e){let t=this.r;this.prof("wall"),this.pass(this.mWall,null),this.prof("text"),t.setRenderTarget(null),this.textS.children.length&&t.render(this.textS,this.fsC),this.prof("comp");let a=e||this.tObj,n=this.mComp.uniforms;n.tM.value=a.texture,e?n.uT.value.set(1/a.width,1/a.height):n.uT.value.set(this.kx/a.width/a.width,this.ky/a.height/a.height),this.pass(this.mComp,null),this.prof(null)}textMat(e,t,a,n){return new $t({glslVersion:Ri,vertexShader:P0,fragmentShader:N0,uniforms:{...xt,uMask:{value:e},uInk:{value:va(t)},uInk2:{value:va(a||t)},uAl:{value:1},uBox:{value:n}},depthTest:!1,depthWrite:!1,transparent:!0,blending:Mn,blendSrc:Gn,blendDst:Ei,toneMapped:!1})}},B0=`out vec3 vWP; flat out int vK; flat out vec3 vPc;
uniform vec4 uPc[${An}]; uniform vec2 uRes; uniform float uDpr;
`,j0=`{ vec4 wp4=vec4(transformed,1.);
#ifdef USE_INSTANCING
 wp4=instanceMatrix*wp4;
#endif
 vWP=(modelMatrix*wp4).xyz; vK=0; for(int i=1;i<${An};i++) if(-vWP.y>=uPc[i].w) vK=i; vPc=uPc[vK].rgb; }`,G0=Zo+`in vec3 vWP; flat in int vK; flat in vec3 vPc; uniform mat4 uSM; uniform highp sampler2DShadow uSMap; uniform float uSTx; uniform float uEnvK; uniform float uFlr;
const vec2 PT[6]=vec2[6](vec2(.0,.42),vec2(-.72,-.18),vec2(.70,-.30),vec2(-.42,.80),vec2(.62,.66),vec2(-.10,-.92));
float sunSee(vec3 w,vec3 n){ vec3 q=w+n*1.6; vec3 c=(uSM*vec4(q,1.)).xyz*.5+.5; float v=0.; for(int i=0;i<6;i++) v+=texture(uSMap,vec3(c.xy+PT[i]*2.2*uSTx,c.z-.00045)); v/=6.; if(v<.004) return 0.; vec2 h=w.xy-uSun.xy/uSun.z*w.z; return v*min(gob(vec2(h.x+uRes.x/uDpr*.5,-h.y),1.,vK),1.3); }
vec3 wallGlow(){ return vPc*(uSunC*.60+uAmb*.86); }
`,H0=Je.lights_fragment_begin.replace("getDirectionalLightInfo( directionalLight, directLight );","getDirectionalLightInfo( directionalLight, directLight ); { vec3 nW=inverseTransformDirection(geometryNormal,viewMatrix); directLight.color=uSunC/uSun.z*3.14159*sunSee(vWP,nW)*.98; }"),V0=Je.lights_fragment_maps+`
{ vec3 nW=inverseTransformDirection(geometryNormal,viewMatrix); float k=smoothstep(.45,-.9,nW.z); vec3 wg=wallGlow(); irradiance=mix(irradiance*uEnvK,wg*3.14159*.86,k); float hF=vWP.y-uFlr, nF=hF>-2.?exp(-max(hF,0.)/(150.*uS)):0.; const vec3 oak=vec3(.40,.262,.150); irradiance=mix(irradiance,oak*2.6,nF*smoothstep(.15,-.85,nW.y)*.92);
  vec3 rW=inverseTransformDirection(reflect(-geometryViewDir,geometryNormal),viewMatrix); float f=smoothstep(.04,-.10,rW.z), fF=nF*smoothstep(.02,-.22,rW.y); vec3 wr=wg; wr=mix(wr,oak*.82,fF); radiance=mix(mix(radiance*uEnvK*mix(1.,1.8,metalnessFactor),oak*.82,fF),wr,f*(1.-.35*material.roughness));
#ifdef USE_CLEARCOAT
  clearcoatRadiance=mix(mix(clearcoatRadiance*uEnvK,oak*.82,fF),wr,f);
#endif
}`;function Gt(i,e={}){return i.toneMapped=!1,i.userData.key=e.key,i.userData.tx=Object.values(e.uniforms||{}).map(t=>t.value).filter(t=>t&&t.isTexture),i.userData.envK=i.userData.envK||{value:e.env??1},i.onBeforeCompile=t=>{for(let a of["uV","uRes","uDpr","uD","uSun","uSunC","uAmb","uPc","uPg","uPl","uSM","uSMap","uSTx","uOpen","uS","uFlr"])t.uniforms[a]=xt[a];t.uniforms.uEnvK=i.userData.envK,e.uniforms&&Object.assign(t.uniforms,e.uniforms),t.vertexShader=B0+(e.vh||"")+`
`+t.vertexShader.replace("#include <begin_vertex>",`#include <begin_vertex>
`+(e.vb||"")).replace("#include <beginnormal_vertex>",`#include <beginnormal_vertex>
`+(e.vn||"")).replace("#include <project_vertex>",`#include <project_vertex>
`+j0),t.fragmentShader=G0+(e.fh||"")+`
`+t.fragmentShader.replace("#include <lights_fragment_begin>",H0).replace("#include <lights_fragment_maps>",V0).replace("#include <opaque_fragment>",(e.fo||"")+`
#include <opaque_fragment>
 gl_FragColor.rgb=toOut(gl_FragColor.rgb);`).replace("#include <map_fragment>",`#include <map_fragment>
`+(e.fc||"")).replace("#include <roughnessmap_fragment>",`#include <roughnessmap_fragment>
`+(e.fr||"")).replace("#include <metalnessmap_fragment>",`#include <metalnessmap_fragment>
`+(e.fm||"")),t.fragmentShader=t.fragmentShader.replace("#include <tonemapping_fragment>","").replace("#include <colorspace_fragment>","")},i.customProgramCacheKey=()=>(e.key||"dm")+(e.vb?1:0)+(e.fc?1:0)+(e.fr?1:0)+(e.fo?1:0),i}function Wn(i={}){let e=`
#include <begin_vertex>
${i.vb||""}
 vec4 w=vec4(transformed,1.);
#ifdef USE_INSTANCING
 w=instanceMatrix*w;
#endif
 w=modelMatrix*w;`,t=jt,a={uSun:xt.uSun,...i.uniforms||{}},n=new $t({uniforms:a,side:t,vertexShader:(i.vh||"")+`
void main(){ vec3 objectNormal=normal; ${i.vn||""} ${e} gl_Position=projectionMatrix*viewMatrix*w; }`,fragmentShader:"void main(){ gl_FragColor=vec4(1.); }"}),s=new $t({uniforms:a,side:t,depthTest:!1,depthWrite:!1,transparent:!0,blending:Mn,blendEquation:$r,blendSrc:Gn,blendDst:Gn,vertexShader:(i.vh||"")+`
uniform vec3 uSun; varying float vZ; void main(){ vec3 objectNormal=normal; ${i.vn||""} ${e} vZ=w.z; w.xy-=uSun.xy/uSun.z*w.z; w.z=0.; gl_Position=projectionMatrix*viewMatrix*w; }`,fragmentShader:"varying float vZ; void main(){ gl_FragColor=vec4(1.,clamp(vZ/640.,0.,1.),0.,1.); }"});return{depthMat:n,maskMat:s}}var Qo=class{constructor(){this.y=this.t=window.scrollY,this.v=0,this.last=this.y,this.own=!1,this.lim(),this.locked=!1;let e=matchMedia("(pointer:coarse)");this.soft=!e.matches,addEventListener("wheel",t=>{if(!this.soft||t.ctrlKey||t.metaKey||t.defaultPrevented)return;let a=t.deltaY;t.deltaMode===1?a*=32:t.deltaMode===2&&(a*=innerHeight),!(Math.abs(t.deltaX)>Math.abs(t.deltaY))&&(t.preventDefault(),this.max||this.lim(),this.t=Math.max(0,Math.min(this.max,this.t+a)),this.own=!0,this.wake&&this.wake())},{passive:!1}),addEventListener("scroll",()=>{Math.abs(window.scrollY-this.y)>1.5&&(this.y=this.t=window.scrollY,this.own=!1),this.wake&&this.wake()},{passive:!0})}lim(){return this.max=document.documentElement.scrollHeight-innerHeight}to(e,t){this.lim(),this.t=Math.max(0,Math.min(this.max,e)),this.own=!0,t&&(this.y=this.t,window.scrollTo(0,this.y)),this.wake&&this.wake()}step(e){this.lim();let t=this.y;if(this.own){let n=1-Math.exp(-e*15);this.y+=(this.t-this.y)*n,Math.abs(this.t-this.y)<.25&&(this.y=this.t,this.own=!1),window.scrollTo(0,this.y)}else this.y=window.scrollY;let a=(this.y-t)/Math.max(e,.001);return this.v+=(a-this.v)*(1-Math.exp(-e*14)),Math.abs(this.v)<.5&&(this.v=0),Math.abs(this.y-t)>.01||this.own||this.v!==0}};var $o=class{constructor(e){this.st=e,this.items=[]}clear(){for(let e of this.items)this.st.textS.remove(e.mesh),e.mesh.material.uniforms.uMask.value.dispose(),e.mesh.material.dispose(),e.mesh.geometry.dispose();this.items=[]}build(e){this.clear();let t=this.st.dpr,a=document.createElement("canvas"),n=a.getContext("2d",{willReadFrequently:!1});for(let s of document.querySelectorAll("[data-paint]")){let r=s.closest(".stick")||s.closest("section"),o=r.getBoundingClientRect(),c=e(r),h=s.dataset.ink||getComputedStyle(s).getPropertyValue("--ink").trim()||"#00303C",d=s.dataset.ink2||"#FF6B1A";for(let p of s.querySelectorAll(".l")){let u=document.createElement("i");u.style.cssText="display:inline-block;width:0;height:0",p.appendChild(u);let l=u.getBoundingClientRect().bottom;u.remove();let b=p.getBoundingClientRect(),g=parseFloat(getComputedStyle(p).fontSize),f=Math.ceil(g*.3),m=Math.ceil(b.width+f*2),M=Math.ceil(g*1.7),w=Math.floor(b.left-f),x=Math.floor(l-g*1.2),y=document.createElement("canvas");y.width=Math.round(m*t),y.height=Math.round(M*t);let _=y.getContext("2d",{willReadFrequently:!0});_.scale(y.width/m,y.height/M),_.fillStyle="#000",_.fillRect(0,0,m,M),_.globalCompositeOperation="lighter",_.textBaseline="alphabetic";let v=D=>{if(D.nodeType===3){let P=D.textContent;if(!P.trim())return;let L=document.createRange();L.selectNodeContents(D);let B=L.getClientRects();if(!B.length)return;let k=getComputedStyle(D.parentNode);_.font=`${k.fontStyle} ${k.fontWeight} ${k.fontSize} ${k.fontFamily}`,_.letterSpacing=k.letterSpacing==="normal"?"0px":k.letterSpacing,_.fontKerning="normal",_.fillStyle=D.parentNode.closest(".o")?"#ff0":"#f00",_.fillText(P.replace(/\s+$/,""),B[0].left-w,l-x)}else D.childNodes.forEach(v)};p.childNodes.forEach(v);let S=new Un(y);S.colorSpace=fa,S.minFilter=_t,S.magFilter=_t,S.generateMipmaps=!1;let R=x-o.top+c,T=this.st.textMat(S,h,d,new rt(w,R,m,M)),I=new ct(new tn(1,1),T);I.frustumCulled=!1,this.st.textS.add(I),this.items.push({mesh:I,y0:R,y1:R+M,el:s})}}}cull(e,t){for(let a of this.items)a.mesh.visible=a.y1>e-20&&a.y0<e+t+20}};var wM=(function(){var i="b9H79Tebbbe9ok9Geueu9Geub9Gbb9Gruuuuuuueu9Gvuuuuueu9Gduueu9Gluuuueu9Gvuuuuub9Gouuuuuub9Gluuuub9GiuuueuiE8AdilveoveovrrwrrrDDoDrbqqbelve9Weiiviebeoweuecj:Gdkr:PlCo9TW9T9VV95dbH9F9F939H79T9F9J9H229F9Jt9VV7bb8F9TW79O9V9Wt9FW9U9J9V9KW9wWVtW949c919M9MWV9mW4W2be8A9TW79O9V9Wt9FW9U9J9V9KW9wWVtW949c919M9MWVbd8F9TW79O9V9Wt9FW9U9J9V9KW9wWVtW949c919M9MWV9c9V919U9KbiE9TW79O9V9Wt9FW9U9J9V9KW9wWVtW949wWV79P9V9UblY9TW79O9V9Wt9FW9U9J9V9KW69U9KW949c919M9MWVbv8E9TW79O9V9Wt9FW9U9J9V9KW69U9KW949c919M9MWV9c9V919U9Kbo8A9TW79O9V9Wt9FW9U9J9V9KW69U9KW949wWV79P9V9UbrE9TW79O9V9Wt9FW9U9J9V9KW69U9KW949tWG91W9U9JWbwa9TW79O9V9Wt9FW9U9J9V9KW69U9KW949tWG91W9U9JW9c9V919U9KbDL9TW79O9V9Wt9FW9U9J9V9KWS9P2tWV9p9JtbqK9TW79O9V9Wt9FW9U9J9V9KWS9P2tWV9r919HtbkL9TW79O9V9Wt9FW9U9J9V9KWS9P2tWVT949WbxY9TW79O9V9Wt9FW9U9J9V9KWS9P2tWVJ9V29VVbmE9TW79O9V9Wt9F9V9Wt9P9T9P96W9wWVtW94J9H9J9OWbza9TW79O9V9Wt9F9V9Wt9P9T9P96W9wWVtW94J9H9J9OW9ttV9P9WbHa9TW79O9V9Wt9F9V9Wt9P9T9P96W9wWVtW94SWt9J9O9sW9T9H9WbOK9TW79O9V9Wt9F79W9Ht9P9H29t9VVt9sW9T9H9WbAl79IV9RbXDwebcekdKYq:Nf8Adbk;wadhud9:8Jjjjjbc;qw9Rgr8KjjjjbcbhwdnaeTmbabcbyd;i:I:cjbaoaocb9iEgDc:GeV86bbarc;adfcbcjdz:xjjjb8AdnaiTmbarc;adfadalz:wjjjb8Akarc;abfalfcbcbcjdal9RalcFe0Ez:xjjjb8Aarc;abfarc;adfalz:wjjjb8Aar9cb83iUar9cb83i8War9cb83iyar9cb83iaar9cb83iKar9cb83izar9cb83iwar9cb83ibcj;abal9Uc;WFbGcjdalca0Ehqdnaicd6mbavcd9imbaDTmbadcefhkaqci2gxal2hmarc;alfclfhParc;qlfceVhsarc;qofclVhzcbhHincdhOcbhAdnavci6mbar9cb83i;Ooar9cb83i;Goar9cb83i;yoar9cb83i;qoadaHfgoybbhCcbhXincbhwcbhQdninaoalfhLaoybbgKaC7aQVhQawcP0meaLhoaKhCawcefgwaXfai6mbkkcbhCarc;qofhwincwhYcwh8AdnaQaC93gocFeGgEcs0mbclh8AaEci0mbcdcbaEEh8Akdnaocw4cFeGgEcs0mbclhYaEci0mbcdcbaEEhYkaYa8AfhEawydbh3cwhYcwh8Adnaocz4cFeGg5cs0mbclh8Aa5ci0mbcdcba5Eh8AkaEa3fhEdnaocFFFFb0mbclhYaocFFF8F0mbcbcdaocjjjw6EhYkawaEa8AfaYfBdbawclfhwaCcefgCcw9hmbkaLhoaKhCaXczfgXai6mbkcbhocehwazhQinawaoaQydbarc;qofaocdtfydb6EhoaQclfhQawcefgwcw9hmbkaoclthAcihOkcbhEarc;qlfcbcjdz:xjjjb8AarcbBd;ilar9cb83i;aladh8Eaqh8Fakh3inarc;qlfadaEaEcb9h9Ral2falz:wjjjb8Aaia8Faia8F6EhadnaqaiaE9RaEaqfai6EgKcsfc9WGgoaK9nmbarc;qofaKfcbaoaK9Rz:xjjjb8AkadaEal2fhhcbhginagaAVcl4hXarc;alfagcdtfh8JaHh8Kcbh8Lina8LaHfhwdndndndndndndnagPlbedibkaKTmvahawfhoarc;qlfawfRbbhQarc;qofhwaahCinawaoRbbgYaQ9RgQcetaQcKtc8F91786bbawcefhwaoalfhoaYhQaEaCcufgC9hmbxvkkaKTmla8Kc9:Ghoa8LcitcwGh8Aarc;qlfawceVfRbbcwtarc;qlfawc9:GfRbbVhQarc;qofhwaahCinawa3aofRbbcwta8EaofRbbVgYaQ9RgQcetaQcztc8F917cFFiGa8A486bbaoalfhoawcefhwaYhQaEaCcufgC9hmbxlkkasa8Kc98GgQfhoa3aQfhYarc;qlfawc98GgQfRbbhCcwhwinaoRbbawtaCVhCaocefhoawcwfgwca9hmbxdkkaKTmdxekaKTmea8Lcith5ahaQfh8AcbhLina8ARbbhQcwhoaYhwinawRbbaotaQVhQawcefhwaocwfgoca9hmbkarc;qofaLfaQaC7aX93a5486bbaYalfhYa8Aalfh8AaQhCaLcefgLaK9hmbkka8Jydbh8AcbhLarc;qofhoincdhQcbhwinaQaoawfRbbcb9hfhQawcefgwcz9hmbkclhCcbhwinaCaoawfRbbcd0fhCawcefgwcz9hmbkcwhYcbhwinaYaoawfRbbcP0fhYawcefgwcz9hmbkaQaCaQaC6EgwaYawaY6Egwczawcz6Ea8Afh8AaoczfhoaLczfgLaK6mbka8Ja8ABdbka8Kcefh8Ka8Lcefg8Lcl9hmbkagcefggaO9hmbka8Eamfh8Ea8Faxfh8Fa3amfh3aEaxfgEai6mbkcbhocehwaPhQinawaoaQydbarc;alfaocdtfydb6EhoaQclfhQaOawcefgw9hmbkaraHcd4faAcdVaoaocdSE86bbaHclfgHal6mbkkabaefhgabcefhoalcd4g8McbaDEhkadcefh8Narc;abfceVhecbhmdndninaiam9nmearc;qofcbcjdz:xjjjb8Aagao9Rak6mdadamal2gwfhxcbhHa8Nawfhzaocbakz:xjjjbg8Fakfh3aqaiam9Ramaqfai6Egscsfgocl4cifcd4hOaoc9WGg8JThPindndndndndndndndndndnaDTmbaraHcd4fRbbgQciGPlbedlbkasTmdaxaHfhoarc;abfaHfRbbhQarc;qofhwashCinawaoRbbgYaQ9RgQcetaQcKtc8F91786bbawcefhwaoalfhoaYhQaCcufgCmbxikkasTmiaHcitcwGh8Aarc;abfaHceVfRbbcwtarc;abfaHc9:GgofRbbVhQaxaofhoarc;qofhwashCinawao8VbbgYaQ9RgQcetaQcztc8F917cFFiGa8A486bbawcefhwaoalfhoaYhQaCcufgCmbxikkaeaHc98Gg8Afhoaza8AfhYarc;abfa8AfRbbhCcwhwinaoRbbawtaCVhCaocefhoawcwfgwca9hmbkasTmdaQcl4hKaHcitcKGhEaxa8Afh8AcbhLina8ARbbhQcwhoaYhwinawRbbaotaQVhQawcefhwaocwfgoca9hmbkarc;qofaLfaQaC7aK93aE486bbaYalfhYa8Aalfh8AaQhCaLcefgLas9hmbkkaDmbcbhoxlka8JTmbcbhodninarc;qofaofgwcwf8Pibaw8Pib:e9qTmeaoczfgoa8J9pmdxbkkdnavmbcehoxikcbh8AaOhLaOhKinarc;qofa8Afgocwf8Pibhyao8Pibh8PcdhQcbhwinaQaoawfRbbcb9hfhQawcefgwcz9hmbkclhCcbhwinaCaoawfRbbcd0fhCawcefgwcz9hmbkcwhYcbhwinaYaoawfRbbcP0fhYawcefgwcz9hmbkaQaCaQaC6EgoaYaoaY6Egoczaocz6EaKfhKaocucbaya8P:e9cb9sEgwaoaw6EaLfhLa8Aczfg8Aa8J9pmdxbkka8FaHcd4fgoaoRbbcdaHcetcoGtV86bbxikdnaLas6mbaKas6mba8FaHcd4fgoaoRbbciaHcetcoGtV86bbaga39Ras6mra3arc;qofasz:wjjjbasfh3xikaLaK9phoka8FaHcd4fgwawRbbaoaHcetcoGtV86bbkaga39RaO6mla3cbaOz:xjjjbgaaOfhKdndna8JmbaPhoxekdnagaK9RcK9pmbaPhoxekaocdtc:q:G:cjbfcj:G:cjbaDEg3ydxghcetc;:FFFeGhAcuhEcuahtcu7cFeGh8Ecbh8Karc;qofhQinarc;qofa8KfhXczh8AdndndnahPDbeeeeeeedekcucbaXcwf8PibaX8Pib:e9cb9sEh8AxekcbhoaAh8Aina8Aa8EaQaofRbb9nfh8Aaocefgocz9hmbkkcih5cbhYinczhwdndndna3aYcdtfydbgLPDbeeeeeeedekcucbaXcwf8PibaX8Pib:e9cb9sEhwxekaLcetc;:FFFeGhwcuaLtcu7cFeGhCcbhoinawaCaQaofRbb9nfhwaocefgocz9hmbkkdndnawa8A6mbaLaE9hmeawa8A9hmea3a5cdtfydbcwSmekaYh5awh8AkaYcefgYci9hmbkaaa8Kco4fgoaoRbba5a8Kci4coGtV86bbdndndna3a5cdtfydbgEPDdbbbbbbbebkdncwaE9Tg5TmbcuaEtcu7hwdndnaEceSmbcbh8LaQhXinaXhoa5hYcbhCinaoRbbg8AawcFeGgLa8AaL6EaCaEtVhCaocefhoaYcufgYmbkaKaC86bbaXa5fhXaKcefhKa8La5fg8Lcz6mbxdkkcbh8LaQhXinaXhoa5hYcbhCinaoRbbg8AawcFeGgLa8AaL6EaCcetVhCaocefhoaYcufgYmbkaKaC:T9cFe:d9c:c:qj:bw9:9c:q;c1:I1e:d9c:b:c:e1z9:9ca188bbaXa5fhXaKcefhKa8La5fg8Lcz6mbkkcbhoinaKaQaofRbbgC86bbaKaCawcFeG9pfhKaocefgocz9hmbxikkdnaEceSmbinaKcb86bbaKcefhKxbkkinaKcb86bbaKcefhKxbkkaKaX8Pbw83bwaKaX8Pbb83bbaKczfhKka8Kczfg8Ka8J9pgomeaQczfhQagaK9RcK9pmbkkaoTmlaKh3aKTmlkaHcefgHal9hmbkarc;abfaxascufal2falz:wjjjb8Aasamfhma3hoa3mbkcbhwxdkdnagao9RakalfgwcKcaaDEgQawaQ0EgC9pmbcbhwxdkdnawaQ9pmbaocbaCaw9Rgwz:xjjjbawfhokaoarc;adfalz:wjjjbalfhodnaDTmbaoara8Mz:wjjjba8Mfhokaoab9Rhwxekcbhwkarc;qwf8Kjjjjbawk5babaeadaialcdcbyd;i:I:cjbz:bjjjbk9reduaecd4gdaefgicaaica0Ecj;abae9Uc;WFbGcjdaeca0Egicl4cifcd4aifae2adfabaifcufai9U2fcefkmbcbabBd;i:I:cjbk;HPeLu8Jjjjjbc;ae9Rgl8Kjjjjbcbhvdnaeaici9UgocHf6mbabcbyd;m:I:cjbgrc;GeV86bbalc;abfcFecjez:xjjjb8Aal9cu83iUal9cu83i8Wal9cu83iyal9cu83iaal9cu83iKal9cu83izal9cu83iwal9cu83ibabaefc9WfhwabcefgDaofhednaiTmbcmcsarcb9kgqEhkcbhxcbhmcbhPcbhscbhzindnaeaw9nmbcbhvxikazcufhvadaPcdtfgHydbhOaHcwfydbhAaHclfydbhCcbhXdndndninalc;abfavcsGcitfgoydlhQdndndnaoydbgoaO9hmbaQaCSmekdnaoaC9hmbaQaA9hmbaXcefhXxekaoaA9hmeaQaO9hmeaXcdfhXkaXc870mdascufhvaHaXcdtgAcxGgoyd:4:G:cjbcdtfydbhQaHaoyd:0:G:cjbcdtfydbhCaHaoyd:W:G:cjbcdtfydbhOcbhodnindnalavcsGcdtfydbaQ9hmbaohXxdkcuhXavcufhvaocefgocz9hmbkkaxaQaxSgvaXce9iaXak9oVgoGfhxdndndncbcsavEaXaoEgvcs9hmbarce9imbaQaQamaQcefamSgvEgmcefSmecmcsavEhvkaDavaAc;WeGV86bbavcs9hmeaQam9Rgvcetavc8F917hvinaecbcjeavcje6EavcFbGV86bbaecefheavcr4gvmbkaQhmxvkcPhvaDaAcPV86bbaQhmkavTmiavak9omicdhocehXazhAxlkavcufhvaXclfgXc;ab9hmbkkdnaHcecdcbaAaxSEaCaxSEcdtgvyd:W:G:cjbcdtfydbgOTaHavyd:0:G:cjbcdtfydbgCceSGaHavyd:4:G:cjbcdtfydbgQcdSGaxcb9hGaqGgLce9hmbal9cu83iUal9cu83i8Wal9cu83iyal9cu83iaal9cu83iKal9cu83izal9cu83iwal9cu83ibcbhxkcbhXascufgvhodnindnalaocsGcdtfydbaC9hmbaXhAxdkcuhAaocufhoaXcefgXcz9hmbkkcbhodnindnalavcsGcdtfydbaQ9hmbaohXxdkcuhXavcufhvaocefgocz9hmbkkaxaOaxSgKfhHdndnaAcm0mbaAcefhAxekcbcsaCaHSgvEhAaHavfhHkdndnaXcm0mbaXcefhXxekcbcsaQaHSgvEhXaHavfhHkc9:cuaKEhYcbhvaXaAcltVg8AcFeGhodndndninavc;q:G:cjbfRbbaoSmeavcefgvcz9hmbxdkkaLaOax9havcm0VVmbaDavc;WeV86bbxekaDaY86bbaea8A86bbaecefhekdnaKmbaOam9Rgvcetavc8F917hvinaecbcjeavcje6EavcFbGV86bbaecefheavcr4gvmbkaOhmkdnaAcs9hmbaCam9Rgvcetavc8F917hvinaecbcjeavcje6EavcFbGV86bbaecefheavcr4gvmbkaChmkdnaXcs9hmbaQam9Rgvcetavc8F917hvinaecbcjeavcje6EavcFbGV86bbaecefheavcr4gvmbkaQhmkalascdtfaOBdbascefcsGhvdndnaAPzbeeeeeeeeeeeeeebekalavcdtfaCBdbascdfcsGhvkdndnaXPzbeeeeeeeeeeeeeebekalavcdtfaQBdbavcefcsGhvkcihoalc;abfazcitfgXaOBdlaXaCBdbazcefcsGhAcdhXavhsaHhxxekcdhoalascdtfaQBdbcehXascefcsGhsazhAkalc;abfaAcitfgvaCBdlavaQBdbalc;abfazaXfcsGcitfgvaQBdlavaOBdbaDcefhDazaofcsGhzaPcifgPai6mbkkdnaeaw9nmbcbhvxekcbhvinaeavfavc;q:G:cjbfRbb86bbavcefgvcz9hmbkaeab9Ravfhvkalc;aef8KjjjjbavkZeeucbhddninadcefgdc8F0meaeceadt0mbkkadcrfcFeGcr9Uci2cdfabci9U2cHfkmbcbabBd;m:I:cjbk:zderu8Jjjjjbcz9Rhlcbhvdnaeaicvf6mbabcbRb;m:I:cjbc;qeV86bbal9cb83iwabcefhvabaefc98fhodnaiTmbcbhecbhrcbhwindnavao6mbcbskadawcdtfydbgDalcwfaraDae9Rgeaec8F91ge7ae9Rc507grcdtfgqydb9Rgec8E91c9:Gaecdt7arVheinavcbcjeaecje6EaecFbGV86bbavcefhvaecr4gembkaqaDBdbaDheawcefgwai9hmbkkdnavao9nmbcbskavcbBbbavab9RclfhvkavkBeeucbhddninadcefgdc8F0meaeceadt0mbkkabadcwfcFeGcr9U2cvfk:dvli99dui99ludnaeTmbcuadcetcuftcu7:Zhvdndncuaicuftcu7:ZgoJbbbZMgr:lJbbb9p9DTmbar:Ohwxekcjjjj94hwkcbhicbhDinalclfIdbgrJbbbbJbbjZalIdbgq:lar:lMalcwfIdbgk:lMgr:varJbbbb9BEgrNhxaqarNhralcxfIdbhqdndnakJbbbb9GTmbaxhkxekJbbjZar:l:tgkak:maxJbbbb9GEhkJbbjZax:l:tgxax:marJbbbb9GEhrkdndnaqJbbj:;aqJbbj:;9GEgxJbbjZaxJbbjZ9FEavNJbbbZJbbb:;aqJbbbb9GEMgq:lJbbb9p9DTmbaq:Ohmxekcjjjj94hmkdndnakJbbj:;akJbbj:;9GEgqJbbjZaqJbbjZ9FEaoNJbbbZJbbb:;akJbbbb9GEMgq:lJbbb9p9DTmbaq:OhPxekcjjjj94hPkdndnarJbbj:;arJbbj:;9GEgqJbbjZaqJbbjZ9FEaoNJbbbZJbbb:;arJbbbb9GEMgr:lJbbb9p9DTmbar:Ohsxekcjjjj94hskdndnadcl9hmbabaDfgzas86bbazcifam86bbazcdfaw86bbazcefaP86bbxekabaifgzas87ebazcofam87ebazclfaw87ebazcdfaP87ebkaicwfhiaDclfhDalczfhlaecufgembkkk;hlld99eud99eudnaeTmbdndncuaicuftcu7:ZgvJbbbZMgo:lJbbb9p9DTmbao:Ohixekcjjjj94hikaic;8FiGhrinabcofcicdalclfIdb:lalIdb:l9EgialcwfIdb:lalaicdtfIdb:l9EEgialcxfIdb:lalaicdtfIdb:l9EEgiarV87ebdndnJbbj:;JbbjZalaicdtfIdbJbbbb9DEgoalaicd7cdtfIdbJ;Zl:1ZNNgwJbbj:;awJbbj:;9GEgDJbbjZaDJbbjZ9FEavNJbbbZJbbb:;awJbbbb9GEMgw:lJbbb9p9DTmbaw:Ohqxekcjjjj94hqkabcdfaq87ebdndnalaicefciGcdtfIdbJ;Zl:1ZNaoNgwJbbj:;awJbbj:;9GEgDJbbjZaDJbbjZ9FEavNJbbbZJbbb:;awJbbbb9GEMgw:lJbbb9p9DTmbaw:Ohqxekcjjjj94hqkabaq87ebdndnaoalaicufciGcdtfIdbJ;Zl:1ZNNgoJbbj:;aoJbbj:;9GEgwJbbjZawJbbjZ9FEavNJbbbZJbbb:;aoJbbbb9GEMgo:lJbbb9p9DTmbao:Ohixekcjjjj94hikabclfai87ebabcwfhbalczfhlaecufgembkkk;uvdDue998Jjjjjbcjd9Rgo8Kjjjjbdndndnadcd4grTmbc:CucbavEhwaohdarhDinadawBdbadclfhdaDcufgDmbkavcd9hmbaeTmbarcdthqcbhkalhxinaohdaxhDarhwinadadydbgmaDydbcL4cFeGc:cufgPamaP9kEBdbaDclfhDadclfhdawcufgwmbkaxaqfhxakcefgkae9hmbxdkkaeTmekarcdthxavce9hhqcbhkindndndnaqmbarTmdc:CuhwalhdarhDinawadydbcL4cFeGc:cufgmawam9kEhwadclfhdaDcufgDmbxdkkdndndndnavPleddbdkarTmlaohdalhDarhwinadcbaDydbcL4cFeGgmc:cufgPaPam0EBdbadclfhdaDclfhDawcufgwmbxikkarTmicbhdarhDindnaladfIdbgsJbbbb9Bmbaoadfas:8cL4cFeGgwc8Aawc8A0Ec:cufBdbkadclfhdaDcufgDmbxdkkarTmdkc:CuhwkcbhdarhminawhDdnavceSmbaoadfydbhDkdndnaladfIdbgscjjj;8iaDai9RcefgPcLt9R::NJbbbZJbbb:;asJbbbb9GEMgs:lJbbb9p9DTmbas:OhDxekcjjjj94hDkabadfaDcFFFiaDcFFFi9iEcFFFrGaPcKtVBdbadclfhdamcufgmmbkkabaxfhbalaxfhlakcefgkae9hmbkkaocjdf8Kjjjjbk:Olveue99iue99iudnaeTmbceaicufthvcuaitcu7:Zhocbhradcl9hhwcbhDindndnalcwfIdbgqJbbbbaqJbbbb9GEgqJbbjZaqJbbjZ9FEaoNJbbbZMgq:lJbbb9p9DTmbaq:Ohixekcjjjj94hikdndnalIdbgqJbbbbaqJbbbb9GEgqJbbjZaqJbbjZ9FEaoNJbbbZMgq:lJbbb9p9DTmbaq:Ohdxekcjjjj94hdkadai9Rcd9TgkaifhidndnalclfIdbgqJbbbbaqJbbbb9GEgqJbbjZaqJbbjZ9FEaoNJbbbZMgq:lJbbb9p9DTmbaq:Ohdxekcjjjj94hdkadai9Rcd9ThddndnalcxfIdbgqJbbbbaqJbbbb9GEgqJbbjZaqJbbjZ9FEaoNJbbbZMgq:lJbbb9p9DTmbaq:Ohxxekcjjjj94hxkadaifhiaxce91avVhxdndnawmbabaDfgmai86bbamcifax86bbamcdfad86bbamcefak86bbxekabarfgmai87ebamcofax87ebamclfad87ebamcdfak87ebkarcwfhraDclfhDalczfhlaecufgembkkk;mqdQui998Jjjjjbc:qd9Rgv8Kjjjjbavc:Sefcbc;Kbz:xjjjb8AdnadTmbaiTmbdndnabaeSmbaehoxekavcuadcdtgradcFFFFi0Ecbyd;q:I:cjbHjjjjbbgoBd:SeavceBd:mdaoaearz:wjjjb8AkavcbBd:Oeav9cb83i:Geavc:Gefaoadaiavc:Sefz:pjjjbavyd:Gehwadci9UgDcbyd;q:I:cjbHjjjjbbheavc:Sefavyd:mdgqcdtfaeBdbavaqcefgrBd:mdaecbaDz:xjjjbhkavc:SefarcdtfcuaicdtaicFFFFi0Ecbyd;q:I:cjbHjjjjbbgxBdbavaqcdfgmBd:mdalc;ebfhPawheaxhrinaralIdbaPaeydbgscwascw6EcdtfIdbMUdbaeclfhearclfhraicufgimbkavc:SefamcdtfcuaDcdtadcFFFF970Ecbyd;q:I:cjbHjjjjbbgmBdbdnadci6mbaoheamhraDhiinaraxaeydbcdtfIdbaxaeclfydbcdtfIdbMaxaecwfydbcdtfIdbMUdbaecxfhearclfhraicufgimbkkaqcifhzalc;ebfhHavc;qbfhOavheavyd:KehAavyd:OehCcbhscbhrcbhXcehQinaehLaoarcx2fgKydbhPaKclfydbhdabaXcx2fgecwfaKcwfydbgYBdbaeclfadBdbaeaPBdbakarfce86bbaOaYBdwaOadBdlaOaPBdbamarcdtfcbBdbcih8AdnasTmbaLhiinaOa8AcdtfaiydbgeBdba8AaeaY9haeaP9haead9hGGfh8AaiclfhiascufgsmbkkaXcefhXcbhsinaCaAaKascdtfydbcdtgifydbcdtfgYheawaifgdydbgPhidnaPTmbdninaeydbarSmeaeclfheaicufgiTmdxbkkaeaYaPcdtfc98fydbBdbadadydbcufBdbkascefgsci9hmbkdndndna8ATmbcuhrJbbbbhEcbhdavyd:KehYavyd:OehKindnawaOadcdtfydbcdtgsfydbgeTmbaxasfgiIdbh3aialcuadadcs0EcdtfclfIdbaHaecwaecw6EcdtfIdbMg5Udba5a3:th5aecdthiaKaYasfydbcdtfheinamaeydbgscdtfgPa5aPIdbMg3Udba3aEaEa39DgPEhEasaraPEhraeclfheaic98fgimbkkadcefgda8A9hmbkarcu9hmekaQaD9pmeindnakaQfRbbmbaQhrxdkaDaQcefgQ9hmbxdkka8Acza8Acz6EhsaOheaLhOarcu9hmekkazTmbaqcdtavc:Seffcwfheinaeydbcbyd;u:I:cjbH:bjjjbbaec98fheazcufgzmbkkavc:qdf8Kjjjjbk:0leoucuaicdtgvaicFFFFi0Egocbyd;q:I:cjbHjjjjbbhralalyd9GgwcdtfarBdbalawcefBd9GabarBdbaocbyd;q:I:cjbHjjjjbbhralalyd9GgocdtfarBdbalaocefBd9GabarBdlcuadcdtadcFFFFi0Ecbyd;q:I:cjbHjjjjbbhralalyd9GgocdtfarBdbalaocefBd9GabarBdwabydbcbavz:xjjjb8AabydbhraehladhvinaralydbcdtfgoaoydbcefBdbalclfhlavcufgvmbkcbhvabydlglhoarhwaihDinaoavBdbaoclfhoawydbavfhvawclfhwaDcufgDmbkadci9Uhqdnadcd9nmbabydwhocbhvinaecwfydbhwaeclfydbhDalaeydbcdtfgbabydbgbcefBdbaoabcdtfavBdbalaDcdtfgDaDydbgDcefBdbaoaDcdtfavBdbalawcdtfgwawydbgwcefBdbaoawcdtfavBdbaecxfheaqavcefgv9hmbkkinalalydbarydb9RBdbarclfhralclfhlaicufgimbkkQbabaeadaic;G:G:cjbz:ojjjbkQbabaeadaic;i:H:cjbz:ojjjbk9DeeuabcFeaicdtz:xjjjbhlcbhbdnadTmbindnalaeydbcdtfgiydbcu9hmbaiabBdbabcefhbkaeclfheadcufgdmbkkabk:3vioud9:du8Jjjjjbc;Wa9Rgl8Kjjjjbcbhvalcxfcbc;Kbz:xjjjb8AalcuadcitgoadcFFFFe0Ecbyd;q:I:cjbHjjjjbbgrBdxalceBd2araeadaicezNjjjbalcuaoadcjjjjoGEcbyd;q:I:cjbHjjjjbbgwBdzadcdthednadTmbabhiinaiavBdbaiclfhiadavcefgv9hmbkkawaefhDalabBdwalawBdl9cbhqindnadTmbaq9cq9:hkarhvaDhiadheinaiav8Pibak1:NcFrG87ebavcwfhvaicdfhiaecufgembkkalclfaq:NceGcdtfydbhxalclfaq9ce98gq:NceGcdtfydbhmalc;Wbfcbcjaz:xjjjb8AaDhvadhidnadTmbinalc;Wbfav8VebcdtfgeaeydbcefBdbavcdfhvaicufgimbkkcbhvcbhiinalc;WbfavfgeydbhoaeaiBdbaoaifhiavclfgvcja9hmbkadhvdndnadTmbinalc;WbfaDamydbgicetf8VebcdtfgeaeydbgecefBdbaxaecdtfaiBdbamclfhmavcufgvmbkaq9cv9smdcbhvinabawydbcdtfavBdbawclfhwadavcefgv9hmbxdkkaq9cv9smekkcwhvcbhiinalcxfavfc98fydbcbyd;u:I:cjbH:bjjjbbaiceGheclhvcehiaeTmbkalc;Waf8Kjjjjbk:Awliuo99iud9:cbhv8Jjjjjbca9Rgocbyd:4:I:cjbBdKaocb8Pd:W:I:cjb83izaocbyd;e:I:cjbBdwaocb8Pd:8:I:cjb83ibaicd4hrdndnadmbJFFuFhwJFFuuhDJFFuuhqJFFuFhkJFFuuhxJFFuFhmxekarcdthPaehsincbhiinaoczfaifgzasaifIdbgwazIdbgDaDaw9EEUdbaoaifgzawazIdbgDaDaw9DEUdbaiclfgicx9hmbkasaPfhsavcefgvad9hmbkaoIdKhDaoIdwhwaoIdChqaoIdlhkaoIdzhxaoIdbhmkdnadTmbJbbbbJbFu9hJbbbbamax:tgmamJbbbb9DEgmakaq:tgkakam9DEgkawaD:tgwawak9DEgw:vawJbbbb9BEhwdnalmbarcdthoindndnaeclfIdbaq:tawNJbbbZMgk:lJbbb9p9DTmbak:Ohixekcjjjj94hikai:S9cC:ghHdndnaeIdbax:tawNJbbbZMgk:lJbbb9p9DTmbak:Ohixekcjjjj94hikaHai:S:ehHdndnaecwfIdbaD:tawNJbbbZMgk:lJbbb9p9DTmbak:Ohixekcjjjj94hikabaHai:T9cy:g:e83ibaeaofheabcwfhbadcufgdmbxdkkarcdthoindndnaeIdbax:tawNJbbbZMgk:lJbbb9p9DTmbak:Ohixekcjjjj94hikai:SgH9ca:gaH9cz:g9cjjj;4s:d:eaH9cFe:d:e9cF:bj;4:pj;ar:d9c:bd9:9c:p;G:d;4j:E;ar:d9cH9:9c;d;H:W:y:m:g;d;Hb:d9cv9:9c;j:KM;j:KM;j:Kd:dhOdndnaeclfIdbaq:tawNJbbbZMgk:lJbbb9p9DTmbak:Ohixekcjjjj94hikai:SgH9ca:gaH9cz:g9cjjj;4s:d:eaH9cFe:d:e9cF:bj;4:pj;ar:d9c:bd9:9c:p;G:d;4j:E;ar:d9cH9:9c;d;H:W:y:m:g;d;Hb:d9cq9:9cM;j:KM;j:KM;jl:daO:ehOdndnaecwfIdbaD:tawNJbbbZMgk:lJbbb9p9DTmbak:Ohixekcjjjj94hikabaOai:SgH9ca:gaH9cz:g9cjjj;4s:d:eaH9cFe:d:e9cF:bj;4:pj;ar:d9c:bd9:9c:p;G:d;4j:E;ar:d9cH9:9c;d;H:W:y:m:g;d;Hb:d9cC9:9c:KM;j:KM;j:KMD:d:e83ibaeaofheabcwfhbadcufgdmbkkk9teiucbcbyd;y:I:cjbgeabcifc98GfgbBd;y:I:cjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaik;LeeeudndnaeabVciGTmbabhixekdndnadcz9pmbabhixekabhiinaiaeydbBdbaiclfaeclfydbBdbaicwfaecwfydbBdbaicxfaecxfydbBdbaeczfheaiczfhiadc9Wfgdcs0mbkkadcl6mbinaiaeydbBdbaeclfheaiclfhiadc98fgdci0mbkkdnadTmbinaiaeRbb86bbaicefhiaecefheadcufgdmbkkabk;aeedudndnabciGTmbabhixekaecFeGc:b:c:ew2hldndnadcz9pmbabhixekabhiinaialBdbaicxfalBdbaicwfalBdbaiclfalBdbaiczfhiadc9Wfgdcs0mbkkadcl6mbinaialBdbaiclfhiadc98fgdci0mbkkdnadTmbinaiae86bbaicefhiadcufgdmbkkabk9teiucbcbyd;y:I:cjbgeabcrfc94GfgbBd;y:I:cjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaikTeeucbabcbyd;y:I:cjbge9Rcifc98GaefgbBd;y:I:cjbdnabZbcztge9nmbabae9RcFFifcz4nb8Akkk;Sddbcj:Gdk;idbbbbdbbblbbbwbbbbbbbebbbdbbblbbbwbbbbbbbbbbbbbbbbbbbebbbdbbbbbbbebbbbbbbbbbbbbbbb4:h9w9N94:P:gW:j9O:ye9Pbbbbbb:l29hZ;69:9kZ;N;76Z;rg97Z;z;o9xZ8J;B85Z;:;u9yZ;b;k9HZ:2;Z9DZ9e:l9mZ59A8KZ:r;T3Z:A:zYZ79OHZ;j4::8::Y:D9V8:bbbb9s:49:Z8R:hBZ9M9M;M8:L;z;o8:;8:PG89q;x:J878R:hQ8::M:B;e87bbbbbbjZbbjZbbjZ:E;V;N8::Y:DsZ9i;H;68:xd;R8:;h0838:;W:NoZbbbb:WV9O8:uf888:9i;H;68:9c9G;L89;n;m9m89;D8Ko8:bbbbf:8tZ9m836ZS:2AZL;zPZZ818EZ9e:lxZ;U98F8:819E;68:FFuuFFuuFFuuFFuFFFuFFFuFbc;i:IdkCebbbebbbebbbdbbb9G:rbb",e=new Uint8Array([32,0,65,2,1,106,34,33,3,128,11,4,13,64,6,253,10,7,15,116,127,5,8,12,40,16,19,54,20,9,27,255,113,17,42,67,24,23,146,148,18,14,22,45,70,69,56,114,101,21,25,63,75,136,108,28,118,29,73,115]);if(typeof WebAssembly!="object")return{supported:!1};var t,a=WebAssembly.instantiate(n(i),{}).then(function(l){t=l.instance,t.exports.__wasm_call_ctors(),t.exports.meshopt_encodeVertexVersion(1),t.exports.meshopt_encodeIndexVersion(1)});function n(l){for(var b=new Uint8Array(l.length),g=0;g<l.length;++g){var f=l.charCodeAt(g);b[g]=f>96?f-97:f>64?f-39:f+4}for(var m=0,g=0;g<l.length;++g)b[m++]=b[g]<60?e[b[g]]:(b[g]-60)*64+b[++g];return b.buffer.slice(0,m)}function s(l){if(!l)throw new Error("Assertion failed")}function r(l){return new Uint8Array(l.buffer,l.byteOffset,l.byteLength)}function o(l,b,g,f){var m=t.exports.sbrk,M=m(b.length*4),w=m(g*4),x=new Uint8Array(t.exports.memory.buffer),y=r(b);x.set(y,M),f&&f(M,M,b.length,g);var _=l(w,M,b.length,g);x=new Uint8Array(t.exports.memory.buffer);var v=new Uint32Array(g);new Uint8Array(v.buffer).set(x.subarray(w,w+g*4)),y.set(x.subarray(M,M+b.length*4)),m(M-m(0));for(var S=0;S<b.length;++S)b[S]=v[b[S]];return[v,_]}function c(l,b,g,f){var m=t.exports.sbrk,M=m(g*4),w=m(g*f),x=new Uint8Array(t.exports.memory.buffer);x.set(r(b),w),l(M,w,g,f),x=new Uint8Array(t.exports.memory.buffer);var y=new Uint32Array(g);return new Uint8Array(y.buffer).set(x.subarray(M,M+g*4)),m(M-m(0)),y}function h(l,b,g,f,m,M,w){var x=t.exports.sbrk,y=x(b),_=x(f*m),v=new Uint8Array(t.exports.memory.buffer);v.set(r(g),_);var S=l(y,b,_,f,m,M,w),R=new Uint8Array(S);return R.set(v.subarray(y,y+S)),x(y-x(0)),R}function d(l){for(var b=0,g=0;g<l.length;++g){var f=l[g];b=b<f?f:b}return b}function p(l,b){if(s(b==2||b==4),b==4)return new Uint32Array(l.buffer,l.byteOffset,l.byteLength/4);var g=new Uint16Array(l.buffer,l.byteOffset,l.byteLength/2);return new Uint32Array(g)}function u(l,b,g,f,m,M,w){var x=t.exports.sbrk,y=x(g*f),_=x(g*M),v=new Uint8Array(t.exports.memory.buffer);v.set(r(b),_),l(y,g,f,m,_,w);var S=new Uint8Array(g*f);return S.set(v.subarray(y,y+g*f)),x(y-x(0)),S}return{ready:a,supported:!0,reorderMesh:function(l,b,g){s(l instanceof Uint32Array||l instanceof Int32Array),s(!b||l.length%3==0);var f=b?g?t.exports.meshopt_optimizeVertexCacheStrip:t.exports.meshopt_optimizeVertexCache:void 0;return o(t.exports.meshopt_optimizeVertexFetchRemap,l,d(l)+1,f)},reorderPoints:function(l,b){return s(l instanceof Float32Array),s(l.length%b==0),s(b>=3),c(t.exports.meshopt_spatialSortRemap,l,l.length/b,b*4)},encodeVertexBuffer:function(l,b,g){s(g>0&&g<=256),s(g%4==0);var f=t.exports.meshopt_encodeVertexBufferBound(b,g);return h(t.exports.meshopt_encodeVertexBuffer,f,l,b,g)},encodeVertexBufferLevel:function(l,b,g,f,m){s(g>0&&g<=256),s(g%4==0),s(f>=0&&f<=3),s(m===void 0||m==0||m==1);var M=t.exports.meshopt_encodeVertexBufferBound(b,g);return h(t.exports.meshopt_encodeVertexBufferLevel,M,l,b,g,f,m===void 0?-1:m)},encodeIndexBuffer:function(l,b,g){s(g==2||g==4),s(b%3==0);var f=p(l,g),m=t.exports.meshopt_encodeIndexBufferBound(b,d(f)+1);return h(t.exports.meshopt_encodeIndexBuffer,m,f,b,4)},encodeIndexSequence:function(l,b,g){s(g==2||g==4);var f=p(l,g),m=t.exports.meshopt_encodeIndexSequenceBound(b,d(f)+1);return h(t.exports.meshopt_encodeIndexSequence,m,f,b,4)},encodeGltfBuffer:function(l,b,g,f,m){var M={ATTRIBUTES:this.encodeVertexBufferLevel,TRIANGLES:this.encodeIndexBuffer,INDICES:this.encodeIndexSequence};return s(M[f]),M[f](l,b,g,2,m===void 0?0:m)},encodeFilterOct:function(l,b,g,f){return s(g==4||g==8),s(f>=2&&f<=16),u(t.exports.meshopt_encodeFilterOct,l,b,g,f,16)},encodeFilterQuat:function(l,b,g,f){return s(g==8),s(f>=4&&f<=16),u(t.exports.meshopt_encodeFilterQuat,l,b,g,f,16)},encodeFilterExp:function(l,b,g,f,m){s(g>0&&g%4==0),s(f>=1&&f<=24);var M={Separate:0,SharedVector:1,SharedComponent:2,Clamped:3};return s(!m||m in M),u(t.exports.meshopt_encodeFilterExp,l,b,g,f,g,m?M[m]:1)},encodeFilterColor:function(l,b,g,f){return s(g==4||g==8),s(f>=2&&f<=16),u(t.exports.meshopt_encodeFilterColor,l,b,g,f,16)}}})();var ec=(function(){var i="b9H79Tebbbe8Fv9Gbb9Gvuuuuueu9Giuuub9Geueu9Giuuueuixkbeeeddddillviebeoweuecj:Gdkr;Neqo9TW9T9VV95dbH9F9F939H79T9F9J9H229F9Jt9VV7bb8A9TW79O9V9Wt9F9KW9J9V9KW9wWVtW949c919M9MWVbeY9TW79O9V9Wt9F9KW9J9V9KW69U9KW949c919M9MWVbdE9TW79O9V9Wt9F9KW9J9V9KW69U9KW949tWG91W9U9JWbiL9TW79O9V9Wt9F9KW9J9V9KWS9P2tWV9p9JtblK9TW79O9V9Wt9F9KW9J9V9KWS9P2tWV9r919HtbvL9TW79O9V9Wt9F9KW9J9V9KWS9P2tWVT949WboY9TW79O9V9Wt9F9KW9J9V9KWS9P2tWVJ9V29VVbrl79IV9Rbwq;X8:kdbk:kYi5ud9:du8Jjjjjbcjq9Rgv8Kjjjjbc9:hodnalTmbcuhoaiRbbgrc;WeGc:Ge9hmbarcsGgwce0mbc9:hoalcufadcd4cbawEgDadfgrcKcaawEgqaraq0Egk6mbaicefhxcj;abad9Uc;WFbGcjdadca0EhmaialfgPar9Rgoadfhsavaoadz:jjjjbgzceVhHcbhOdndninaeaO9nmeaPax9RaD6mdamaeaO9RaOamfgoae6EgAcsfglc9WGhCaAcethXaxaDfhiaOaeaoaeao6E9RhQalcl4cifcd4hLazcjdfaAfhKcbhYabaOad2fg8AhEaHh3incbh5dnawTmbaxaYcd4fRbbh5kcbh8Eazcjdfhqinaih8Fdndndndna5a8Ecet4ciGgoc9:fPdebdkaPa8F9RaA6mrazcjdfa8EaA2fa8FaAz:jjjjb8Aa8FaAfhixdkazcjdfa8EaA2fcbaAz:kjjjb8Aa8FhixekaPa8F9RaL6mva8FaLfhidnaCTmbaPai9RcK6mbaocdtc:q:G:cjbfcj:G:cjbawEhaczhrcbhlinargoc9Wfghaqfhrdndndndndndnaaa8Fahco4fRbbalcoG4ciGcdtfydbPDbedvivvvlvkar9cb83bwar9cb83bbxlkarcbaiRbdai8Xbb9c:c:qj:bw9:9c:q;c1:I1e:d9c:b:c:e1z9:gg9cjjjjjz:dg8J9qE86bbaqaofgrcGfcbaicdfa8J9c8N1:NfghRbbag9cjjjjjw:dg8J9qE86bbarcVfcbaha8J9c8M1:NfghRbbag9cjjjjjl:dg8J9qE86bbarc7fcbaha8J9c8L1:NfghRbbag9cjjjjjd:dg8J9qE86bbarctfcbaha8J9c8K1:NfghRbbag9cjjjjje:dg8J9qE86bbarc91fcbaha8J9c8J1:NfghRbbag9cjjjj;ab:dg8J9qE86bbarc4fcbaha8J9cg1:NfghRbbag9cjjjja:dg8J9qE86bbarc93fcbaha8J9ch1:NfghRbbag9cjjjjz:dgg9qE86bbarc94fcbahag9ca1:NfghRbbai8Xbe9c:c:qj:bw9:9c:q;c1:I1e:d9c:b:c:e1z9:gg9cjjjjjz:dg8J9qE86bbarc95fcbaha8J9c8N1:NfgiRbbag9cjjjjjw:dg8J9qE86bbarc96fcbaia8J9c8M1:NfgiRbbag9cjjjjjl:dg8J9qE86bbarc97fcbaia8J9c8L1:NfgiRbbag9cjjjjjd:dg8J9qE86bbarc98fcbaia8J9c8K1:NfgiRbbag9cjjjjje:dg8J9qE86bbarc99fcbaia8J9c8J1:NfgiRbbag9cjjjj;ab:dg8J9qE86bbarc9:fcbaia8J9cg1:NfgiRbbag9cjjjja:dg8J9qE86bbarcufcbaia8J9ch1:NfgiRbbag9cjjjjz:dgg9qE86bbaiag9ca1:NfhixikaraiRblaiRbbghco4g8Ka8KciSg8KE86bbaqaofgrcGfaiclfa8Kfg8KRbbahcl4ciGg8La8LciSg8LE86bbarcVfa8Ka8Lfg8KRbbahcd4ciGg8La8LciSg8LE86bbarc7fa8Ka8Lfg8KRbbahciGghahciSghE86bbarctfa8Kahfg8KRbbaiRbeghco4g8La8LciSg8LE86bbarc91fa8Ka8Lfg8KRbbahcl4ciGg8La8LciSg8LE86bbarc4fa8Ka8Lfg8KRbbahcd4ciGg8La8LciSg8LE86bbarc93fa8Ka8Lfg8KRbbahciGghahciSghE86bbarc94fa8Kahfg8KRbbaiRbdghco4g8La8LciSg8LE86bbarc95fa8Ka8Lfg8KRbbahcl4ciGg8La8LciSg8LE86bbarc96fa8Ka8Lfg8KRbbahcd4ciGg8La8LciSg8LE86bbarc97fa8Ka8Lfg8KRbbahciGghahciSghE86bbarc98fa8KahfghRbbaiRbigico4g8Ka8KciSg8KE86bbarc99faha8KfghRbbaicl4ciGg8Ka8KciSg8KE86bbarc9:faha8KfghRbbaicd4ciGg8Ka8KciSg8KE86bbarcufaha8KfgrRbbaiciGgiaiciSgiE86bbaraifhixdkaraiRbwaiRbbghcl4g8Ka8KcsSg8KE86bbaqaofgrcGfaicwfa8Kfg8KRbbahcsGghahcsSghE86bbarcVfa8KahfghRbbaiRbeg8Kcl4g8La8LcsSg8LE86bbarc7faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarctfaha8KfghRbbaiRbdg8Kcl4g8La8LcsSg8LE86bbarc91faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarc4faha8KfghRbbaiRbig8Kcl4g8La8LcsSg8LE86bbarc93faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarc94faha8KfghRbbaiRblg8Kcl4g8La8LcsSg8LE86bbarc95faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarc96faha8KfghRbbaiRbvg8Kcl4g8La8LcsSg8LE86bbarc97faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarc98faha8KfghRbbaiRbog8Kcl4g8La8LcsSg8LE86bbarc99faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarc9:faha8KfghRbbaiRbrgicl4g8Ka8KcsSg8KE86bbarcufaha8KfgrRbbaicsGgiaicsSgiE86bbaraifhixekarai8Pbw83bwarai8Pbb83bbaiczfhikdnaoaC9pmbalcdfhlaoczfhraPai9RcL0mekkaoaC6moaimexokaCmva8FTmvkaqaAfhqa8Ecefg8Ecl9hmbkdndndndnawTmbasaYcd4fRbbgociGPlbedrbkaATmdazaYfh8Fazcjdfhhcbh8EaEhaina8FRbbhraahocbhlinaoahalfRbbgqce4cbaqceG9R7arfgr86bbaoadfhoaAalcefgl9hmbkaacefhaa8Fcefh8FahaAfhha8Ecefg8Ecl9hmbxikkaATmeazaYfhaazcjdfhhcbhoceh8EaKh8FinaEaofhlaa8Vbbhrcbhoinala8FaofRbbcwtahaofRbbgqVc;:FiGce4cbaqceG9R7arfgr87bbaladfhlaQaocefgofmbka8FaXfh8FcdhoaacdfhaahaXfhha8EceGhlcbh8EalmbxdkkaATmbaocl4h8EazaYfRbbhqcwhoa3hlinalRbbaotaqVhqalcefhlaocwfgoca9hmbkcbhhaEh8FaKhainazcjdfahfRbbhrcwhoaahlinalRbbaotarVhralaAfhlaocwfgoca9hmbkara8E94aq7hqcbhoa8Fhlinalaqao486bbalcefhlaocwfgoca9hmbka8Fadfh8FaacefhaahcefghaA9hmbkkaEclfhEa3clfh3aYclfgYad6mbkaza8AaAcufad2fadz:jjjjb8AaAaOfhOaihxaimbkc9:hoxdkcbc99aPax9RakSEhoxekc9:hokavcjqf8Kjjjjbaok:bsesu8Jjjjjbc;ae9Rgv8Kjjjjbc9:hodnalaeci9UgrcHf6mbcuhoaiRbbgwc;WeGc;Ge9hmbawcsGgwce0mbavc;abfcFecjez:kjjjb8Aav9cu83iUav9cu83i8Wav9cu83iyav9cu83iaav9cu83iKav9cu83izav9cu83iwav9cu83ibaialfc9WfhDaicefgiarfhqdndnaeci9pmbaqhexekcmcsawceSEhkcbhxcbhmaqhecbhlcbhoindndnaiRbbgrc;Ve0mbavc;abfaoarcu7gPcl4fcsGcitfgwydlhsawydbhzdndnarcsGgwak9pmbavalaPfcsGcdtfydbaxawEhraxawTgHfhxxekdnaeaD9nmbc9:hoxokdndnawcsSmbcehHamawcetfcWfhrxekaecefhrae8SbbgwcFeGhPdndnawcu9mmbarhexekaecvfheaPcFbGhPcrhwdninar8SbbgHcFbGawtaPVhPaHcu9kmearcefhrawcrfgwc8J9hmbxdkkarcefhekcehHaPce4cbaPceG9R7amfhrkarhmkavc;abfaocitfgwarBdbawasBdlavalcdtfarBdbavc;abfaocefcsGcitfgwazBdbawarBdlaocdfhoaHalfhldnadcd9hmbabar87elabas87edabaz87ebabcofhbxdkabarBdwabasBdlabazBdbabcxfhbxekdnarcpe0mbavalaDarcsGfRbbgwcl4gP9RcsGcdtfydbaxcefgsaPEhravalaw9RcsGcdtfydbasaPTgzfgsawcsGgPEhwaPThPdndnadcd9hmbabaw87elabar87edabax87ebcohHxekabawBdwabarBdlabaxBdbcxhHkavalcdtfaxBdbavc;abfaocitfgOarBdbaOaxBdlavalcefglcsGcdtfarBdbavc;abfaocefcsGcitfgOawBdbaOarBdlavalazfglcsGcdtfawBdbavc;abfaocdfcsGcitfgraxBdbarawBdlaocifhoabaHfhbalaPfhlasaPfhxxekdnaeaD9nmbc9:hoxlkaxcbaeRbbgwEgHarc;:eSgrfhsawcsGhOdndnawcl4gAmbascefhzxekashzavalaA9RcsGcdtfydbhskdndnaOmbazcefhxxekazhxavalaw9RcsGcdtfydbhzkdndnarTmbaecefhrxekaecdfhrae8SbegPcFeGhwdnaPcu9kmbaecofhHawcFbGhwcrhedninar8SbbgPcFbGaetawVhwaPcu9kmearcefhraecrfgec8J9hmbkaHhrxekarcefhrkawce4cbawceG9R7amfgmhHkdndnaAcsSmbarhwxekarcefhwar8SbbgecFeGhPdnaecu9kmbarcvfhsaPcFbGhPcrhedninaw8SbbgrcFbGaetaPVhParcu9kmeawcefhwaecrfgec8J9hmbkashwxekawcefhwkaPce4cbaPceG9R7amfgmhskdndnaOcsSmbawhexekawcefheaw8SbbgrcFeGhPdnarcu9kmbawcvfhzaPcFbGhPcrhrdninae8SbbgwcFbGartaPVhPawcu9kmeaecefhearcrfgrc8J9hmbkazhexekaecefhekaPce4cbaPceG9R7amfgmhzkdndnadcd9hmbabaz87elabas87edabaH87ebcohrxekabazBdwabasBdlabaHBdbcxhrkavc;abfaocitfgwasBdbawaHBdlavalcdtfaHBdbavc;abfaocefcsGcitfgwazBdbawasBdlavalcefglcsGcdtfasBdbavc;abfaocdfcsGcitfgwaHBdbawazBdlavalaATaAcsSVfglcsGcdtfazBdbalaOTaOcsSVfhlaocifhoabarfhbkaocsGhoalcsGhlaicefgiaq6mbkkcbc99aeaDSEhokavc;aef8Kjjjjbaok:clevu8Jjjjjbcz9Rhvdnalaecvf9pmbc9:skdnaiRbbc;:eGc;qeSmbcuskav9cb83iwaicefhoaialfc98fhrdnaeTmbdnadcdSmbcbhwindnaoar6mbc9:skaocefhlao8SbbgicFeGhddndnaicu9mmbalhoxekaocvfhoadcFbGhdcrhidninal8SbbgDcFbGaitadVhdaDcu9kmealcefhlaicrfgic8J9hmbxdkkalcefhokabawcdtfadc8Etc8F91adcd47avcwfadceGcdtVglydbfgiBdbalaiBdbawcefgwae9hmbxdkkcbhwindnaoar6mbc9:skaocefhlao8SbbgicFeGhddndnaicu9mmbalhoxekaocvfhoadcFbGhdcrhidninal8SbbgDcFbGaitadVhdaDcu9kmealcefhlaicrfgic8J9hmbxdkkalcefhokabawcetfadc8Etc8F91adcd47avcwfadceGcdtVglydbfgi87ebalaiBdbawcefgwae9hmbkkcbc99aoarSEk:Lvoeue99dud99eud99dndnadcl9hmbaeTmeindndnabcdfgd8Sbb:Yab8Sbbgi:Ygl:l:tabcefgv8Sbbgo:Ygr:l:tgwJbb;:9cawawNJbbbbawawJbbbb9GgDEgq:mgkaqaicb9iEalMgwawNakaqaocb9iEarMgqaqNMM:r:vglNJbbbZJbbb:;aDEMgr:lJbbb9p9DTmbar:Ohixekcjjjj94hikadai86bbdndnaqalNJbbbZJbbb:;aqJbbbb9GEMgq:lJbbb9p9DTmbaq:Ohdxekcjjjj94hdkavad86bbdndnawalNJbbbZJbbb:;awJbbbb9GEMgw:lJbbb9p9DTmbaw:Ohdxekcjjjj94hdkabad86bbabclfhbaecufgembxdkkaeTmbindndnabclfgd8Ueb:Yab8Uebgi:Ygl:l:tabcdfgv8Uebgo:Ygr:l:tgwJb;:FSawawNJbbbbawawJbbbb9GgDEgq:mgkaqaicb9iEalMgwawNakaqaocb9iEarMgqaqNMM:r:vglNJbbbZJbbb:;aDEMgr:lJbbb9p9DTmbar:Ohixekcjjjj94hikadai87ebdndnaqalNJbbbZJbbb:;aqJbbbb9GEMgq:lJbbb9p9DTmbaq:Ohdxekcjjjj94hdkavad87ebdndnawalNJbbbZJbbb:;awJbbbb9GEMgw:lJbbb9p9DTmbaw:Ohdxekcjjjj94hdkabad87ebabcwfhbaecufgembkkk:4ioiue99dud99dud99dnaeTmbcbhiabhlindndnal8Uebgv:YgoJ:ji:1Salcof8UebgrciVgw:Y:vgDNJbbbZJbbb:;avcu9kEMgq:lJbbb9p9DTmbaq:Ohkxekcjjjj94hkkalclf8Uebhvalcdf8UebhxalarcefciGcetfak87ebdndnax:YgqaDNJbbbZJbbb:;axcu9kEMgm:lJbbb9p9DTmbam:Ohxxekcjjjj94hxkabaiarciGgkfcd7cetfax87ebdndnav:YgmaDNJbbbZJbbb:;avcu9kEMgP:lJbbb9p9DTmbaP:Ohvxekcjjjj94hvkalarcufciGcetfav87ebdndnawaw2:ZgPaPMaoaoN:taqaqN:tamamN:tgoJbbbbaoJbbbb9GE:raDNJbbbZMgD:lJbbb9p9DTmbaD:Ohrxekcjjjj94hrkalakcetfar87ebalcwfhlaiclfhiaecufgembkkk9mbdnadcd4ae2gdTmbinababydbgecwtcw91:Yaece91cjjj98Gcjjj;8if::NUdbabclfhbadcufgdmbkkk:Tvirud99eudndnadcl9hmbaeTmeindndnabRbbgiabcefgl8Sbbgvabcdfgo8Sbbgrf9R:YJbbuJabcifgwRbbgdce4adVgDcd4aDVgDcl4aDVgD:Z:vgqNJbbbZMgk:lJbbb9p9DTmbak:Ohxxekcjjjj94hxkaoax86bbdndnaraif:YaqNJbbbZMgk:lJbbb9p9DTmbak:Ohoxekcjjjj94hokalao86bbdndnavaifar9R:YaqNJbbbZMgk:lJbbb9p9DTmbak:Ohixekcjjjj94hikabai86bbdndnaDadcetGadceGV:ZaqNJbbbZMgq:lJbbb9p9DTmbaq:Ohdxekcjjjj94hdkawad86bbabclfhbaecufgembxdkkaeTmbindndnab8Vebgiabcdfgl8Uebgvabclfgo8Uebgrf9R:YJbFu9habcofgw8Vebgdce4adVgDcd4aDVgDcl4aDVgDcw4aDVgD:Z:vgqNJbbbZMgk:lJbbb9p9DTmbak:Ohxxekcjjjj94hxkaoax87ebdndnaraif:YaqNJbbbZMgk:lJbbb9p9DTmbak:Ohoxekcjjjj94hokalao87ebdndnavaifar9R:YaqNJbbbZMgk:lJbbb9p9DTmbak:Ohixekcjjjj94hikabai87ebdndnaDadcetGadceGV:ZaqNJbbbZMgq:lJbbb9p9DTmbaq:Ohdxekcjjjj94hdkawad87ebabcwfhbaecufgembkkk9teiucbcbyd:K:G:cjbgeabcifc98GfgbBd:K:G:cjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaik;LeeeudndnaeabVciGTmbabhixekdndnadcz9pmbabhixekabhiinaiaeydbBdbaiclfaeclfydbBdbaicwfaecwfydbBdbaicxfaecxfydbBdbaeczfheaiczfhiadc9Wfgdcs0mbkkadcl6mbinaiaeydbBdbaeclfheaiclfhiadc98fgdci0mbkkdnadTmbinaiaeRbb86bbaicefhiaecefheadcufgdmbkkabk;aeedudndnabciGTmbabhixekaecFeGc:b:c:ew2hldndnadcz9pmbabhixekabhiinaialBdbaicxfalBdbaicwfalBdbaiclfalBdbaiczfhiadc9Wfgdcs0mbkkadcl6mbinaialBdbaiclfhiadc98fgdci0mbkkdnadTmbinaiae86bbaicefhiadcufgdmbkkabkk83dbcj:Gdk8Kbbbbdbbblbbbwbbbbbbbebbbdbbblbbbwbbbbc:K:Gdkl8W:qbb",e="b9H79TebbbeKl9Gbb9Gvuuuuueu9Giuuub9Geueuixkbbebeeddddilve9Weeeviebeoweuecj:Gdkr;Neqo9TW9T9VV95dbH9F9F939H79T9F9J9H229F9Jt9VV7bb8A9TW79O9V9Wt9F9KW9J9V9KW9wWVtW949c919M9MWVbdY9TW79O9V9Wt9F9KW9J9V9KW69U9KW949c919M9MWVblE9TW79O9V9Wt9F9KW9J9V9KW69U9KW949tWG91W9U9JWbvL9TW79O9V9Wt9F9KW9J9V9KWS9P2tWV9p9JtboK9TW79O9V9Wt9F9KW9J9V9KWS9P2tWV9r919HtbrL9TW79O9V9Wt9F9KW9J9V9KWS9P2tWVT949WbwY9TW79O9V9Wt9F9KW9J9V9KWS9P2tWVJ9V29VVbDl79IV9Rbqq:I9Dklbzik94evu8Jjjjjbcz9Rhbcbheincbhdcbhiinabcwfadfaicjuaead4ceGglE86bbaialfhiadcefgdcw9hmbkaeai86b:q:W:cjbaecitab8Piw83i:q:G:cjbaecefgecjd9hmbkk:SBlEud97dur978Jjjjjbcj;kb9Rgv8Kjjjjbc9:hodnalTmbcuhoaiRbbgrc;WeGc:Ge9hmbarcsGgwce0mbc9:hoalcufadcd4cbawEgDadfgrcKcaawEgqaraq0Egk6mbaialfgxar9RhodnadTgmmbavaoad;8qbbkaicefhPcj;abad9Uc;WFbGcjdadca0EhsdndndnadTmbaoadfhzcbhHinaeaH9nmdaxaP9RaD6miabaHad2fgOavcjdfasaeaH9RaHasfae6EgAaAcsfgoc9WGgCSEhXaPaDfhQaocl4cifcd4hLavcj;cbfaCcetfhKavcj;cbfaCci2fhYavcj;cbfaCfh8AcbhEaoc;ab6h3incbh5dnawTmbaPaEcd4fRbbh5kcbh8Eavcj;cbfh8Findndndndna5a8Ecet4ciGgoc9:fPdebdkaxaQ9RaC6mwdnaCTmbavcj;cbfa8EaC2faQaC;8qbbkaQaAfhQxdkaCTmeavcj;cbfa8EaC2fcbaC;8kbxekaxaQ9RaL6moaoclVcbawEhraQaLfhocbhidna3mbaxao9Rc;Gb6mbcbhlina8FalfhidndndndndndnaQalco4fRbbgqciGarfPDbedibledibkaipxbbbbbbbbbbbbbbbbpklbxlkaiaopbblaopbbbgaclp:meaapmbzeHdOiAlCvXoQrLgacdp:meaapmbzeHdOiAlCvXoQrLpxiiiiiiiiiiiiiiiip9oghpxiiiiiiiiiiiiiiiip8Jgap5b9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbagRb:q:W:cjbggpsaap5e9cjF;8;4;W;G;ab9:9cU1:Ng8Jcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPahaap9spklbagaoclffa8JRb:q:W:cjbfhoxikaiaopbbwaopbbbgaclp:meaapmbzeHdOiAlCvXoQrLpxssssssssssssssssp9oghpxssssssssssssssssp8Jgap5b9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbagRb:q:W:cjbggpsaap5e9cjF;8;4;W;G;ab9:9cU1:Ng8Jcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPahaap9spklbagaocwffa8JRb:q:W:cjbfhoxdkaiaopbbbpklbaoczfhoxekaiaopbbdaoRbbggcitpbi:q:G:cjbagRb:q:W:cjbggpsaoRbeg8Jcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPpklbagaocdffa8JRb:q:W:cjbfhokdndndndndndnaqcd4ciGarfPDbedibledibkaiczfpxbbbbbbbbbbbbbbbbpklbxlkaiczfaopbblaopbbbgaclp:meaapmbzeHdOiAlCvXoQrLgacdp:meaapmbzeHdOiAlCvXoQrLpxiiiiiiiiiiiiiiiip9oghpxiiiiiiiiiiiiiiiip8Jgap5b9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbagRb:q:W:cjbggpsaap5e9cjF;8;4;W;G;ab9:9cU1:Ng8Jcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPahaap9spklbagaoclffa8JRb:q:W:cjbfhoxikaiczfaopbbwaopbbbgaclp:meaapmbzeHdOiAlCvXoQrLpxssssssssssssssssp9oghpxssssssssssssssssp8Jgap5b9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbagRb:q:W:cjbggpsaap5e9cjF;8;4;W;G;ab9:9cU1:Ng8Jcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPahaap9spklbagaocwffa8JRb:q:W:cjbfhoxdkaiczfaopbbbpklbaoczfhoxekaiczfaopbbdaoRbbggcitpbi:q:G:cjbagRb:q:W:cjbggpsaoRbeg8Jcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPpklbagaocdffa8JRb:q:W:cjbfhokdndndndndndnaqcl4ciGarfPDbedibledibkaicafpxbbbbbbbbbbbbbbbbpklbxlkaicafaopbblaopbbbgaclp:meaapmbzeHdOiAlCvXoQrLgacdp:meaapmbzeHdOiAlCvXoQrLpxiiiiiiiiiiiiiiiip9oghpxiiiiiiiiiiiiiiiip8Jgap5b9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbagRb:q:W:cjbggpsaap5e9cjF;8;4;W;G;ab9:9cU1:Ng8Jcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPahaap9spklbagaoclffa8JRb:q:W:cjbfhoxikaicafaopbbwaopbbbgaclp:meaapmbzeHdOiAlCvXoQrLpxssssssssssssssssp9oghpxssssssssssssssssp8Jgap5b9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbagRb:q:W:cjbggpsaap5e9cjF;8;4;W;G;ab9:9cU1:Ng8Jcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPahaap9spklbagaocwffa8JRb:q:W:cjbfhoxdkaicafaopbbbpklbaoczfhoxekaicafaopbbdaoRbbggcitpbi:q:G:cjbagRb:q:W:cjbggpsaoRbeg8Jcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPpklbagaocdffa8JRb:q:W:cjbfhokdndndndndndnaqco4arfPDbedibledibkaic8Wfpxbbbbbbbbbbbbbbbbpklbxlkaic8Wfaopbblaopbbbgaclp:meaapmbzeHdOiAlCvXoQrLgacdp:meaapmbzeHdOiAlCvXoQrLpxiiiiiiiiiiiiiiiip9oghpxiiiiiiiiiiiiiiiip8Jgap5b9cjF;8;4;W;G;ab9:9cU1:Ngicitpbi:q:G:cjbaiRb:q:W:cjbgipsaap5e9cjF;8;4;W;G;ab9:9cU1:Ngqcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPahaap9spklbaiaoclffaqRb:q:W:cjbfhoxikaic8Wfaopbbwaopbbbgaclp:meaapmbzeHdOiAlCvXoQrLpxssssssssssssssssp9oghpxssssssssssssssssp8Jgap5b9cjF;8;4;W;G;ab9:9cU1:Ngicitpbi:q:G:cjbaiRb:q:W:cjbgipsaap5e9cjF;8;4;W;G;ab9:9cU1:Ngqcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPahaap9spklbaiaocwffaqRb:q:W:cjbfhoxdkaic8Wfaopbbbpklbaoczfhoxekaic8WfaopbbdaoRbbgicitpbi:q:G:cjbaiRb:q:W:cjbgipsaoRbegqcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPpklbaiaocdffaqRb:q:W:cjbfhokalc;abfhialcjefaC0meaihlaxao9Rc;Fb0mbkkdnaiaC9pmbaici4hlinaxao9RcK6mwa8FaifhqdndndndndndnaQaico4fRbbalcoG4ciGarfPDbedibledibkaqpxbbbbbbbbbbbbbbbbpkbbxlkaqaopbblaopbbbgaclp:meaapmbzeHdOiAlCvXoQrLgacdp:meaapmbzeHdOiAlCvXoQrLpxiiiiiiiiiiiiiiiip9oghpxiiiiiiiiiiiiiiiip8Jgap5b9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbagRb:q:W:cjbggpsaap5e9cjF;8;4;W;G;ab9:9cU1:Ng8Jcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPahaap9spkbbagaoclffa8JRb:q:W:cjbfhoxikaqaopbbwaopbbbgaclp:meaapmbzeHdOiAlCvXoQrLpxssssssssssssssssp9oghpxssssssssssssssssp8Jgap5b9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbagRb:q:W:cjbggpsaap5e9cjF;8;4;W;G;ab9:9cU1:Ng8Jcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPahaap9spkbbagaocwffa8JRb:q:W:cjbfhoxdkaqaopbbbpkbbaoczfhoxekaqaopbbdaoRbbggcitpbi:q:G:cjbagRb:q:W:cjbggpsaoRbeg8Jcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPpkbbagaocdffa8JRb:q:W:cjbfhokalcdfhlaiczfgiaC6mbkkaohQaoTmoka8FaCfh8Fa8Ecefg8Ecl9hmbkdndndndnawTmbazaEcd4fRbbglciGPlbedwbkaCTmdaXaEfhlavaEfpbdbh8Kcbhoinalavcj;cbfaofpblbg8La8Aaofpblbg8MpmbzeHdOiAlCvXoQrLg8NaKaofpblbgyaYaofpblbg8PpmbzeHdOiAlCvXoQrLgIpmbezHdiOAlvCXorQLgacep9Taapxeeeeeeeeeeeeeeeeghp9op9Hp9rgaa8Kp9Ug8Kp9Abbbaladfgla8Kaaaapmlvorlvorlvorlvorp9Ug8Kp9Abbbaladfgla8KaaaapmwDqkwDqkwDqkwDqkp9Ug8Kp9Abbbaladfgla8KaaaapmxmPsxmPsxmPsxmPsp9Ug8Kp9Abbbaladfgla8Ka8NaIpmwDKYqk8AExm35Ps8E8Fgacep9Taaahp9op9Hp9rgap9Ug8Kp9Abbbaladfgla8Kaaaapmlvorlvorlvorlvorp9Ug8Kp9Abbbaladfgla8KaaaapmwDqkwDqkwDqkwDqkp9Ug8Kp9Abbbaladfgla8KaaaapmxmPsxmPsxmPsxmPsp9Ug8Kp9Abbbaladfgla8Ka8La8MpmwKDYq8AkEx3m5P8Es8Fg8Laya8PpmwKDYq8AkEx3m5P8Es8Fg8MpmbezHdiOAlvCXorQLgacep9Taaahp9op9Hp9rgap9Ug8Kp9Abbbaladfgla8Kaaaapmlvorlvorlvorlvorp9Ug8Kp9Abbbaladfgla8KaaaapmwDqkwDqkwDqkwDqkp9Ug8Kp9Abbbaladfgla8KaaaapmxmPsxmPsxmPsxmPsp9Ug8Kp9Abbbaladfgla8Ka8La8MpmwDKYqk8AExm35Ps8E8Fgacep9Taaahp9op9Hp9rgap9Ughp9Abbbaladfglahaaaapmlvorlvorlvorlvorp9Ughp9AbbbaladfglahaaaapmwDqkwDqkwDqkwDqkp9Ughp9AbbbaladfglahaaaapmxmPsxmPsxmPsxmPsp9Ug8Kp9AbbbaladfhlaoczfgoaC6mbxikkaCTmeaXaEfhlavaEfpbdbh8Kcbhoinalavcj;cbfaofpblbg8La8Aaofpblbg8MpmbzeHdOiAlCvXoQrLg8NaKaofpblbgyaYaofpblbg8PpmbzeHdOiAlCvXoQrLgIpmbezHdiOAlvCXorQLgacep:neaapxebebebebebebebebghp9op:bep9rgaa8Kp:oeg8Kp9Abbbaladfgla8Kaaaapmlvorlvorlvorlvorp:oeg8Kp9Abbbaladfgla8KaaaapmwDqkwDqkwDqkwDqkp:oeg8Kp9Abbbaladfgla8KaaaapmxmPsxmPsxmPsxmPsp:oeg8Kp9Abbbaladfgla8Ka8NaIpmwDKYqk8AExm35Ps8E8Fgacep:neaaahp9op:bep9rgap:oeg8Kp9Abbbaladfgla8Kaaaapmlvorlvorlvorlvorp:oeg8Kp9Abbbaladfgla8KaaaapmwDqkwDqkwDqkwDqkp:oeg8Kp9Abbbaladfgla8KaaaapmxmPsxmPsxmPsxmPsp:oeg8Kp9Abbbaladfgla8Ka8La8MpmwKDYq8AkEx3m5P8Es8Fg8Laya8PpmwKDYq8AkEx3m5P8Es8Fg8MpmbezHdiOAlvCXorQLgacep:neaaahp9op:bep9rgap:oeg8Kp9Abbbaladfgla8Kaaaapmlvorlvorlvorlvorp:oeg8Kp9Abbbaladfgla8KaaaapmwDqkwDqkwDqkwDqkp:oeg8Kp9Abbbaladfgla8KaaaapmxmPsxmPsxmPsxmPsp:oeg8Kp9Abbbaladfgla8Ka8La8MpmwDKYqk8AExm35Ps8E8Fgacep:neaaahp9op:bep9rgap:oeghp9Abbbaladfglahaaaapmlvorlvorlvorlvorp:oeghp9AbbbaladfglahaaaapmwDqkwDqkwDqkwDqkp:oeghp9AbbbaladfglahaaaapmxmPsxmPsxmPsxmPsp:oeg8Kp9AbbbaladfhlaoczfgoaC6mbxdkkaCTmbaXaEfhrcbhocbalcl4gl9Rc8FGhiavaEfpbdbhhinaravcj;cbfaofpblbg8Ka8Aaofpblbg8LpmbzeHdOiAlCvXoQrLg8MaKaofpblbg8NaYaofpblbgypmbzeHdOiAlCvXoQrLg8PpmbezHdiOAlvCXorQLgaaip:Reaaalp:Tep9qgaahp9rghp9Abbbaradfgrahaaaapmlvorlvorlvorlvorp9rghp9AbbbaradfgrahaaaapmwDqkwDqkwDqkwDqkp9rghp9AbbbaradfgrahaaaapmxmPsxmPsxmPsxmPsp9rghp9Abbbaradfgraha8Ma8PpmwDKYqk8AExm35Ps8E8Fgaaip:Reaaalp:Tep9qgap9rghp9Abbbaradfgrahaaaapmlvorlvorlvorlvorp9rghp9AbbbaradfgrahaaaapmwDqkwDqkwDqkwDqkp9rghp9AbbbaradfgrahaaaapmxmPsxmPsxmPsxmPsp9rghp9Abbbaradfgraha8Ka8LpmwKDYq8AkEx3m5P8Es8Fg8Ka8NaypmwKDYq8AkEx3m5P8Es8Fg8LpmbezHdiOAlvCXorQLgaaip:Reaaalp:Tep9qgap9rghp9Abbbaradfgrahaaaapmlvorlvorlvorlvorp9rghp9AbbbaradfgrahaaaapmwDqkwDqkwDqkwDqkp9rghp9AbbbaradfgrahaaaapmxmPsxmPsxmPsxmPsp9rghp9Abbbaradfgraha8Ka8LpmwDKYqk8AExm35Ps8E8Fgaaip:Reaaalp:Tep9qgap9rghp9Abbbaradfgrahaaaapmlvorlvorlvorlvorp9rghp9AbbbaradfgrahaaaapmwDqkwDqkwDqkwDqkp9rghp9AbbbaradfgrahaaaapmxmPsxmPsxmPsxmPsp9rghp9AbbbaradfhraoczfgoaC6mbkkaEclfgEad6mbkdnaXavcjdf9hmbaAad2goTmbaOavcjdfao;8qbbkdnammbavaXaAcufad2fad;8qbbkaAaHfhHc9:hoaQhPaQmbxlkkaeTmbaDalfhrcbhocuhlinaralaD9RglfaD6mdasaeao9Raoasfae6Eaofgoae6mbkaial9RhPkcbc99axaP9RakSEhoxekc9:hokavcj;kbf8Kjjjjbaokwbz:bjjjbkpPesu8Jjjjjbc;ae9Rgv8Kjjjjbc9:hodnalaeci9UgrcHf6mbcuhoaiRbbgwc;WeGc;Ge9hmbawcsGgwce0mbavc;abfcFecje;8kbav9cu83iUav9cu83i8Wav9cu83iyav9cu83iaav9cu83iKav9cu83izav9cu83iwav9cu83ibaialfc9WfhDaicefgiarfhqdndnaeci9pmbaqhexekcmcsawceSEhkcbhxcbhmaqhecbhlcbhoindndnaiRbbgrc;Ve0mbavc;abfaoarcu7gPcl4fcsGcitfgwydlhsawydbhzdndnarcsGgwak9pmbavalaPfcsGcdtfydbaxawEhraxawTgHfhxxekdnaeaD9nmbc9:hoxokdndnawcsSmbcehHamawcetfcWfhrxekaecefhrae8SbbgwcFeGhPdndnawcu9mmbarhexekaecvfheaPcFbGhPcrhwdninar8SbbgHcFbGawtaPVhPaHcu9kmearcefhrawcrfgwc8J9hmbxdkkarcefhekcehHaPce4cbaPceG9R7amfhrkarhmkavc;abfaocitfgwarBdbawasBdlavalcdtfarBdbavc;abfaocefcsGcitfgwazBdbawarBdlaocdfhoaHalfhldnadcd9hmbabar87elabas87edabaz87ebabcofhbxdkabarBdwabasBdlabazBdbabcxfhbxekdnarcpe0mbavalaDarcsGfRbbgwcl4gP9RcsGcdtfydbaxcefgsaPEhravalaw9RcsGcdtfydbasaPTgzfgsawcsGgPEhwaPThPdndnadcd9hmbabaw87elabar87edabax87ebcohHxekabawBdwabarBdlabaxBdbcxhHkavalcdtfaxBdbavc;abfaocitfgOarBdbaOaxBdlavalcefglcsGcdtfarBdbavc;abfaocefcsGcitfgOawBdbaOarBdlavalazfglcsGcdtfawBdbavc;abfaocdfcsGcitfgraxBdbarawBdlaocifhoabaHfhbalaPfhlasaPfhxxekdnaeaD9nmbc9:hoxlkaxcbaeRbbgwEgHarc;:eSgrfhsawcsGhOdndnawcl4gAmbascefhzxekashzavalaA9RcsGcdtfydbhskdndnaOmbazcefhxxekazhxavalaw9RcsGcdtfydbhzkdndnarTmbaecefhrxekaecdfhrae8SbegPcFeGhwdnaPcu9kmbaecofhHawcFbGhwcrhedninar8SbbgPcFbGaetawVhwaPcu9kmearcefhraecrfgec8J9hmbkaHhrxekarcefhrkawce4cbawceG9R7amfgmhHkdndnaAcsSmbarhwxekarcefhwar8SbbgecFeGhPdnaecu9kmbarcvfhsaPcFbGhPcrhedninaw8SbbgrcFbGaetaPVhParcu9kmeawcefhwaecrfgec8J9hmbkashwxekawcefhwkaPce4cbaPceG9R7amfgmhskdndnaOcsSmbawhexekawcefheaw8SbbgrcFeGhPdnarcu9kmbawcvfhzaPcFbGhPcrhrdninae8SbbgwcFbGartaPVhPawcu9kmeaecefhearcrfgrc8J9hmbkazhexekaecefhekaPce4cbaPceG9R7amfgmhzkdndnadcd9hmbabaz87elabas87edabaH87ebcohrxekabazBdwabasBdlabaHBdbcxhrkavc;abfaocitfgwasBdbawaHBdlavalcdtfaHBdbavc;abfaocefcsGcitfgwazBdbawasBdlavalcefglcsGcdtfasBdbavc;abfaocdfcsGcitfgwaHBdbawazBdlavalaATaAcsSVfglcsGcdtfazBdbalaOTaOcsSVfhlaocifhoabarfhbkaocsGhoalcsGhlaicefgiaq6mbkkcbc99aeaDSEhokavc;aef8Kjjjjbaok:clevu8Jjjjjbcz9Rhvdnalaecvf9pmbc9:skdnaiRbbc;:eGc;qeSmbcuskav9cb83iwaicefhoaialfc98fhrdnaeTmbdnadcdSmbcbhwindnaoar6mbc9:skaocefhlao8SbbgicFeGhddndnaicu9mmbalhoxekaocvfhoadcFbGhdcrhidninal8SbbgDcFbGaitadVhdaDcu9kmealcefhlaicrfgic8J9hmbxdkkalcefhokabawcdtfadc8Etc8F91adcd47avcwfadceGcdtVglydbfgiBdbalaiBdbawcefgwae9hmbxdkkcbhwindnaoar6mbc9:skaocefhlao8SbbgicFeGhddndnaicu9mmbalhoxekaocvfhoadcFbGhdcrhidninal8SbbgDcFbGaitadVhdaDcu9kmealcefhlaicrfgic8J9hmbxdkkalcefhokabawcetfadc8Etc8F91adcd47avcwfadceGcdtVglydbfgi87ebalaiBdbawcefgwae9hmbkkcbc99aoarSEk;Toio97eue97aec98Ghedndnadcl9hmbaeTmecbhdinababpbbbgicKp:RecKp:Sep;6eglaicwp:RecKp:Sep;6ealp;Geaiczp:RecKp:Sep;6egvp;Gep;Kep;Legopxbbbbbbbbbbbbbbbbp:2egralpxbbbjbbbjbbbjbbbjgwp9op9rp;Keglpxbb;:9cbb;:9cbb;:9cbb;:9calalp;Meaoaop;Meavaravawp9op9rp;Keglalp;Mep;Kep;Kep;Jep;Negvp;Mepxbbn0bbn0bbn0bbn0grp;KepxFbbbFbbbFbbbFbbbp9oaipxbbbFbbbFbbbFbbbFp9op9qalavp;Mearp;Kecwp:RepxbFbbbFbbbFbbbFbbp9op9qaoavp;Mearp;Keczp:RepxbbFbbbFbbbFbbbFbp9op9qpkbbabczfhbadclfgdae6mbxdkkaeTmbcbhdinabczfgDaDpbbbgipxbbbbbbFFbbbbbbFFgwp9oabpbbbgoaipmbediwDqkzHOAKY8AEgvczp:Reczp:Sep;6eglaoaipmlvorxmPsCXQL358E8FpxFubbFubbFubbFubbp9op;6eavczp:Sep;6egvp;Gealp;Gep;Kep;Legipxbbbbbbbbbbbbbbbbp:2egralpxbbbjbbbjbbbjbbbjgqp9op9rp;Keglpxb;:FSb;:FSb;:FSb;:FSalalp;Meaiaip;Meavaravaqp9op9rp;Keglalp;Mep;Kep;Kep;Jep;Negvp;Mepxbbn0bbn0bbn0bbn0grp;KepxFFbbFFbbFFbbFFbbp9oaiavp;Mearp;Keczp:Rep9qgialavp;Mearp;KepxFFbbFFbbFFbbFFbbp9oglpmwDKYqk8AExm35Ps8E8Fp9qpkbbabaoawp9oaialpmbezHdiOAlvCXorQLp9qpkbbabcafhbadclfgdae6mbkkk;2ileue97euo97dnaec98GgiTmbcbheinabcKfpx:ji:1S:ji:1S:ji:1S:ji:1SabpbbbglabczfgvpbbbgopmlvorxmPsCXQL358E8Fgrczp:Segwpxibbbibbbibbbibbbp9qp;6egDp;NegqaDaDp;MegDaDp;KealaopmbediwDqkzHOAKY8AEgDczp:Reczp:Sep;6eglalp;MeaDczp:Sep;6egoaop;Mearczp:Reczp:Sep;6egrarp;Mep;Kep;Kep;Lepxbbbbbbbbbbbbbbbbp:4ep;Jep;Mepxbbn0bbn0bbn0bbn0gDp;KepxFFbbFFbbFFbbFFbbgkp9oaqaop;MeaDp;Keczp:Rep9qgoaqalp;MeaDp;Keakp9oaqarp;MeaDp;Keczp:Rep9qgDpmwDKYqk8AExm35Ps8E8Fglp5eawclp:RegqpEi:T:j83ibavalp5baqpEd:T:j83ibabcwfaoaDpmbezHdiOAlvCXorQLgDp5eaqpEe:T:j83ibabaDp5baqpEb:T:j83ibabcafhbaeclfgeai6mbkkkuee97dnadcd4ae2c98GgeTmbcbhdinababpbbbgicwp:Recwp:Sep;6eaicep:SepxbbjFbbjFbbjFbbjFp9opxbbjZbbjZbbjZbbjZp:Uep;Mepkbbabczfhbadclfgdae6mbkkk:Sodw97euaec98Ghedndnadcl9hmbaeTmecbhdinabpxbbuJbbuJbbuJbbuJabpbbbgicKp:TeglaicYp:Tep9qgvcdp:Teavp9qgvclp:Teavp9qgop;6ep;Negvaicwp:RecKp:SegraipxFbbbFbbbFbbbFbbbgwp9ogDp:Uep;6ep;Mepxbbn0bbn0bbn0bbn0gqp;Kecwp:RepxbFbbbFbbbFbbbFbbp9oavaDarp:Xeaiczp:RecKp:Segip:Uep;6ep;Meaqp;Keawp9op9qavaDaraip:Uep:Xep;6ep;Meaqp;Keczp:RepxbbFbbbFbbbFbbbFbp9op9qavaoalcep:Rep9oalpxebbbebbbebbbebbbp9op9qp;6ep;Meaqp;KecKp:Rep9qpkbbabczfhbadclfgdae6mbxdkkaeTmbcbhdinabczfgkpxbFu9hbFu9hbFu9hbFu9habpbbbglakpbbbgrpmlvorxmPsCXQL358E8Fgvczp:TegqavcHp:Tep9qgicdp:Teaip9qgiclp:Teaip9qgicwp:Teaip9qgop;6ep;NegialarpmbediwDqkzHOAKY8AEgDpxFFbbFFbbFFbbFFbbglp9ograDczp:Segwp:Ueavczp:Reczp:SegDp:Xep;6ep;Mepxbbn0bbn0bbn0bbn0gvp;Kealp9oaiarawaDp:Uep:Xep;6ep;Meavp;Keczp:Rep9qgwaiaoaqcep:Rep9oaqpxebbbebbbebbbebbbp9op9qp;6ep;Meavp;Keczp:ReaiaDarp:Uep;6ep;Meavp;Kealp9op9qgipmwDKYqk8AExm35Ps8E8FpkbbabawaipmbezHdiOAlvCXorQLpkbbabcafhbadclfgdae6mbkkk9teiucbcbydj:G:cjbgeabcifc98GfgbBdj:G:cjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaikkxebcj:Gdklz:zbb",t=new Uint8Array([0,97,115,109,1,0,0,0,1,4,1,96,0,0,3,3,2,0,0,5,3,1,0,1,12,1,0,10,22,2,12,0,65,0,65,0,65,0,252,10,0,0,11,7,0,65,0,253,15,26,11]),a=new Uint8Array([32,0,65,2,1,106,34,33,3,128,11,4,13,64,6,253,10,7,15,116,127,5,8,12,40,16,19,54,20,9,27,255,113,17,42,67,24,23,146,148,18,14,22,45,70,69,56,114,101,21,25,63,75,136,108,28,118,29,73,115]);if(typeof WebAssembly!="object")return{supported:!1};var n=WebAssembly.validate(t)?o(e):o(i),s,r=WebAssembly.instantiate(n,{}).then(function(m){s=m.instance,s.exports.__wasm_call_ctors()});function o(m){for(var M=new Uint8Array(m.length),w=0;w<m.length;++w){var x=m.charCodeAt(w);M[w]=x>96?x-97:x>64?x-39:x+4}for(var y=0,w=0;w<m.length;++w)M[y++]=M[w]<60?a[M[w]]:(M[w]-60)*64+M[++w];return M.buffer.slice(0,y)}function c(m,M,w,x,y,_,v){var S=m.exports.sbrk,R=x+3&-4,T=S(R*y),I=S(_.length),D=new Uint8Array(m.exports.memory.buffer);D.set(_,I);var P=M(T,x,y,I,_.length);if(P==0&&v&&v(T,R,y),w.set(D.subarray(T,T+x*y)),S(T-S(0)),P!=0)throw new Error("Malformed buffer data: "+P)}var h={NONE:"",OCTAHEDRAL:"meshopt_decodeFilterOct",QUATERNION:"meshopt_decodeFilterQuat",EXPONENTIAL:"meshopt_decodeFilterExp",COLOR:"meshopt_decodeFilterColor"},d={ATTRIBUTES:"meshopt_decodeVertexBuffer",TRIANGLES:"meshopt_decodeIndexBuffer",INDICES:"meshopt_decodeIndexSequence"},p=[],u=0;function l(m){var M={object:new Worker(m),pending:0,requests:{}};return M.object.onmessage=function(w){var x=w.data;M.pending-=x.count,M.requests[x.id][x.action](x.value),delete M.requests[x.id]},M}function b(m){for(var M="self.ready = WebAssembly.instantiate(new Uint8Array(["+new Uint8Array(n)+"]), {}).then(function(result) { result.instance.exports.__wasm_call_ctors(); return result.instance; });self.onmessage = "+f.name+";"+c.toString()+f.toString(),w=new Blob([M],{type:"text/javascript"}),x=URL.createObjectURL(w),y=p.length;y<m;++y)p[y]=l(x);for(var y=m;y<p.length;++y)p[y].object.postMessage({});p.length=m,URL.revokeObjectURL(x)}function g(m,M,w,x,y){for(var _=p[0],v=1;v<p.length;++v)p[v].pending<_.pending&&(_=p[v]);return new Promise(function(S,R){var T=new Uint8Array(w),I=++u;_.pending+=m,_.requests[I]={resolve:S,reject:R},_.object.postMessage({id:I,count:m,size:M,source:T,mode:x,filter:y},[T.buffer])})}function f(m){var M=m.data;self.ready.then(function(w){if(!M.id)return self.close();try{var x=new Uint8Array(M.count*M.size);c(w,w.exports[M.mode],x,M.count,M.size,M.source,w.exports[M.filter]),self.postMessage({id:M.id,count:M.count,action:"resolve",value:x},[x.buffer])}catch(y){self.postMessage({id:M.id,count:M.count,action:"reject",value:y})}})}return{ready:r,supported:!0,useWorkers:function(m){b(m)},decodeVertexBuffer:function(m,M,w,x,y){c(s,s.exports.meshopt_decodeVertexBuffer,m,M,w,x,s.exports[h[y]])},decodeIndexBuffer:function(m,M,w,x){c(s,s.exports.meshopt_decodeIndexBuffer,m,M,w,x)},decodeIndexSequence:function(m,M,w,x){c(s,s.exports.meshopt_decodeIndexSequence,m,M,w,x)},decodeGltfBuffer:function(m,M,w,x,y,_){c(s,s.exports[d[y]],m,M,w,x,s.exports[h[_]])},decodeGltfBufferAsync:function(m,M,w,x,y){return p.length>0?g(m,M,w,d[x],h[y]):r.then(function(){var _=new Uint8Array(m*M);return c(s,s.exports[d[x]],_,m,M,w,s.exports[h[y]]),_})}}})();var EM=(function(){var i="b9H79Tebbbe;veC9Geueu9Geub9Gbb9Gsuuuuuuuuuuuu99uueu9Gvuuuuub9Gruuuuuuub9Gouuuuuue999Gvuuuuueu9Gzuuuuuuuuuuu99uuuub9Gquuuuuuu99uueu9GPuuuuuuuuuuu99uueu9Gquuuuuuuu99ueu9Gruuuuuu99eu9Gwuuuuuu99ueu9Giuuue999GDuuuuuuuuueu9Gkuuuuuuuu99uub9Gluuuueu9Gluuuub9Giuuueui3EdilvorlwDiqkrxmPszdHObAAbeAlve9Weiiviebeoweuecj:Gdkr:Sdmo9TW9T9VV95dbH9F9F939H79T9F9J9H229F9Jt9VV7bbz9TW79O9V9Wt9F79P9T9W29P9M95bw8E9TW79O9V9Wt9F79P9T9W29P9M959x9Pt9OcttV9P9I91tW7bD8A9TW79O9V9Wt9F79P9T9W29P9M959x9Pt9O9v9W9K9HtWbqQ9TW79O9V9Wt9F79P9T9W29P9M959t29V9W9W95bkX9TW79O9V9Wt9F79P9T9W29P9M959qV919UWbmQ9TW79O9V9Wt9F79P9T9W29P9M959q9V9P9Ut7bPX9TW79O9V9Wt9F79P9T9W29P9M959t9J9H2WbsP9TW79O9V9Wt9FVW9TW79Obza9TW79O9V9Wt9F9V9Wt9P9T9P96W9wWVtW94SWt9J9O9sW9T9H9WbA59TW79O9V9Wt9F9NW9UWV9HtW9q9V79Pt9P9V9U9sW9T9H9WbCl79IV9RbXDwebcekdKYq:p:1dElbzOk:Q:tekYue99iuQ99eui99Due99xue9:w998Jjjjjbcj;sb9Rgs8Kjjjjbcbhzasc:Cefcbc;Kbz:xjjjb8AdnabaeSmbabaeadcdtz:wjjjb8AkdnamcdGTmbalcrfci4cbyd;y:L:cjbHjjjjbbhHasc:Cefasyd;8egecdtfaHBdbasaecefBd;8ecbhlcbhednadTmbabheadhOinaHaeydbci4fcb86bbaeclfheaOcufgOmbkcbhlabheadhOinaHaeydbgAci4fgCaCRbbgCceaAcrGgAtV86bbaCcu7aA4ceGalfhlaeclfheaOcufgOmbkcualcdtalcFFFFi0Ehekaecbyd;y:L:cjbHjjjjbbhzasc:Cefasyd;8egecdtfazBdbasaecefBd;8ealcd4alfhOcehHinaHgecethHaeaO6mbkcbhXcuaecdtgOaecFFFFi0Ecbyd;y:L:cjbHjjjjbbhHasc:Cefasyd;8egAcdtfaHBdbasaAcefBd;8eaHcFeaOz:xjjjbhQdnadTmbaecufhLcbhKindndnaQabaKcdtfgYydbgAc:v;t;h;Ev2aLGgOcdtfgCydbgHcuSmbceheinazaHcdtfydbaASmdaOaefhHaecefheaQaHaLGgOcdtfgCydbgHcu9hmbkkazaXcdtfaABdbaCaXBdbaXhHaXcefhXkaYaHBdbaKcefgKad9hmbkkaQcbyd;C:L:cjbH:bjjjbbasasyd;8ecufBd;8ekcbh8AcualcefgecdtaecFFFFi0Ecbyd;y:L:cjbHjjjjbbhKasc:Cefasyd;8egecdtfaKBdbasaKBdNeasaecefBd;8ecuadcitadcFFFFe0Ecbyd;y:L:cjbHjjjjbbhEasc:Cefasyd;8egecdtfaEBdbasaEBd:yeasaecefBd;8eascNefabadalcbz:cjjjbcualcdtgealcFFFFi0Eg3cbyd;y:L:cjbHjjjjbbhHasc:Cefasyd;8egOcdtfaHBdbasaOcefBd;8ea3cbyd;y:L:cjbHjjjjbbhXasc:Cefasyd;8egOcdtfaXBdbasaOcefBd;8eaHaXaialavazasc:Cefz:djjjbalcbyd;y:L:cjbHjjjjbbh5asc:Cefasyd;8egOcdtfa5BdbasaOcefBd;8ea3cbyd;y:L:cjbHjjjjbbhOasc:Cefasyd;8egAcdtfaOBdbasaAcefBd;8ea3cbyd;y:L:cjbHjjjjbbhAasc:Cefasyd;8egCcdtfaABdbasaCcefBd;8eaOcFeaez:xjjjbh8EaAcFeaez:xjjjbh8FdnalTmbindnaKa8AgAcefg8AcdtfydbgCaKaAcdtgefydbgOSmbaCaO9RhYaEaOcitfhaa8Faefhha8EaefhLcbhCindndnaaaCcitfydbgQaA9hmbaLaABdbahaABdbxekdnaKaQcdtggfgeclfydbgOaeydbgeSmbaOae9RhOaEaecitfheinaeydbaASmdaecwfheaOcufgOmbkka8FagfgeaAaQaeydbcuSEBdbaLaQaAaLydbcuSEBdbkaCcefgCaY9hmbkka8Aal9hmbkaHhOaXhAa8EhQa8FhCcbheindndnaeaOydbgL9hmbdnaeaAydbgL9hmbaQydbhLdnaCydbgYcu9hmbaLcu9hmba5aefcb86bbxikdnaYcuSmbaLcuSmbaeaYSmbaHaYcdtfydbaHaLcdtfydb9hmba5aefcd86bbxika5aefhadnaeaYSmbaeaLSmbaace86bbxikaacv86bbxdkdnaeaXaLcdtgYfydb9hmbdnaCydbgacuSmbaeaaSmbaQydbggcuSmbaeagSmba8FaYfydbghcuSmbahaLSmba8EaYfydbgYcuSmbaYaLSmbaHaacdtfydbgLaHaYcdtfydb9hmbaLaHagcdtfydbgYSmbaYaHahcdtfydb9hmba5aefcd86bbxika5aefcv86bbxdka5aefcv86bbxeka5aefa5aLfRbb86bbkaOclfhOaAclfhAaQclfhQaCclfhCalaecefge9hmbkdnamcaGTmbcbh8Jindndna5a8Jfg8KRbbg8Lc9:fPlbeebekdndndnaHa8Jcdtfydbgea8J9hmbcbhYcbh8MaqTmednazTmbcbh8Ma8JheinaqazaecdtgefydbfRbbce4a8MVceGh8MaXaefydbgea8J9hmbxikkcbh8Ma8JheinaqaefRbbce4a8MVceGh8MaXaecdtfydbgea8J9hmbxdkka5aefRbbhexeka8JheindnaKaecdtg8AfgeclfydbgOaeydbgeSmbaOae9RhgaEaecitfhhaHa8AfhacbhLinahaLcitfydbgQhednindnaKaecdtgCfgeclfydbgOaeydbgeSmbaOae9RhOaEaecitfheaaydbhAdninaHaeydbcdtfydbaASmeaecwfheaOcufgOTmdxbkkcbhexdkaXaCfydbgeaQ9hmbkcehekaYaeVhYaLcefgLag9hmbkkaXa8Afydbgea8J9hmbka8LclciaYceGEa8MEheka8Kae86bbka8Jcefg8Jal9hmbkkdnaqTmbdndnazTmbazheaHhOalhAindnaqaeydbfRbbceGTmba5aOydbfcv86bbkaeclfheaOclfhOaAcufgAmbxdkkaqheaHhOalhAindnaeRbbceGTmba5aOydbfcv86bbkaecefheaOclfhOaAcufgAmbkkaHhealhAa5hOindna5aeydbfRbbcv9hmbaOcv86bbkaeclfheaOcefhOaAcufgAmbkkamceGTmba5healhOindndnaeRbbcufPlbeebekaecv86bbkaecefheaOcufgOmbkkcbh8Ncualcx2alc;v:Q;v:Qe0Ecbyd;y:L:cjbHjjjjbbh8Kasc:Cefasyd;8egecdtfa8KBdbasaecefBd;8eascbBd:qeas9cb83i1ea8Kaialavazasc1efz:ejjjbhydndnaDmbcbh8PcbhaxekcbhaawhecbhOindnaeIdbJbbbb9ETmbasaacdtfaOBdbaacefhakaeclfheaDaOcefgO9hmbkcuaaal2gecdtaecFFFFi0Ecbyd;y:L:cjbHjjjjbbh8Pasc:Cefasyd;8egecdtfa8PBdbasaecefBd;8ealTmbdnaambcbhaxekarcd4hgdnazTmbaacdthhcbhLa8PhYinaoazaLcdtfydbag2cdtfhQasheaYhOaahAinaOaQaeydbcdtgCfIdbawaCfIdbNUdbaeclfheaOclfhOaAcufgAmbkaYahfhYaLcefgLal9hmbxdkkaacdthhcbhLa8PhYinaoaLag2cdtfhQasheaYhOaahAinaOaQaeydbcdtgCfIdbawaCfIdbNUdbaeclfheaOclfhOaAcufgAmbkaYahfhYaLcefgLal9hmbkkcualc8S2gOalc;D;O;f8U0EgCcbyd;y:L:cjbHjjjjbbheasc:Cefasyd;8egAcdtfaeBdbasaAcefBd;8eaecbaOz:xjjjbhIcbh8RcbhgdnaaTmbcbh8NaCcbyd;y:L:cjbHjjjjbbhgasc:Cefasyd;8egecdtfagBdbasaecefBd;8eagcbaOz:xjjjb8Acuaaal2gecltgOaecFFFFb0Ecbyd;y:L:cjbHjjjjbbh8Rasc:Cefasyd;8egecdtfa8RBdbasaecefBd;8ea8RcbaOz:xjjjb8AamcjjjjdGTmbcualcltgealcFFFFb0Ecbyd;y:L:cjbHjjjjbbh8Nasc:Cefasyd;8egOcdtfa8NBdbasaOcefBd;8ea8Ncbaez:xjjjb8AkdnadTmbcbhQabhOina8KaOclfydbgLcx2fgeIdba8KaOydbgYcx2fgAIdbg8S:tgRa8KaOcwfydbghcx2fgCIdlaAIdlg8U:tg8VNaeIdla8U:tg8WaCIdba8S:tg8XN:tg8Ya8YNa8WaCIdwaAIdwg8Z:tg80NaeIdwa8Z:tg8Wa8VN:tg81a81Na8Wa8XNaRa80N:tg80a80NMMg8V:rhBa8Yh8Xa80h8Wa81hRdna8VJbbbb9EgATmba8YaB:vh8Xa80aB:vh8Wa81aB:vhRkaIaHaYcdtfydbgCc8S2fgeaRaB:rg8VaRNNg83aeIdbMUdbaea8Wa8Va8WNgUNg85aeIdlMUdlaea8Xa8Va8XNg86Ng87aeIdwMUdwaeaRaUNgUaeIdxMUdxaea86aRNg88aeIdzMUdzaea8Wa86Ng89aeIdCMUdCaeaRa8Va8Xa8ZNaRa8SNa8Ua8WNMM:mg8:Ng86NgRaeIdKMUdKaea8Wa86Ng8WaeId3MUd3aea8Xa86Ng8XaeIdaMUdaaea86a8:Ng86aeId8KMUd8Kaea8VaeIdyMUdyaIaHaLcdtfydbgLc8S2fgea83aeIdbMUdbaea85aeIdlMUdlaea87aeIdwMUdwaeaUaeIdxMUdxaea88aeIdzMUdzaea89aeIdCMUdCaeaRaeIdKMUdKaea8WaeId3MUd3aea8XaeIdaMUdaaea86aeId8KMUd8Kaea8VaeIdyMUdyaIaHahcdtfydbgYc8S2fgea83aeIdbMUdbaea85aeIdlMUdlaea87aeIdwMUdwaeaUaeIdxMUdxaea88aeIdzMUdzaea89aeIdCMUdCaeaRaeIdKMUdKaea8WaeId3MUd3aea8XaeIdaMUdaaea86aeId8KMUd8Kaea8VaeIdyMUdydna8NTmbdnaATmba8YaB:vh8Ya80aB:vh80a81aB:vh81ka8NaCcltfgeaBJbbbZNgRa80Ng8VaeIdlMUdlaeaRa8YNg8WaeIdwMUdwaeaRa81Ng8XaeIdbMUdbaeaRa8S:ma81Na8Ua80N:ta8Za8YN:tNgRaeIdxMUdxa8NaLcltfgea8VaeIdlMUdlaea8WaeIdwMUdwaea8XaeIdbMUdbaeaRaeIdxMUdxa8NaYcltfgea8VaeIdlMUdlaea8WaeIdwMUdwaea8XaeIdbMUdbaeaRaeIdxMUdxkaOcxfhOaQcifgQad6mbkkdnalTmbJq;x8J88J;n;m;m89J:v:;;w8ZamczGEamc;abGEh80cbhOaHhCazhQaIhea8KhAindnaOaCydb9hmbaOhLdnazTmbaQydbhLka80hRdnaqTmbJbbjZa80aqaLfRbbclGEhRkaecxfgLaLIdbJbbbbMUdbaeczfgLaLIdbJbbbbMUdbaecCfgLaLIdbJbbbbMUdbaeaRaecyfgLIdbg8YNgRaeIdbMUdbaeclfgYaRaYIdbMUdbaecwfgYaRaYIdbMUdbaecKfgYaYIdbaAIdbg8WaRN:tUdbaAcwfIdbh8Vaec3fgYaYIdbaRaAclfIdbg8XN:tUdbaecafgYaYIdbaRa8VN:tUdbaec8KfgYIdbh81aLa8YaRMUdbaYa81aRa8Va8VNa8Wa8WNa8Xa8XNMMNMUdbkaCclfhCaQclfhQaec8SfheaAcxfhAalaOcefgO9hmbkkdnadTmbcbh8AabhLinaba8AcdtfhYcbheindna5aLaefydbgCfRbbgOTmba5aYaec:G:G:cjbfydbcdtfydbgQfRbbcFeGgATmbdnaOclSghmbaOci6mbaAclSmbaAcd0mekdnaOcd0mba8EaCcdtfydbaQ9hmekdnaAcd0mba8FaQcdtfydbaC9hmekdndnahmbaAcl9hmekaOciSmeaAciSmekJbbbZJbbbZJbbacaAcdSEaOcdSEhUdna8KaYaec:K:G:cjbfydbcdtfydbcx2fgOIdwa8KaCcx2fgAIdwg86:tg8Sa8KaQcx2fghIdwa86:tg8Xa8XNahIdbaAIdbg8U:tg80a80NahIdlaAIdlg8Z:tg8Va8VNMMg81Na8Xa8Sa8XNaOIdba8U:tg83a80Na8VaOIdla8Z:tg85NMMg8WN:tg8Ya8YNa83a81Na80a8WN:tgRaRNa85a81Na8Va8WN:tg8Wa8WNMMgBJbbbb9ETmba8YaB:rgB:vh8Ya8WaB:vh8WaRaB:vhRkaUa81:rNgBa8Ya86NaRa8UNa8Za8WNMM:mg81Ng87a81Nh88a80a85Na8Va83N:tg81a81Na8Va8SNa8Xa85N:tg8Va8VNa8Xa83Na80a8SN:tg8Xa8XNMMg83:rh80a8Ya87Nh85a8Wa87Nh89aRa87Nh87a8WaBa8YNg8SNh8:a8SaRNhZaRaBa8WNgnNhca8Ya8SNh8Ya8WanNh8WaRaBaRNNh8Sdna83Jbbbb9ETmba81a80:vh81a8Xa80:vh8Xa8Va80:vh8VkaIaHaCcdtfydbc8S2fgOaOIdba8Sa8VaUa80:rNgRa8VNNMg80MUdbaOa8Wa8XaRa8XNg8SNMg83aOIdlMUdlaOa8Ya81aRa81Ng8WNMg8YaOIdwMUdwaOaca8Va8SNMg8SaOIdxMUdxaOaZa8Wa8VNMgUaOIdzMUdzaOa8:a8Xa8WNMg8WaOIdCMUdCaOa87a8VaRa81a86Na8Va8UNa8Za8XNMMg86:mNgRNMg8VaOIdKMUdKaOa89a8XaRNMg8XaOId3MUd3aOa85a81aRNMg81aOIdaMUdaaOa88a86aRN:tgRaOId8KMUd8KaOaBaOIdyMUdyaIaHaQcdtfydbc8S2fgOa80aOIdbMUdbaOa83aOIdlMUdlaOa8YaOIdwMUdwaOa8SaOIdxMUdxaOaUaOIdzMUdzaOa8WaOIdCMUdCaOa8VaOIdKMUdKaOa8XaOId3MUd3aOa81aOIdaMUdaaOaRaOId8KMUd8KaOaBaOIdyMUdykaeclfgecx9hmbkaLcxfhLa8Acifg8Aad6mbkkdnamcjeGTmbalTmbcbh9cindnaKa9cgecdtgOfydbghaKaecefg9ccdtfydbg8M9pmba8Kaecx2fhDaIaHaOfydbgCc8S2fh8AindnaHaEahcitfgeydbgLcdtfydbg8JaC0mbaeydlh8LcuhAaLheindnaKaecdtgYfgeclfydbgOaeydbgeSmbaOae9RhOaEaecitfheindnaHaeydbcdtfydbaC9hmbaAcu9hhQaLhAaQmbaeclfydbhAkaecwfheaOcufgOmbkkaXaYfydbgeaL9hmbkaAaLSmbaAcuSmba8KaLcx2fgeIdbaDIdbg81:tgRa8Ka8Lcx2fgOIdlaDIdlg80:tg8XNaeIdla80:tg8VaOIdba81:tg8YN:tg86a8KaAcx2fgAIdba81:tg8Za8VNaAIdla80:tg83aRN:tg8SNa8VaOIdwaDIdwgB:tg8UNaeIdwaB:tg8Wa8XN:tg85a83a8WNaAIdwaB:tg87a8VN:tgUNa8Wa8YNaRa8UN:tg88a87aRNa8Za8WN:tg89NMMa86a86Na85a85Na88a88NMM:rJ:A:z9z:;Na8Sa8SNaUaUNa89a89NMM:rN9Gmbdna8Ua8Wa8WNaRaRNa8Va8VNMMg8SNa8Wa8Ua8WNa8YaRNa8Va8XNMMg86N:tg8Ua8UNa8Ya8SNaRa86N:tg8Ya8YNa8Xa8SNa8Va86N:tg86a86NMMg8XJbbbb9ETmba8Ua8X:rg8X:vh8Ua86a8X:vh86a8Ya8X:vh8Yka8S:rg8Xa8UaBNa8Ya81Na80a86NMM:mgUNg85aUNhUa8Ua85Nh88a86a85Nh89a8Ya85Nh8:a86a8Xa8UNg85NhZa85a8YNhna8Ya8Xa86NgcNhJa8Ua85Nh8Ua86acNh86a8Ya8Xa8YNNh85dna87a8SNa8Wa87a8WNa8ZaRNa8Va83NMMg8YN:tg8Wa8WNa8Za8SNaRa8YN:tgRaRNa83a8SNa8Va8YN:tg8Va8VNMMg8YJbbbb9ETmba8Wa8Y:rg8Y:vh8Wa8Va8Y:vh8VaRa8Y:vhRka8Aa8AIdba85aRa8XaRNNMg8SMUdba8Aa86a8Va8Xa8VNg8ZNMg86a8AIdlMUdla8Aa8Ua8Wa8Xa8WNg8YNMg8Ua8AIdwMUdwa8AaJaRa8ZNMg8Za8AIdxMUdxa8Aana8YaRNMg83a8AIdzMUdza8AaZa8Va8YNMg85a8AIdCMUdCa8Aa8:aRa8Xa8WaBNaRa81Na80a8VNMMg81:mNg8YNMgRa8AIdKMUdKa8Aa89a8Va8YNMg8Va8AId3MUd3a8Aa88a8Wa8YNMg8Wa8AIdaMUdaa8AaUa81a8YN:tg8Ya8AId8KMUd8Ka8Aa8Xa8XMg8Xa8AIdyMUdyaIa8Jc8S2fgea8SaeIdbMUdbaea86aeIdlMUdlaea8UaeIdwMUdwaea8ZaeIdxMUdxaea83aeIdzMUdzaea85aeIdCMUdCaeaRaeIdKMUdKaea8VaeId3MUd3aea8WaeIdaMUdaaea8YaeId8KMUd8Kaea8XaeIdyMUdykahcefgha8M9hmbkka9cal9hmbkkdnadTmbaaTmbcbhYinJbbbbh80a8KabaYcdtfgeclfydbgLcx2fgOIdwa8Kaeydbghcx2fgAIdwg8Z:tg8Va8VNaOIdbaAIdbg83:tg8Wa8WNaOIdlaAIdlg85:tg8Xa8XNMMg8Sa8Kaecwfydbg8Acx2fgeIdwa8Z:tg8YNa8Va8YNa8WaeIdba83:tg81Na8XaeIdla85:tgBNMMgRa8VN:tJbbbbJbbjZa8Sa8Ya8YNa81a81NaBaBNMMg8UNaRaRN:tg86:va86Jbbbb9BEg86Nh88a8Ua8VNaRa8YN:ta86Nh89a8SaBNaRa8XN:ta86Nh8:a8Ua8XNaRaBN:ta86NhZa8Sa81NaRa8WN:ta86Nhna8Ua8WNaRa81N:ta86Nhca8WaBNa8Xa81N:tgRaRNa8Xa8YNa8VaBN:tgRaRNa8Va81Na8Wa8YN:tgRaRNMM:rJbbbZNhRa8Pahaa2g8JcdtfhOa8Pa8Aaa2g8McdtfhAa8PaLaa2gDcdtfhCa8Z:mhJa85:mh9ea83:mhTascjdfheaahQJbbbbhBJbbbbh86Jbbbbh8SJbbbbh8UJbbbbh8ZJbbbbh83Jbbbbh85Jbbbbh87JbbbbhUinaecwfaRa89aCIdbaOIdbg8Y:tg8XNa88aAIdba8Y:tg81NMg8VNUdbaeclfaRaZa8XNa8:a81NMg8WNUdbaeaRaca8XNana81NMg8XNUdbaecxfaRaJa8VNa9ea8WNa8YaTa8XNMMMg8YNUdbaRa8Va8WNNa8ZMh8ZaRa8Va8XNNa8UMh8UaRa8Wa8XNNa8SMh8SaRa8Ya8YNNaUMhUaRa8Va8YNNa87Mh87aRa8Wa8YNNa85Mh85aRa8Xa8YNNa83Mh83aRa8Va8VNNa86Mh86aRa8Wa8WNNaBMhBaRa8Xa8XNNa80Mh80aOclfhOaCclfhCaAclfhAaeczfheaQcufgQmbkagahc8S2fgea80aeIdbMUdbaeaBaeIdlMUdlaea86aeIdwMUdwaea8SaeIdxMUdxaea8UaeIdzMUdzaea8ZaeIdCMUdCaea83aeIdKMUdKaea85aeId3MUd3aea87aeIdaMUdaaeaUaeId8KMUd8KaeaRaeIdyMUdyagaLc8S2fgea80aeIdbMUdbaeaBaeIdlMUdlaea86aeIdwMUdwaea8SaeIdxMUdxaea8UaeIdzMUdzaea8ZaeIdCMUdCaea83aeIdKMUdKaea85aeId3MUd3aea87aeIdaMUdaaeaUaeId8KMUd8KaeaRaeIdyMUdyaga8Ac8S2fgea80aeIdbMUdbaeaBaeIdlMUdlaea86aeIdwMUdwaea8SaeIdxMUdxaea8UaeIdzMUdzaea8ZaeIdCMUdCaea83aeIdKMUdKaea85aeId3MUd3aea87aeIdaMUdaaeaUaeId8KMUd8KaeaRaeIdyMUdya8Ra8JcltfhLcbhOaahCinaLaOfgeascjdfaOfgAIdbaeIdbMUdbaeclfgQaAclfIdbaQIdbMUdbaecwfgQaAcwfIdbaQIdbMUdbaecxfgeaAcxfIdbaeIdbMUdbaOczfhOaCcufgCmbka8RaDcltfhLcbhOaahCinaLaOfgeascjdfaOfgAIdbaeIdbMUdbaeclfgQaAclfIdbaQIdbMUdbaecwfgQaAcwfIdbaQIdbMUdbaecxfgeaAcxfIdbaeIdbMUdbaOczfhOaCcufgCmbka8Ra8McltfhLcbhOaahCinaLaOfgeascjdfaOfgAIdbaeIdbMUdbaeclfgQaAclfIdbaQIdbMUdbaecwfgQaAcwfIdbaQIdbMUdbaecxfgeaAcxfIdbaeIdbMUdbaOczfhOaCcufgCmbkaYcifgYad6mbkkcbhAdndnamcwGgSmbJbbbbh86cbh9hcbh9icbh6xekcbh9ha3cbyd;y:L:cjbHjjjjbbh6asc:Cefasyd;8egecdtfa6BdbasaecefBd;8ecua6alabadaHz:fjjjbgCcltaCcjjjjiGEcbyd;y:L:cjbHjjjjbbh9iasc:Cefasyd;8egecdtfa9iBdbasaecefBd;8ea9iaCa6a8Kalz:gjjjbJFFuuh86aCTmba9iheaChOinaeIdbgRa86a86aR9EEh86aeclfheaOcufgOmbkaCh9hkdnalTmbaKclfheaKydbhCa5hOalhQcbhAincbaeydbgLaC9RaORbbcpeGEaAfhAaOcefhOaeclfheaLhCaQcufgQmbkaAce4hAkcuadaA9Rcifg9kcx2a9kc;v:Q;v:Qe0Ecbyd;y:L:cjbHjjjjbbh0asc:Cefasyd;8egecdtfa0BdbasaecefBd;8ecua9kcdta9kcFFFFi0Ecbyd;y:L:cjbHjjjjbbh9masc:Cefasyd;8egecdtfa9mBdbasaecefBd;8ea3cbyd;y:L:cjbHjjjjbbh9nasc:Cefasyd;8egecdtfa9nBdbasaecefBd;8ealcbyd;y:L:cjbHjjjjbbh9oasc:Cefasyd;8egecdtfa9oBdbasaecefBd;8eaxaxNayJbbjZamclGEg9pa9pN:vh87JbbbbhUdnadak9nmbdna9kci6mbamcjdGh9qaaclth9ra0cwfh9sJbbbbh85JbbbbhUinascNefabadalaHz:cjjjbabh8Acbh3cbh9tinaba9tcdtfh8McbheindnaHa8AaefydbgAcdtghfydbgCaHa8Maec:W:G:cjbfydbcdtfydbgOcdtg8JfydbgQSmba5aOfRbbgYco2a5aAfRbbgLfRb;a:G:cjbg8LaLco2aYfgDRb;a:G:cjbg9cVcFeGTmbdnaQaC9nmbaDRb;W:G:cjbcFeGmekdnaLcufcFeGce0mbaYTmba8EahfydbaO9hmekdnaLTmbaYcufcFeGce0mba8Fa8JfydbaA9hmeka0a3cx2fgCaOaAa9ccFeGgQEBdlaCaAaOaQEBdbaCaQa8LGcb9hBdwa3cefh3kaeclfgecx9hmbkdna9tcifg9tad9pmba8Acxfh8Aa3cifa9k9nmekka3TmdcbhDinaIaHa0aDcx2fghydbgLcdtgCfydbg8Jc8S2fgeIdwa8KahydlgYcx2fgOIdwg8WNaeIdzaOIdbg8XNaeIdaMgRaRMMa8WNaeIdlaOIdlg8YNaeIdCa8WNaeId3MgRaRMMa8YNaeIdba8XNaeIdxa8YNaeIdKMgRaRMMa8XNaeId8KMMM:lhRJbbbbJbbjZaeIdyg8V:va8VJbbbb9BEh8Vdndnahydwg8MmbJFFuuhBxekJbbbbJbbjZaIaHaYcdtfydbc8S2fgeIdyg81:va81Jbbbb9BEaeIdwa8KaLcx2fgOIdwg81NaeIdzaOIdbg80NaeIdaMgBaBMMa81NaeIdlaOIdlgBNaeIdCa81NaeId3Mg81a81MMaBNaeIdba80NaeIdxaBNaeIdKMg81a81MMa80NaeId8KMMM:lNhBka8VaRNh80dnaaTmbagaLc8S2fgAIdwa8WNaAIdza8XNaAIdaMgRaRMMa8WNaAIdla8YNaAIdCa8WNaAId3MgRaRMMa8YNaAIdba8XNaAIdxa8YNaAIdKMgRaRMMa8XNaAId8KMMMhRa8PaYaa2gQcdtfhOa8RaLaa2g8AcltfheaAIdyh81aahAinaOIdbg8Va8Va81NaecxfIdba8WaecwfIdbNa8XaeIdbNa8YaeclfIdbNMMMg8Va8VM:tNaRMhRaOclfhOaeczfheaAcufgAmbkaR:lgRa81aRa819DEaRa9qEh8Sdndna8MmbJbbbbhRxekagaYc8S2fgAIdwa8KaLcx2fgeIdwg8WNaAIdzaeIdbg8XNaAIdaMgRaRMMa8WNaAIdlaeIdlg8YNaAIdCa8WNaAId3MgRaRMMa8YNaAIdba8XNaAIdxa8YNaAIdKMgRaRMMa8XNaAId8KMMMhRa8Pa8AcdtfhOa8RaQcltfheaAIdyh81aahAinaOIdbg8Va8Va81NaecxfIdba8WaecwfIdbNa8XaeIdbNa8YaeclfIdbNMMMg8Va8VM:tNaRMhRaOclfhOaeczfheaAcufgAmbkaR:lgRa81aRa819DEaRa9qEhRka80a8SMh80aBaRMhBdndndna5aLfRbbc9:fPibeedkdna8Fa8Ea8EaCfydbaYSEaXaCfydbgQcdtfydbgCcu9hmbaXaYcdtfydbhCkagaQc8S2fgAIdwa8KaCcx2fgeIdwg8WNaAIdzaeIdbg8XNaAIdaMgRaRMMa8WNaAIdlaeIdlg8YNaAIdCa8WNaAId3MgRaRMMa8YNaAIdba8XNaAIdxa8YNaAIdKMgRaRMMa8XNaAId8KMMMhRa8PaCaa2g8AcdtfhOa8RaQaa2g8JcltfheaAIdyh81aahAinaOIdbg8Va8Va81NaecxfIdba8WaecwfIdbNa8XaeIdbNa8YaeclfIdbNMMMg8Va8VM:tNaRMhRaOclfhOaeczfheaAcufgAmbkaR:lgRa81aRa819DEaRa9qEh8Sdndna8MmbJbbbbhRxekagaCc8S2fgAIdwa8KaQcx2fgeIdwg8WNaAIdzaeIdbg8XNaAIdaMgRaRMMa8WNaAIdlaeIdlg8YNaAIdCa8WNaAId3MgRaRMMa8YNaAIdba8XNaAIdxa8YNaAIdKMgRaRMMa8XNaAId8KMMMhRa8Pa8JcdtfhOa8Ra8AcltfheaAIdyh81aahAinaOIdbg8Va8Va81NaecxfIdba8WaecwfIdbNa8XaeIdbNa8YaeclfIdbNMMMg8Va8VM:tNaRMhRaOclfhOaeczfheaAcufgAmbkaR:lgRa81aRa819DEaRa9qEhRka80a8SMh80aBaRMhBxdkaXaCfydbgCaLSmbaHaYcdtfydbh8Aindndna8EaCcdtgQfydbgecuSmbaHaecdtfydba8ASmekdna8FaQfydbgecuSmbaHaecdtfydba8ASmekaYhekagaCc8S2fgAIdwa8Kaecx2fgOIdwg8WNaAIdzaOIdbg8XNaAIdaMgRaRMMa8WNaAIdlaOIdlg8YNaAIdCa8WNaAId3MgRaRMMa8YNaAIdba8XNaAIdxa8YNaAIdKMgRaRMMa8XNaAId8KMMMhRa8Paeaa2cdtfhOa8RaCaa2cltfheaAIdyh81aahAinaOIdbg8Va8Va81NaecxfIdba8WaecwfIdbNa8XaeIdbNa8YaeclfIdbNMMMg8Va8VM:tNaRMhRaOclfhOaeczfheaAcufgAmbka80aR:lgRa81aRa819DEaRa9qEMh80aXaQfydbgCaL9hmbkkdna5aYfRbbgeciSmbaecl9hmeka8MTmbaXaYcdtfydbgCaYSmbindndna8EaCcdtgQfydbgecuSmbaHaecdtfydba8JSmekdna8FaQfydbgecuSmbaHaecdtfydba8JSmekaLhekagaCc8S2fgAIdwa8Kaecx2fgOIdwg8WNaAIdzaOIdbg8XNaAIdaMgRaRMMa8WNaAIdlaOIdlg8YNaAIdCa8WNaAId3MgRaRMMa8YNaAIdba8XNaAIdxa8YNaAIdKMgRaRMMa8XNaAId8KMMMhRa8Paeaa2cdtfhOa8RaCaa2cltfheaAIdyh81aahAinaOIdbg8Va8Va81NaecxfIdba8WaecwfIdbNa8XaeIdbNa8YaeclfIdbNMMMg8Va8VM:tNaRMhRaOclfhOaeczfheaAcufgAmbkaBaR:lgRa81aRa819DEaRa9qEMhBaXaQfydbgCaY9hmbkkahaBa80aBa809DgeEUdwahaLaYaea8Mcb9hGgeEBdlahaYaLaeEBdbaDcefgDa39hmbkascjdfcbcj;qbz:xjjjb8Aa9shea3hOinascjdfaeydbcA4cF8FGgAcFAaAcFA6EcdtfgAaAydbcefBdbaecxfheaOcufgOmbkcbhecbhOinascjdfaefgAydbhCaAaOBdbaCaOfhOaeclfgecj;qb9hmbkcbhea9shOinascjdfaOydbcA4cF8FGgAcFAaAcFA6EcdtfgAaAydbgAcefBdba9maAcdtfaeBdbaOcxfhOa3aecefge9hmbkadak9RgAci9Uh9udnalTmbcbhea9nhOinaOaeBdbaOclfhOalaecefge9hmbkkcbh9va9ocbalz:xjjjbh9caAcO9Uh9wa9uce4h9tcbh8Lcbh8Mdnina0a9ma8Mcdtfydbcx2fg8JIdwgRa879Emea8La9u9pmeJFFuuh8Vdna9ta39pmba0a9ma9tcdtfydbcx2fIdwJbb;aZNh8VkdnaRa8V9ETmbaRaU9ETmba8La9w0mdkdna9caHa8JydlgDcdtg9xfg8AydbgAfg9yRbba9caHa8Jydbghcdtg9zfydbgefg9ARbbVmba5ahfRbbh9BdndnaKaecdtfgOclfydbgCaOydbgOSmbaCaO9RhCa8KaAcx2fhLa8Kaecx2fhYaEaOcitfheindna9naeydbcdtfydbgOaASmba9naeclfydbcdtfydbgQaASmbaOaQSmba8KaQcx2fgQIdba8KaOcx2fgOIdbg8W:tgRaYIdlaOIdlg8X:tg80NaQIdla8X:tg8VaYIdba8W:tgBN:tg8YaRaLIdla8X:tg8SNa8VaLIdba8W:tg8UN:tg8XNa8VaYIdwaOIdwg81:tg8ZNaQIdwa81:tg8Wa80N:tg80a8VaLIdwa81:tg83Na8Wa8SN:tg8VNa8WaBNaRa8ZN:tg81a8Wa8UNaRa83N:tgRNMMa8Ya8YNa80a80Na81a81NMMa8Xa8XNa8Va8VNaRaRNMMN:rJbbj8:N9FmikaecwfheaCcufgCmbkkdndna9Bc99fcFeGce0mba9na9zfaDBdbaXa9zfydbgeahSmeina8AydbhAdndna8EaecdtgOfydbgecuSmbaHaecdtfydbaASmekdna8FaOfydbgecuSmbaHaecdtfydbaASmekaDheka9naOfaeBdbaXaOfydbgeah9hmbxdkkdndna9BcFeGcdSmbaDhexekdna8Fa8Ea8Ea9zfydbaDSEaXa9zfydbghcdtfydbgecu9hmbaXa9xfydbheka9na9zfaDBdbka9nahcdtfaeBdbka9Ace86bba9yce86bba8JIdwgRaUaUaR9DEhUa9vcefh9vcecda9BcFeGceSEa8Lfh8Lxeka9tcefh9tka8Mcefg8Ma39hmbkka9vTmddnalTmbcbhLcbhhindna9nahcdtgefydbgAahSmbaHaAcdtfydbh8AdnahaHaefydb9hg8JmbaIa8Ac8S2fgeaIahc8S2fgOIdbaeIdbMUdbaeaOIdlaeIdlMUdlaeaOIdwaeIdwMUdwaeaOIdxaeIdxMUdxaeaOIdzaeIdzMUdzaeaOIdCaeIdCMUdCaeaOIdKaeIdKMUdKaeaOId3aeId3MUd3aeaOIdaaeIdaMUdaaeaOId8KaeId8KMUd8KaeaOIdyaeIdyMUdya8NTmba8Na8Acltfgea8NahcltfgOIdbaeIdbMUdbaeaOIdlaeIdlMUdlaeaOIdwaeIdwMUdwaeaOIdxaeIdxMUdxkaaTmbagaAc8S2fgeagahc8S2g8MfgOIdbaeIdbMUdbaeaOIdlaeIdlMUdlaeaOIdwaeIdwMUdwaeaOIdxaeIdxMUdxaeaOIdzaeIdzMUdzaeaOIdCaeIdCMUdCaeaOIdKaeIdKMUdKaeaOId3aeId3MUd3aeaOIdaaeIdaMUdaaeaOId8KaeId8KMUd8KaeaOIdyaeIdyMUdya9raA2hYa8RhOaahCinaOaYfgeaOaLfgAIdbaeIdbMUdbaeclfgQaAclfIdbaQIdbMUdbaecwfgQaAcwfIdbaQIdbMUdbaecxfgeaAcxfIdbaeIdbMUdbaOczfhOaCcufgCmbka8JmbJbbbbJbbjZaIa8MfgeIdygR:vaRJbbbb9BEaeIdwa8Ka8Acx2fgOIdwgRNaeIdzaOIdbg8VNaeIdaMg8Wa8WMMaRNaeIdlaOIdlg8WNaeIdCaRNaeId3MgRaRMMa8WNaeIdba8VNaeIdxa8WNaeIdKMgRaRMMa8VNaeId8KMMM:lNgRa85a85aR9DEh85kaLa9rfhLahcefghal9hmbkcbhOa8EheindnaeydbgAcuSmbdnaOa9naAcdtgCfydbgA9hmbcuhAa8EaCfydbgCcuSmba9naCcdtfydbhAkaeaABdbkaeclfhealaOcefgO9hmbkcbhOa8FheindnaeydbgAcuSmbdnaOa9naAcdtgCfydbgA9hmbcuhAa8FaCfydbgCcuSmba9naCcdtfydbhAkaeaABdbkaeclfhealaOcefgO9hmbkka85aUaaEh85cbhOabhecbhAindnaHa9naeydbcdtfydbgLcdtfydbgCaHa9naeclfydbcdtfydbgYcdtfydbgQSmbaCaHa9naecwfydbcdtfydbg8AcdtfydbghSmbaQahSmbabaOcdtfgCaLBdbaCcwfa8ABdbaCclfaYBdbaOcifhOkaecxfheaAcifgAad6mbkdndnaSmbaOhdxekdnaOak0mbaOhdxekdna86a859FmbaOhdxekJFFuuh86cbhdabhecbhAindna9ia6aeydbgCcdtfydbcdtfIdbgRa859ETmbaeclf8Pdbh9CabadcdtfgQaCBdbaQclfa9C83dbaRa86a86aR9EEh86adcifhdkaecxfheaAcifgAaO6mbkkadak0mbxdkkascNefabadalaHz:cjjjbkdndnadak0mbadhYxekdnaSmbadhYxekdna86a879FmbadhYxekcehQina86Jbb;aZNgRa87aRa879DEh8WJbbbbhRdna9hTmba9ihea9hhOinaeIdbg8VaRa8Va8W9FEaRa8VaR9EEhRaeclfheaOcufgOmbkkJFFuuh86cbhYabhecbhOindna9ia6aeydbgAcdtfydbcdtfIdbg8Va8W9ETmbaeclf8Pdbh9CabaYcdtfgCaABdbaCclfa9C83dba8Va86a86a8V9EEh86aYcifhYkaecxfheaOcifgOad6mbkdnaQaYad9hVceGmbadhYxdkaRaUaUaR9DEhUaYak9nmecbhQaYhda86a879FmbkkdnamcjjjjdGTmba9ocbalz:xjjjbh8AdnaYTmbabheaYhOina8AaeydbgAfce86bba8AaHaAcdtfydbfce86bbaeclfheaOcufgOmbkkascNefabaYalaHz:cjjjbdndnalTmbcbhCindna8AaCfRbbTmbdna5aCfRbbPlbeebekdnaHaCcdtgLfydbgeaCSmba8KaCcx2fgOa8Kaecx2fgeydwBdwaOae8Pdb83dbxekaIaCc8S2fgQIdygnanJL:3;rUNgRMh87aQIdwgxaRMh8SaQIdlg9DaRMh8UaQIdbg9EaRMh81aQIdag9FaRa8KaCcx2fg8JIdwg88N:th8ZaQId3g9GaRa8JIdlg89N:th83aQIdKg9Ha8JIdbg8:aRN:th80JbbbbhZaQIdCg9IJbbbbMh85aQIdzg9JJbbbbMhBaQIdxg9KJbbbbMh86dndnaaTmbaChAinJbbbba87agaAc8S2fgOIdygR:vaRJbbbb9BEhRa8RaAaa2cltfheaOIdaa87Na8ZMh8ZaOId3a87Na83Mh83aOIdKa87Na80Mh80aOIdCa87Na85Mh85aOIdza87NaBMhBaOIdxa87Na86Mh86aOIdwa87Na8SMh8SaOIdla87Na8UMh8UaOIdba87Na81Mh81aahOina8ZaecwfIdbg8VaecxfIdbg8YNaRN:th8Za83aeclfIdbg8Wa8YNaRN:th83a85a8Wa8VNaRN:th85a81aeIdbg8Xa8XNaRN:th81a80a8Xa8YNaRN:th80aBa8Xa8VNaRN:thBa86a8Xa8WNaRN:th86a8Sa8Va8VNaRN:th8Sa8Ua8Wa8WNaRN:th8UaeczfheaOcufgOmbkaXaAcdtfydbgAaC9hmbka8NTmba8NaCcltfgeIdxhTaeIdwhcaeIdlhJaeIdbhRxekJbbbbhTJbbbbhcJbbbbhJJbbbbhRkaBa81:vg8Wa80Na8Z:ta85aBa86a81:vg8VN:tg8Za8Ua86a8VN:tg8Y:vg8Xa8Va80Na83:tg8UN:th83acaRa8WN:taJaRa8VN:tg86a8XN:tg85a8SaBa8WN:ta8Za8XN:tgB:vg8S:mh8Za86a8Y:vgc:mhJdnJbbbbaRaRa81:vg9eN:ta86acN:ta85a8SN:tg86:la87J:983:g81NgR9ETmba8Za83NaJa8UNa9ea80NaT:tMMa86:vhZka81:laR9ETmba8Y:laR9ETmbaB:laR9ETmba9e:maZNa8W:ma8ZaZNa83aB:vMgBNa8V:maJaZNa8X:maBNa8Ua8Y:vMMg85Na80:ma81:vMMMh87aKaLfgeclfydbgOaeydbge9RhhaEaecitfhLJbbbbhRdnaOaeSg8MmbJbbbbhRaLheahhAina8Kaeclfydbcx2fgOIdwa88:tg8Va8VNaOIdba8::tg8Va8VNaOIdla89:tg8Va8VNMMg8Va8Kaeydbcx2fgOIdwa88:tg8Wa8WNaOIdba8::tg8Wa8WNaOIdla89:tg8Wa8WNMMg8WaRaRa8W9DEgRaRa8V9DEhRaecwfheaAcufgAmbkaR:rgRaRNhRkaBa88:tg8Va8VNa87a8::tg8Va8VNa85a89:tg8Va8VNMMaR9EmbaQId8KhZdna8Mmbina8KaLclfydbcx2fgeIdba8KaLydbcx2fgOIdbg8W:tgRa89aOIdlg8X:tg80NaeIdla8X:tg8Va8:a8W:tg86N:tg8YaRa85a8X:tg8SNa8Va87a8W:tg8UN:tg8XNa8Va88aOIdwg81:tg8ZNaeIdwa81:tg8Wa80N:tg80a8VaBa81:tg83Na8Wa8SN:tg8VNa8Wa86NaRa8ZN:tg81a8Wa8UNaRa83N:tgRNMMa8Ya8YNa80a80Na81a81NMMa8Xa8XNa8Va8VNaRaRNMMN:rJbbj8:N9FmdaLcwfhLahcufghmbkkJbbbbJbbjZan:vanJbbbb9BEgRaxaBNa9Ja87Na9FMg8Va8VMMaBNa9Da85Na9IaBNa9GMg8Va8VMMa85Na9Ea87Na9Ka85Na9HMg8Va8VMMa87NaZMMM:lNaRaxa88Na9Ja8:Na9FMg8Va8VMMa88Na9Da89Na9Ia88Na9GMg8Va8VMMa89Na9Ea8:Na9Ka89Na9HMg8Va8VMMa8:NaZMMM:lNJbb;aZNJ:983:g81M9Emba8JaBUdwa8Ja85Udla8Ja87UdbkaCcefgCal9hmbkdnaambcbhaxdkcbhQindna8AaQfRbbTmbaHaQcdtgefydbaQ9hmba5aQfhhaXaefh8Ja8KaQcx2fhAa8PaQaa2cdtfh8McbhEincuhCdnahRbbc99fcFeGce0mbaQhCa8JydbgeaQSmba8PaEcdtgOfhLa8MaOfIdbhRaQhCinaChOcuhCdnaLaeaa2cdtfIdbaR9CmbaOcuSmbaOhCagaec8S2fIdyagaOc8S2fIdy9ETmbaehCkaXaecdtfydbgeaQ9hmbkka8PaEcdtfhLa8RaEcltfhKaQheinaLaeaa2cdtfJbbbbJbbjZagaeaCaCcuSEgOc8S2fIdygR:vaRJbbbb9BEaKaOaa2cltfgOIdwaAIdwNaOIdbaAIdbNaOIdlaAIdlNMMaOIdxMNUdbaXaecdtfydbgeaQ9hmbkaEcefgEaa9hmbkkaQcefgQal9hmbxdkkaambcbhakaiavaoarawaaala8Ka8Pazasayasc1efa5a8Aaqz:hjjjbkdnamcjjjjlGTmbazmbaYTmbabhecbhLina5aeydbgAfRbbc3thQaecwfgXydbhHcjjjj94hCdna8EaAcdtgEfydbaeclfgKydbgOSmbcjjjj94cba8FaOcdtfydbaASEhCkaeaQaCVaAVBdba5aOfRbbc3thacjjjj94hCcjjjj94hQdna8EaOcdtfydbaHSmbcjjjj94cba8FaHcdtfydbaOSEhQkaKaaaQVaOVBdba5aHfRbbc3thOdna8EaHcdtfydbaASmbcjjjj94cba8FaEfydbaHSEhCkaXaOaCVaHVBdbaecxfheaLcifgLaY6mbkkdnazTmbaYTmbaYheinabazabydbcdtfydbBdbabclfhbaecufgembkkdnaPTmbaPa9paU:rNUdbkdnasyd;8egHTmbaHcdtasc:Ceffc98fheinaeydbcbyd;C:L:cjbH:bjjjbbaec98fheaHcufgHmbkkascj;sbf8KjjjjbaYk;Yieouabydlhvabydbclfcbaicdtz:xjjjbhoadci9UhrdnadTmbdnalTmbaehwadhDinaoalawydbcdtfydbcdtfgqaqydbcefBdbawclfhwaDcufgDmbxdkkaehwadhDinaoawydbcdtfgqaqydbcefBdbawclfhwaDcufgDmbkkdnaiTmbcbhDaohwinawydbhqawaDBdbawclfhwaqaDfhDaicufgimbkkdnadci6mbinaecwfydbhwaeclfydbhDaeydbhidnalTmbalawcdtfydbhwalaDcdtfydbhDalaicdtfydbhikavaoaicdtfgqydbcitfaDBdbavaqydbcitfawBdlaqaqydbcefBdbavaoaDcdtfgqydbcitfawBdbavaqydbcitfaiBdlaqaqydbcefBdbavaoawcdtfgwydbcitfaiBdbavawydbcitfaDBdlawawydbcefBdbaecxfhearcufgrmbkkabydbcbBdbk:todDue99aicd4aifhrcehwinawgDcethwaDar6mbkcuaDcdtgraDcFFFFi0Ecbyd;y:L:cjbHjjjjbbhwaoaoyd9GgqcefBd9GaoaqcdtfawBdbawcFearz:xjjjbhkdnaiTmbalcd4hlaDcufhxcbhminamhDdnavTmbavamcdtfydbhDkcbadaDal2cdtfgDydlgwawcjjjj94SEgwcH4aw7c:F:b:DD2cbaDydbgwawcjjjj94SEgwcH4aw7c;D;O:B8J27cbaDydwgDaDcjjjj94SEgDcH4aD7c:3F;N8N27axGhwamcdthPdndndnavTmbakawcdtfgrydbgDcuSmeadavaPfydbal2cdtfgsIdbhzcehqinaqhrdnadavaDcdtfydbal2cdtfgqIdbaz9CmbaqIdlasIdl9CmbaqIdwasIdw9BmlkarcefhqakawarfaxGgwcdtfgrydbgDcu9hmbxdkkakawcdtfgrydbgDcuSmbadamal2cdtfgsIdbhzcehqinaqhrdnadaDal2cdtfgqIdbaz9CmbaqIdlasIdl9CmbaqIdwasIdw9BmikarcefhqakawarfaxGgwcdtfgrydbgDcu9hmbkkaramBdbamhDkabaPfaDBdbamcefgmai9hmbkkakcbyd;C:L:cjbH:bjjjbbaoaoyd9GcufBd9GdnaeTmbaiTmbcbhDaehwinawaDBdbawclfhwaiaDcefgD9hmbkcbhDaehwindnaDabydbgrSmbawaearcdtfgrydbBdbaraDBdbkabclfhbawclfhwaiaDcefgD9hmbkkk;:odvuv998Jjjjjbca9Rgocbyd1:G:cjbBdKaocb8Pdj:G:cjb83izaocbydN:G:cjbBdwaocb8Pd:m:G:cjb83ibdnadTmbaicd4hrdnabmbdnalTmbcbhwinaealawcdtfydbar2cdtfhDcbhiinaoczfaifgqaDaifIdbgkaqIdbgxaxak9EEUdbaoaifgqakaqIdbgxaxak9DEUdbaiclfgicx9hmbkawcefgwad9hmbxikkarcdthwcbhDincbhiinaoczfaifgqaeaifIdbgkaqIdbgxaxak9EEUdbaoaifgqakaqIdbgxaxak9DEUdbaiclfgicx9hmbkaeawfheaDcefgDad9hmbxdkkdnalTmbcbhwinabawcx2fgiaealawcdtfydbar2cdtfgDIdbUdbaiaDIdlUdlaiaDIdwUdwcbhiinaoczfaifgqaDaifIdbgkaqIdbgxaxak9EEUdbaoaifgqakaqIdbgxaxak9DEUdbaiclfgicx9hmbkawcefgwad9hmbxdkkarcdthlcbhwaehDinabawcx2fgiaeawar2cdtfgqIdbUdbaiaqIdlUdlaiaqIdwUdwcbhiinaoczfaifgqaDaifIdbgkaqIdbgxaxak9EEUdbaoaifgqakaqIdbgxaxak9DEUdbaiclfgicx9hmbkaDalfhDawcefgwad9hmbkkJbbbbaoIdbaoIdzgx:tgkakJbbbb9DEgkaoIdlaoIdCgm:tgPaPak9DEgkaoIdwaoIdKgP:tgsasak9DEhsdnabTmbadTmbJbbbbJbbjZas:vasJbbbb9BEhkinabakabIdbax:tNUdbabclfgoakaoIdbam:tNUdbabcwfgoakaoIdbaP:tNUdbabcxfhbadcufgdmbkkdnavTmbavaPUdwavamUdlavaxUdbkask:WlewudnaeTmbcbhvabhoinaoavBdbaoclfhoaeavcefgv9hmbkkdnaiTmbcbhrinadarcdtfhwcbhDinalawaDcdtgvyd:G:G:cjbcdtfydbcdtfydbhodnalawavfydbcdtfydbgqabaqcdtfgkydbgvSmbinakabavgqcdtfgxydbgvBdbaxhkaqav9hmbkkdnaoabaocdtfgkydbgvSmbinakabavgocdtfgxydbgvBdbaxhkaoav9hmbkkdnaqaoSmbabaqaoaqao0Ecdtfaqaoaqao6EBdbkaDcefgDci9hmbkarcifgrai6mbkkdnaembcbskcbhxindnalaxcdtgvfydbax9hmbaxhodnaxabavfgDydbgvSmbaDhqinaqabavgocdtfgkydbgvBdbakhqaoav9hmbkkaDaoBdbkaxcefgxae9hmbkcbhkabhvcbhoindndnaoalydbgq9hmbdnaoavydbgq9hmbavakBdbakcefhkxdkavabaqcdtfydbBdbxekavabaqcdtfydbBdbkalclfhlavclfhvaeaocefgo9hmbkakk;jiilud99euabcbaecltz:xjjjbhvdnalTmbadhoaihralhwinarcwfIdbhDarclfIdbhqavaoydbcltfgkarIdbakIdbMUdbakaqakIdlMUdlakaDakIdwMUdwakakIdxJbbjZMUdxaoclfhoarcxfhrawcufgwmbkkdnaeTmbavhkaehrinakcxfgoIdbhDaocbBdbakakIdbJbbbbJbbjZaD:vaDJbbbb9BEgDNUdbakclfgoaDaoIdbNUdbakcwfgoaDaoIdbNUdbakczfhkarcufgrmbkkdnalTmbinavadydbcltfgkaicwfIdbakIdw:tgDaDNaiIdbakIdb:tgDaDNaiclfIdbakIdl:tgDaDNMMgDakIdxgqaqaD9DEUdxadclfhdaicxfhialcufglmbkkdnaeTmbavcxfhkinabakIdbUdbakczfhkabclfhbaecufgembkkk:moerudnaoTmbaecd4hzdnavTmbaicd4hHavcdthOcbhAindnaPaAfRbbTmbaAhednaDTmbaDaAcdtfydbhekdnasTmbasaefRbbceGmekdnamaAfRbbcvSmbabaeaz2cdtfgiaraAcx2fgCIdbakNaxIdbMUdbaiaCIdlakNaxIdlMUdlaiaCIdwakNaxIdwMUdwkadaeaH2cdtfhXaqheawhiavhCinaXaeydbcdtgQfaiIdbalaQfIdb:vUdbaeclfheaiclfhiaCcufgCmbkkawaOfhwaAcefgAao9hmbxdkkdnasmbcbheaDhiindnaPaefRbbTmbaehCdnaDTmbaiydbhCkamaefRbbcvSmbabaCaz2cdtfgCarIdbakNaxIdbMUdbaCarclfIdbakNaxIdlMUdlaCarcwfIdbakNaxIdwMUdwkaiclfhiarcxfhraoaecefge9hmbxdkkdnaDTmbindnaPRbbTmbasaDydbgefRbbceGmbamRbbcvSmbabaeaz2cdtfgearIdbakNaxIdbMUdbaearclfIdbakNaxIdlMUdlaearcwfIdbakNaxIdwMUdwkaPcefhPaDclfhDamcefhmarcxfhraocufgombxdkkazcdthicbheindnaPaefRbbTmbasaefRbbceGmbamaefRbbcvSmbabarIdbakNaxIdbMUdbabclfarclfIdbakNaxIdlMUdbabcwfarcwfIdbakNaxIdwMUdbkarcxfhrabaifhbaoaecefge9hmbkkk8MbabaeadaialavcbcbcbcbcbaoarawaDz:bjjjbk8MbabaeadaialavaoarawaDaqakaxamaPz:bjjjbkRbababaeadaialavaoarawaDaqakaxcjjjjdVamz:bjjjbk:vgoque99due99duq998Jjjjjbc;Wb9Rgq8Kjjjjbcbhkaqcxfcbc;Kbz:xjjjb8Aaqcualcx2alc;v:Q;v:Qe0Ecbyd;y:L:cjbHjjjjbbgxBdxaqceBd2axaialavcbcbz:ejjjb8AaqcualcdtalcFFFFi0Egmcbyd;y:L:cjbHjjjjbbgiBdzaqcdBd2dndnJFF959eJbbjZawJbbjZawJbbjZ9DE:vawJ9VO:d869DEgw:lJbbb9p9DTmbaw:OhPxekcjjjj94hPkadci9Uhsarco9UhzdndnaombaPcd9imekdnalTmbaPcuf:YhwdnaoTmbcbhvaihHaxhOindndnaoavfRbbceGTmbavcjjjjlVhAxekdndnaOclfIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhAxekcjjjj94hAkaAcqthAdndnaOcwfIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhXxekcjjjj94hXkaAaXVhAdndnaOIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhXxekcjjjj94hXkaAaXcCtVhAkaHaABdbaHclfhHaOcxfhOalavcefgv9hmbxdkkaxhvaihOalhHindndnavIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhAxekcjjjj94hAkaAcCthAdndnavclfIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhXxekcjjjj94hXkaXcqtaAVhAdndnavcwfIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhXxekcjjjj94hXkaOaAaXVBdbavcxfhvaOclfhOaHcufgHmbkkadTmbcbhkaehvcbhOinakaiavclfydbcdtfydbgHaiavcwfydbcdtfydbgA9haiavydbcdtfydbgXaH9haXaA9hGGfhkavcxfhvaOcifgOad6mbkkarci9UhQdndnaz:Z:rJbbbZMgw:lJbbb9p9DTmbaw:Ohvxekcjjjj94hvkaQ:ZhLcbhKc:bwhzdninakaQ9pmeazaP9Rcd9imeavazcufgOavaO9iEaPcefavaP9kEhYdnalTmbaYcuf:YhwdnaoTmbcbhOaihHaxhvindndnaoaOfRbbceGTmbaOcjjjjlVhAxekdndnavclfIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhAxekcjjjj94hAkaAcqthAdndnavcwfIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhXxekcjjjj94hXkaAaXVhAdndnavIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhXxekcjjjj94hXkaAaXcCtVhAkaHaABdbaHclfhHavcxfhvalaOcefgO9hmbxdkkaxhvaihOalhHindndnavIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhAxekcjjjj94hAkaAcCthAdndnavclfIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhXxekcjjjj94hXkaXcqtaAVhAdndnavcwfIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhXxekcjjjj94hXkaOaAaXVBdbavcxfhvaOclfhOaHcufgHmbkkcbhOdnadTmbaehvcbhHinaOaiavclfydbcdtfydbgAaiavcwfydbcdtfydbgX9haiavydbcdtfydbgraA9haraX9hGGfhOavcxfhvaHcifgHad6mbkkdnas:ZgCaL:taY:Ygwaz:Y:tg8ANak:ZgEaO:Zg3:tNaEaL:tawaP:Y:tg5Na3aC:tNMg8EJbbbb9BmbaCaE:ta5a8Aa3aL:tNNNa8E:vawMhwkdndnaOaQ0mbaOhkaYhPxekaOhsaYhzkdndnaKcl0mbdnawJbbbZMgw:lJbbb9p9DTmbaw:Ohvxdkcjjjj94hvxekaPazfcd9ThvkaKcefgKcs9hmbkkdndndnakmbJbbjZhwcbhOcdhvaDmexdkalcd4alfhHcehOinaOgvcethOavaH6mbkaqcuavcdtavcFFFFi0Ecbyd;y:L:cjbHjjjjbbgYBdCaqciBd2aqamcbyd;y:L:cjbHjjjjbbgzBdKaqclBd2dnalTmbaPcuf:YhwdnaoTmbcbhOaihAaxhHindndnaoaOfRbbceGTmbaOcjjjjlVhXxekdndnaHclfIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhXxekcjjjj94hXkaXcqthXdndnaHcwfIdbawNJbbbZMgC:lJbbb9p9DTmbaC:Ohrxekcjjjj94hrkaXarVhXdndnaHIdbawNJbbbZMgC:lJbbb9p9DTmbaC:Ohrxekcjjjj94hrkaXarcCtVhXkaAaXBdbaAclfhAaHcxfhHalaOcefgO9hmbxdkkaxhOaihHalhAindndnaOIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhXxekcjjjj94hXkaXcCthXdndnaOclfIdbawNJbbbZMgC:lJbbb9p9DTmbaC:Ohrxekcjjjj94hrkarcqtaXVhXdndnaOcwfIdbawNJbbbZMgC:lJbbb9p9DTmbaC:Ohrxekcjjjj94hrkaHaXarVBdbaOcxfhOaHclfhHaAcufgAmbkkaqcuaYavazaialz:mjjjbgXc8S2gvaXc;D;O;f8U0Ecbyd;y:L:cjbHjjjjbbgiBd3aqcvBd2aicbavz:xjjjbhOdnadTmbcbhraehiinaxaiclfydbgocx2fgvIdbaxaiydbgPcx2fgHIdbg3:tgCaxaicwfydbgYcx2fgAIdlaHIdlg8A:tgwNavIdla8A:tgEaAIdba3:tg8EN:tgLaLNaEaAIdwaHIdwg5:tg8FNavIdwa5:tgEawN:tgwawNaEa8ENaCa8FN:tgCaCNMMg8E:rhEJbbnnJbbjZazaPcdtfydbgvazaocdtfydbgASavazaYcdtfydbgoSGgHEh8Fdna8EJbbbb9ETmbaLaE:vhLaCaE:vhCawaE:vhwkaOavc8S2fgvavIdbawa8FaE:rNgEawNNg8FMUdbavaCaEaCNgaNghavIdlMUdlavaLaEaLNg8ENggavIdwMUdwavawaaNgaavIdxMUdxava8EawNg8JavIdzMUdzavaCa8ENg8EavIdCMUdCavawaEaLa5Nawa3Na8AaCNMM:mg8ANg3NgwavIdKMUdKavaCa3NgCavId3MUd3avaLa3NgLavIdaMUdaava3a8ANg3avId8KMUd8KavaEavIdyMUdydnaHmbaOaAc8S2fgva8FavIdbMUdbavahavIdlMUdlavagavIdwMUdwavaaavIdxMUdxava8JavIdzMUdzava8EavIdCMUdCavawavIdKMUdKavaCavId3MUd3avaLavIdaMUdaava3avId8KMUd8KavaEavIdyMUdyaOaoc8S2fgva8FavIdbMUdbavahavIdlMUdlavagavIdwMUdwavaaavIdxMUdxava8JavIdzMUdzava8EavIdCMUdCavawavIdKMUdKavaCavId3MUd3avaLavIdaMUdaava3avId8KMUd8KavaEavIdyMUdykaicxfhiarcifgrad6mbkkcbhAaqcuaXcdtgvaXcFFFFi0Egicbyd;y:L:cjbHjjjjbbgHBdaaqcoBd2aqaicbyd;y:L:cjbHjjjjbbgiBd8KaqcrBd2aHcFeavz:xjjjbhPdnalTmbazhHinJbbbbJbbjZaOaHydbgrc8S2fgvIdygw:vawJbbbb9BEavIdwaxcwfIdbgwNavIdzaxIdbgCNavIdaMgLaLMMawNavIdlaxclfIdbgLNavIdCawNavId3MgwawMMaLNavIdbaCNavIdxaLNavIdKMgwawMMaCNavId8KMMM:lNhwdndnaParcdtgvfgrydbcuSmbaiavfIdbaw9ETmekaraABdbaiavfawUdbkaHclfhHaxcxfhxalaAcefgA9hmbkkdndnaXmbJbbbbhwxekJbbbbhwinaiIdbgCawawaC9DEhwaiclfhiaXcufgXmbkaw:rhwkakcd4akfhOcehiinaigvcethiavaO6mbkcbhOaqcuavcdtgiavcFFFFi0Ecbyd;y:L:cjbHjjjjbbgHBdyaHcFeaiz:xjjjbhXdnadTmbavcufhrcbhkcbhxindnazaeaxcdtfgvydbcdtfydbgiazavclfydbcdtfydbgOSmbaiazavcwfydbcdtfydbgvSmbaOavSmbaPavcdtfydbhAdndnaPaOcdtfydbgvaPaicdtfydbgi9pmbavaA9pmbaAhlaihoavhAxekdnaAai9pmbaAav9pmbaihlavhoxekavhlaAhoaihAkabakcx2fgvaABdbavcwfaoBdbavclfalBdbdnaXaoc:3F;N8N2alc:F:b:DD27aAc;D;O:B8J27arGgOcdtfgvydbgicuSmbcehHinaHhvdnabaicx2fgiydbaA9hmbaiydlal9hmbaiydwaoSmikavcefhHaXaOavfarGgOcdtfgvydbgicu9hmbkkavakBdbakcefhkkaxcifgxad6mbkakci2hOkcwhvaDTmekaDawUdbkavcdthvaqcxfc98fhiinaiavfydbcbyd;C:L:cjbH:bjjjbbavc98fgvmbkaqc;Wbf8KjjjjbaOk:0iewuabcFeaecdtz:xjjjbhbdnalmbcbskaecufhvdndnaiTmbcbhocbhrindndndnabaiarcdtgwfydbgDcm4aD7c:v;t;h;Ev2gecs4ae7avGgqcdtfgkydbgxcuSmbceheinaiaxcdtgxfydbaDSmdaqaefhxaecefheabaxavGgqcdtfgkydbgxcu9hmbkkakarBdbaoheaocefhoxekadaxfydbhekadawfaeBdbarcefgral9hmbxdkkcbhocbhDindnabaDcm4aD7c:v;t;h;Ev2gecs4ae7avGgqcdtfgkydbgxcuSmbaxaDSmbceheinabaqaefavGgqcdtfgkydbgxcuSmeaecefheaxaD9hmbkkdndnaxcu9hmbakaDBdbaoheaocefhoxekadaxcdtfydbhekadaDcdtfaeBdbaDcefgDal9hmbkkaok:3ldrue9:8Jjjjjbc;Wb9Rgr8Kjjjjbcbhwarcxfcbc;Kbz:xjjjb8AdnabaeSmbabaeadcdtz:wjjjb8AkarcualcdtalcFFFFi0EgDcbyd;y:L:cjbHjjjjbbgqBdxarceBd2aqcbaialavcbarcxfz:djjjbcualcx2alc;v:Q;v:Qe0Ecbyd;y:L:cjbHjjjjbbhkarcxfaryd2gxcdtfakBdbaraxcefgmBd2akaialavcbcbz:ejjjb8AarcxfamcdtfaDcbyd;y:L:cjbHjjjjbbgiBdbaraxcdfgvBd2arcxfavcdtfcuaialaeadaqz:fjjjbgecltaecjjjjiGEcbyd;y:L:cjbHjjjjbbgqBdbaqaeaiakalz:gjjjbaxcifhkdnadTmbaoaoNhocbhwabhlcbheindnaqaialydbgvcdtfydbcdtfIdbao9ETmbalclf8PdbhPabawcdtfgDavBdbaDclfaP83dbawcifhwkalcxfhlaecifgead6mbkkdnakTmbaxcdtarcxffcwfhlinalydbcbyd;C:L:cjbH:bjjjbbalc98fhlakcufgkmbkkarc;Wbf8Kjjjjbawk;lOoDud99oue99vuv998Jjjjjbc;Wb9Rgw8KjjjjbdndnarmbcbhDxekawcxfcbc;Kbz:xjjjb8Aawcuadcx2adc;v:Q;v:Qe0Ecbyd;y:L:cjbHjjjjbbgqBdxawceBd2aqaeadaicbcbz:ejjjb8AawcuadcdtadcFFFFi0Egkcbyd;y:L:cjbHjjjjbbgxBdzawcdBd2adcd4adfhecehiinaigmcethiamae6mbkcbhPawcuamcdtgsamcFFFFi0Ecbyd;y:L:cjbHjjjjbbgzBdCawciBd2dndnar:ZgH:rJbbbZMgO:lJbbb9p9DTmbaO:Ohixekcjjjj94hikamcufhAc:bwhCcbhXadhQcbhLinaiaCcufgeaiae9iEaPcefaiaP9kEhDdndnadTmbaDcuf:YhOaqhiaxheadhKindndnaiIdbaONJbbbZMgY:lJbbb9p9DTmbaY:Oh8Axekcjjjj94h8Aka8AcCth8AdndnaiclfIdbaONJbbbZMgY:lJbbb9p9DTmbaY:OhExekcjjjj94hEkaEcqta8AVh8AdndnaicwfIdbaONJbbbZMgY:lJbbb9p9DTmbaY:OhExekcjjjj94hEkaea8AaEVBdbaicxfhiaeclfheaKcufgKmbkazcFeasz:xjjjbh3cbh5cbh8Eindna3axa8Ecdtfydbg8Acm4a8A7c:v;t;h;Ev2gics4ai7aAGgKcdtfgEydbgecuSmbaea8ASmbcehiina3aKaifaAGgKcdtfgEydbgecuSmeaicefhiaea8A9hmbkkaEa8ABdba5aecuSfh5a8Ecefg8Ead9hmbxdkkazcFeasz:xjjjb8Acbh5kdnaQ:ZgYaH:taD:YgOaC:Y:tg8FNaX:Zgaa5:Zgh:tNaaaH:taOaP:Y:tggNahaY:tNMg8JJbbbb9BmbaYaa:taga8FahaH:tNNNa8J:vaOMhOkaPaDa5ar0geEhPaXa5aeEhXdna5arSmbaDaCaeEgCaP9Rcd9imbdndnaLcl0mbdnaOJbbbZMgO:lJbbb9p9DTmbaO:Ohixdkcjjjj94hixekaPaCfcd9Thika5aQaeEhQaLcefgLcs9hmekkdndnaXmbcihicbhDxekawakcbyd;y:L:cjbHjjjjbbg8ABdKawclBd2aPcuf:YhYdnadTmbaqhiaxheadhKindndnaiIdbaYNJbbbZMgO:lJbbb9p9DTmbaO:OhExekcjjjj94hEkaEcCthEdndnaiclfIdbaYNJbbbZMgO:lJbbb9p9DTmbaO:Oh3xekcjjjj94h3ka3cqtaEVhEdndnaicwfIdbaYNJbbbZMgO:lJbbb9p9DTmbaO:Oh3xekcjjjj94h3kaeaEa3VBdbaicxfhiaeclfheaKcufgKmbkkawcuazama8Aaxadz:mjjjbgDc32giaDc;j:KM;jb0Ecbyd;y:L:cjbHjjjjbbgeBd3awcvBd2aecbaiz:xjjjbh3avcd4hxdnadTmbdnalTmbaxcdth8Ea8AhEaqhealhKadhAina3aEydbc32fgiaeIdbaiIdbMUdbaiaeclfIdbaiIdlMUdlaiaecwfIdbaiIdwMUdwaiaKIdbaiIdxMUdxaiaKclfIdbaiIdzMUdzaiaKcwfIdbaiIdCMUdCaiaiIdKJbbjZMUdKaEclfhEaecxfheaKa8EfhKaAcufgAmbxdkka8AhKaqheadhEina3aKydbc32fgiaeIdbaiIdbMUdbaiaeclfIdbaiIdlMUdlaiaecwfIdbaiIdwMUdwaiaiIdxJbbbbMUdxaiaiIdzJbbbbMUdzaiaiIdCJbbbbMUdCaiaiIdKJbbjZMUdKaKclfhKaecxfheaEcufgEmbkkdnaDTmba3hiaDheinaiaiIdbJbbbbJbbjZaicKfIdbgO:vaOJbbbb9BEgONUdbaiclfgKaOaKIdbNUdbaicwfgKaOaKIdbNUdbaicxfgKaOaKIdbNUdbaiczfgKaOaKIdbNUdbaicCfgKaOaKIdbNUdbaic3fhiaecufgembkkcbhEawcuaDcdtgCaDcFFFFi0Egicbyd;y:L:cjbHjjjjbbgeBdaawcoBd2awaicbyd;y:L:cjbHjjjjbbg8EBd8KaecFeaCz:xjjjbh5dnadTmbaoJbbjZJbbjZaY:vaPceSENgOaONhYaxcdthxalheinaYaecN:H:cjbalEgKIdwa3a8AydbgAc32fgiIdC:tgOaONaKIdbaiIdx:tgOaONaKIdlaiIdz:tgOaONMMNaqcwfIdbaiIdw:tgOaONaqIdbaiIdb:tgOaONaqclfIdbaiIdl:tgOaONMMMhOdndna5aAcdtgifgKydbcuSmba8EaifIdbaO9ETmekaKaEBdba8EaifaOUdbka8Aclfh8AaqcxfhqaeaxfheadaEcefgE9hmbkkaba5aCz:wjjjb8Acrhikaicdthiawcxfc98fheinaeaifydbcbyd;C:L:cjbH:bjjjbbaic98fgimbkkawc;Wbf8KjjjjbaDk:Pdidui99ducbhi8Jjjjjbca9Rglcbyd1:G:cjbBdKalcb8Pdj:G:cjb83izalcbydN:G:cjbBdwalcb8Pd:m:G:cjb83ibdndnaembJbbjFhvJbbjFhoJbbjFhrxekadcd4cdthwincbhdinalczfadfgDabadfIdbgvaDIdbgoaoav9EEUdbaladfgDavaDIdbgoaoav9DEUdbadclfgdcx9hmbkabawfhbaicefgiae9hmbkalIdwalIdK:thralIdlalIdC:thoalIdbalIdz:thvkJbbbbavavJbbbb9DEgvaoaoav9DEgvararav9DEk:H8Modui99lud99Aus998Jjjjjbcji9RgD8KjjjjbcbhqaDcxfcbc;Kbz:xjjjb8AaDcbBdwaD9cb83ibaDcbyd;i:L:cjbBd1eaDcb8Pd;a:L:cjb83ijeaDcbyd;u:L:cjbBd94aDcb8Pd;m:L:cjb83i9WdndnavmbJbbjFhkJbbjFhxJbbjFhmxekaocd4cdthPalhsincbhzinaDcjefazfgHasazfIdbgkaHIdbgxaxak9EEUdbaDc;WbfazfgHakaHIdbgxaxak9DEUdbazclfgzcx9hmbkasaPfhsaqcefgqav9hmbkaDId94aDId1e:thmaDIdtaDId:ee:thxaDId9WaDIdje:thkkJbbbbhOdnar:YgAJq;x8J88MaA:vJbbbbakakJbbbb9DEgkaxaxak9DEgkamamak9DENgxJbbbb9Bmbarc9:f:Yax:vhOkaDcCfhCaDcxfcxfhXcbhzinaDazfaDcjefazfIdbgkaxaDc;WbfazfIdbak:t:tJbbb:;NMUdbazclfgzcx9hmbkcbhQaDarar2gLar2gzcbyd;y:L:cjbHjjjjbbgHBdxaDceBd2aHcbazz:xjjjbgKcbcbadaialaoaraOaDawz:rjjjbcdhYaDcuaLcdtaLcFFFFi0Eg8Acbyd;y:L:cjbHjjjjbbgEBdzaDcdBd2aDcjefcbarz:xjjjb8Acbh3dnaLTmbdnarcb9kmbaKhzaEhHaLhsincbh3aHcbcuazaDcjefarz:AjjjbEBdbazarfhzaHclfhHascufgsmbxdkkaKhPcbh3cbhvindndnaKavar2faDcjefarz:AjjjbTmbcbhHaPhzarhsinazaHazRbbgqfgHcbaqE86bbazcefhzascufgsmbkaEavcdtfa3BdbaHa3fh3xekaEavcdtfcuBdbkaParfhPavcefgvaL9hmbkkdnabTmbaDcua3cotgza3cFFF8F0Ecbyd;y:L:cjbHjjjjbbgQBdCcihYaDciBd2aQcbazz:xjjjb8AaXhCkdnawceGmbaCa8Acbyd;y:L:cjbHjjjjbbg5BdbaDaYcefgzBd2aDcxfazcdtfaLcbyd;y:L:cjbHjjjjbbgzBdbaDaYcdfgYBd2azcbaLz:xjjjbh8EarcufhXdnarci9imbarc9:fhCararcef2aKfcefh8Aceh8Fina8Far2hPa8AhvcehqindnaEaqaPfcdtfydbcuSmbavhzaChHinazazRbbgscuasE86bbazcefhzaHcufgHmbkkavarfhvaqcefgqaX9hmbka8AaLfh8Aa8Fcefg8FaX9hmbkkarce9imbcbh8Acbhqcbhvina8EaqfhscbhzindnasazfgHRbbmbaHce86bba5a8AcdtfaqazfBdba8Acefh8Akarazcefgz9hmbkaqarfhqavcefgvar9hmbka8ATmbaKcefhaaKc9:fhharc9:fhgarci9ih8Jina8Ea5a8Acufg8Acdtfydbgvfcb86bbavar2hPdna8JmbaEavcdtfydbcuSmbaKaPfhHaghqindnaHcefgzRbbgscFe9hmbaHRbbmbcbhskazas86bbazhHaqcufgqmbkaharavcef2fhzaXhsindnazRbbgHcFe9hmbazcefRbbmbcbhHkazaH86bbazcufhzascufgsce9kmbkkaaaPfh8Kavavar9Ug8Lar29Rh8FcbhCindnaCceScuaCEa8Ffgzce9imbazaX9ombcuaCciSaCcdSEa8LfgHce9imbaHaX9ombaEaHar2azfg8McdtfydbcuSmba8Jmbaaa8Mar2fhzcbhqa8KhsaghvinazazRbbgHcbaHaHcFeSEasRbbEgP86bbascefhsazcefhzaPaH7aqVhqavcufgvmbkaqcFeGTmba8Ea8MfgzRbbmbazce86bba5a8Acdtfa8MBdba8Acefh8AkaCcefgCcl9hmbka8AmbkkdnaQTmbaKaEaQadaialaoaraOaDawz:rjjjba3TmbJbbjZaO:vhkawcjjjjlGhPdnawcdGTmbJbbnnaOaON:vh8NakJbbbZNhyaQhzinazczfgsIdbg8PazcCfIdbgx:vhmazcxfgqIdbgIax:vhAazcwfgvIdbg8Rax:vh8SakazydbgHcFrG:ZNhRakaHcq4cFrG:ZNh8UakaHcC4cFrG:ZNh8VdnaxJ:p;c;188Ng8WazcKfIdbMg8X:laxJ:983:g81Ngx9ETmba8Wazc3fIdbMazc8KfIdbg8Ya8Ya8X:vg8YN:tg8Z:lax9ETmba8WazcafIdbMazcyfIdbg8Wa8Wa8X:vg80N:tazc8SfIdba8Wa8YN:tg8Wa8Wa8Z:vg8WN:tg81:lax9ETmba8PJ:p;c;188NazcUfIdb:ta80a8RJ:p;c;188Nazc8WfIdb:tg8PN:ta8WaIJ:p;c;188Nazc80fIdb:ta8Ya8PN:tgIN:ta81:vgxam:tg8Ra8RNa8Pa8X:va8YaIa8Z:va8WaxN:tg8XN:ta80axN:tg8Wa8S:tg8Ya8YNa8XaA:tg8Ya8YNMMa8N9DTmbaxaRaxaR9EEgxakaRMgmaxam9DEhma8Xa8Ua8Xa8U9EEgxaka8UMgAaxaA9DEhAa8Wa8Va8Wa8V9EEgxaka8VMg8Saxa8S9DEh8SkdnaPTmbayaRMhmaya8UMhAaya8VMh8SkasamUdbaqaAUdbava8SUdbazc;abfhza3cufg3mbxdkkdnaPTmbakJbbbZNhxaQhzinazczfaxakazydbgHcFrG:ZNMUdbazcxfaxakaHcq4cFrG:ZNMUdbazcwfaxakaHcC4cFrG:ZNMUdbazc;abfhza3cufg3mbxdkkaQcCfhzinazc98fgHaHIdbazIdbgk:vUdbazc94fgHaHIdbak:vUdbazctfgHaHIdbak:vUdbazc;abfhza3cufg3mbkkcbhsdndnarcd9imbarcufh3aEarcdtfhadnabmbaKcefg8Mararcefgz2fh8JaKazfhba8MaLfh8Ecbhscbh8Kina8Kar2h8La8Mheabh8Aa8Eh8Fa8Jh5cbhXindnaEaXa8LfgqcdtgzfgHclfydbaHydbGaaazfgzydbGazclfydbGcuSmbclcbaKaqar2fgzarfRbbEazRbbcb9hVczcbazaLfgzRbbEVc;abcbazarfRbbEVhPaehza8AhHa8Fhqa5hva3hQindnaPclcbaHRbbEazRbbcb9hVczcbaqRbbEVc;abcbavRbbEVgPcetVgCTmbaCcFeSmbasaCRb;W;p:cjbfhskazcefhzaHcefhHaqcefhqavcefhvaQcufgQmbkkaearfhea8Aarfh8Aa8Farfh8Fa5arfh5aXcefgXa39hmbka8MaLfh8MabaLfhba8EaLfh8Ea8JaLfh8Ja8Kcefg8Ka39hmbxdkkJbbjZaO:vgkakJk;x8J88NNh8RawcdGh8EaDIdwhkaDIdlhxaDIdbhmcbhscbhPinaPar2h8KcbhvindnaEava8KfgqcdtgzfgHclfydbaHydbGaaazfgzydbGazclfydbGcuSmbcbh8AclcbaKaqar2fgYarfRbbEaYRbbcb9hVczcbaYaLfg8JRbbEVc;abcba8JarfRbbEVh8Lindna8LclcbaYa8Ag8Mcefg8AfgzarfRbbEazRbbcb9hVczcba8Ja8AfgzRbbEVc;abcbazarfRbbEVg8LcetVgCTmbaCcFeSmbcbhqdndndnaCRb;W;n:cjbcufPdebdka8ETmeaCcC2gz8Ve;W:L:cjbcltaz8Ve;Y:L:cjbcsGVh8FaKa8Mfh5cxhzaDcjefhHinaHaQaEa8Faz4gqce4ceGavfaqcd4ceGaPfar2fgXcdtfydbcotfa5aqceGfaXar2fRbbcotfcnfBdbaHclfhHazc98fgzc989hmbkaDydjegzIdyaDyd:megHIdyMaDyd:eegqIdyaDyd1egXIdyMMg8XaqIdwaXIdwMJbbbZNgANazIdUaHIdUMaqIdUaXIdUMMg8WMg8Sa8SMazIdaaHIdaMaqIdaaXIdaMMg8YaqIdzaXIdzMJbbbZNg8SNMa8SNazId8SaHId8SMaqId8SaXId8SMMgRa8SNazId80aHId80MaqId80aXId80MMg8UMg8Sa8SMazId3aHId3MaqId3aXId3MMg8VaqIdxaXIdxMJbbbZNg8SNMa8SNazId8KaHId8KMaqId8KaXId8KMMg8Za8SNazId8WaHId8WMaqId8WaXId8WMMg80Mg8Sa8SMazIdKaHIdKMaqIdKaXIdKMMgyaANMaANazId88aHId88MaqId88aXId88MMg8PMMM:lgIa8RazIdCaHIdCMaqIdCaXIdCMMN9Ea8XazIdwaHIdwMJbbbZNgANa8WMg8Sa8SMa8YazIdzaHIdzMJbbbZNg8SNMa8SNaRa8SNa8UMg8Sa8SMa8VazIdxaHIdxMJbbbZNg8SNMa8SNa8Za8SNa80Mg8Sa8SMayaANMaANa8PMMM:laIJ;d;1UZN9DGhqxekaKa8Mfh8FcbhzcrhHindnaCaz4ceGTmba8FazceGfazce4ceGavfazcd4aPfar2fgqar2fRbbgXcFeSmbaQaEaqcdtfydbcotfaXcotfc9efRbbaH4ceGTmbcbhqxdkaHcufhHcehqazcefgzcw9hmbkkaCcC2aqcq2fgH8Ve;W:L:cjbgzTmbaHc;Y:L:cjbfhqaKa8MfhCabasc8K2fhHindnasae9pmbaHaQaEazcD4ceGavfazcq4ceGaPfar2fgXcdtfydbcotfaCazcw4ceGfaXar2fRbbcotfgXc9ifIdbamMUdbaHclfaXc9mfIdbaxMUdbaHcwfaXc9qfIdbakMUdbaHcxfamaQaEazcv4ceGavfazco4ceGaPfar2fgXcdtfydbcotfaCazcl4ceGfaXar2fRbbcotfgXc9ifIdbMUdbaHczfaxaXc9mfIdbMUdbaHcCfakaXc9qfIdbMUdbaHcKfamaQaEazce4ceGavfazcd4ceGaPfar2fgXcdtfydbcotfaCazceGfaXar2fRbbcotfgzc9ifIdbMUdbaHc3faxazc9mfIdbMUdbaHcafakazc9qfIdbMUdbkaHc8KfhHascefhsaq8Vebhzaqcdfhqazmbkka8Aa39hmbkkavcefgva39hmbkaPcefgPa39hmbkaDyd2gYTmekaYcdtaDcxffc98fhzinazydbcbyd;C:L:cjbH:bjjjbbazc98fhzaYcufgYmbkkaDcjif8Kjjjjbask;Kxmiue99due99euz99eui99eud99dud99oudnalTmbaocd4hkaqcdGhxarc99fhqarcethmawawMhPcbhsindndnawavaiascdtfgoclfydbak2cdtfgzIdwgHavaoydbak2cdtfgOIdwgA:tgCaCNazIdbgXaOIdbgQ:tgLaLNazIdlgKaOIdlgY:tg8Aa8ANMMgEavaocwfydbak2cdtfgoIdwg3aA:tg5a5NaoIdbg8EaQ:tg8Fa8FNaoIdlgaaY:tghahNMMggaEag9EEgEa3aH:tgHaHNa8EaX:tgHaHNaaaK:tgHaHNMMgHaEaH9EE:rNgHaHMgH:lJbbb9p9DTmbaH:Ohoxekcjjjj94hokdnaLahNa8Aa8FN:tgHaHNa8Aa5NaCahN:tgXaXNaCa8FNaLa5N:tgKaKNMMg3Jbbbb9BmbJbbjZhEdnaoceaoce9kEgoamaoam9iEg8Jcd9imbJbbjZa8J:Z:vhEkarcb9imbaAaDIdw:th8KaYaDIdl:th8LaQaDIdb:th8Ma8Jcba8Jcb9kEh8NdnadTmbaHJbbjZa3:rgA:vgQNg3aAa8Jcefa8Jcdf2:Y:vgANh8EaKaQNgKaANhyaXaQNgXaXaANNh8PcbhIina8Jcba8Jcb9kEcefh8RaEaI:ZNgQaCNa8KMhgaQa8ANa8LMh8SaQaLNa8MMhRcbhzindndnaPaEaz:ZNgQahNa8SMgYNgH:lJbbb9p9DTmbaH:OhOxekcjjjj94hOkaOce91goaqaoaq6Eh8UdndnaPaQa5NagMgHNga:lJbbb9p9DTmbaa:Oh8Vxekcjjjj94h8Vka8Ua8Vce91goaqaoaq6Eg8Wcefar2fcefgoar2h8XdndnaPaQa8FNaRMgQNga:lJbbb9p9DTmbaa:Oh8Yxekcjjjj94h8Ykadaeaocdtfydbcotfaba8Yce91goaqaoaq6Eg8Zfa8XfcefRbbcotfgocnfa8Ucqta8ZcCtVa8WVBdbaoc9efg8Ua8URbbcea8YceGaOcetcdGVa8VcdtclGVtV86bbaoc9ifgOaQaANaOIdbMUdbaoc9mfgOaYaANaOIdbMUdbaoc9qfgOaHaANaOIdbMUdbaoc9ufgOaAaOIdbMUdbdnaxTmbaoc9yfgOa8PaOIdbMUdbaoc9CfgOaKayNaOIdbMUdbaoc9GfgOa3a8ENaOIdbMUdbaoc9KfgOaXayNaOIdbMUdbaoc9OfgOaXa8ENaOIdbMUdbaoc2fgOaKa8ENaOIdbMUdbaoc9WfgOaXaAa3aHNaXaQNaKaYNMMgY:mNgQNaOIdbMUdbaoctfgOaKaQNaOIdbMUdbaoc94fgOa3aQNaOIdbMUdbaoc98fgoaoIdbaYaQN:tUdbka8Razcefgz9hmbka8Jcufh8JaIa8NShoaIcefhIaoTmbxdkkcbh8Vina8Jcba8Jcb9kEcefh8UaEa8V:ZNgAaCNa8KMhYaAa8ANa8LMhHaAaLNa8MMhXcbhoindndnaPaEao:ZNgAahNaHMNgQ:lJbbb9p9DTmbaQ:Ohzxekcjjjj94hzkazce91gzaqazaq6EhzdndnaPaAa5NaYMNgQ:lJbbb9p9DTmbaQ:OhOxekcjjjj94hOkazaOce91gOaqaOaq6Ecefar2fcefar2hzdndnaPaAa8FNaXMNgA:lJbbb9p9DTmbaA:OhOxekcjjjj94hOkabaOce91gOaqaOaq6Efazfcefce86bba8Uaocefgo9hmbka8Jcufh8Ja8Va8NShoa8Vcefh8VaoTmbkkascifgsal6mbkkk:Nvezu8Jjjjjbcjd9Rgb8Kjjjjbcbheabcbcjdz:xjjjbhdc:W:H:cjbhbinabRbbgicC2glabcqf8Veb87e;4:L:cjbalabcdfgv8Peb83e;W:L:cjbaiabcefRbb86b;W;n:cjbadaifce86bbalavabcxfceaetc:F:d;avGEgi8Peb83e;6:L:cjbalai8Vew87e:c:M:cjbabcQfhbaecefgecK9hmbkcbhoinc;Y:L:cjbhrcbhvindnadavfgwRbbce9hmbavcC2c;W:L:cjbfhDcbhbcehqavc;W;n:cjbfhkinabcitc:G:H:cjbfhlcbhbcbheinaeavab4ceGalabfRbbtVheabcefgbcw9hmbkdnadaecFeGgxfgmRbbmbaxcC2c;W:L:cjbfhPcbhbcehsindnaDabcq2gif8VebgbTmbaraifheaPaifhiinaialabcl4csGfRbbcltalabcw4csGfRbbcwtValabcsGfRbbV87ebaicdfhiae8VebhbaecdfheabmbkkcehbasceGhecbhsaembkamce86bbaxakRbb86b;W;n:cjbkcehbaqceGhlcbhqalmbkawcd86bbkarcCfhravcefgvcjd9hmbkaocefgoci9hmbkcbhic;W:L:cjbhvincuhlavhbinalcefhlab8Vebheabcdfhbaembkaial86b;W;p:cjbavcCfhvaicefgicjd9hmbkadcjdf8Kjjjjbk9DeeuabcFeaicdtz:xjjjbhlcbhbdnadTmbindnalaeydbcdtfgiydbcu9hmbaiabBdbabcefhbkaeclfheadcufgdmbkkabk;Bidqui998Jjjjjbc;Wb9Rgl8Kjjjjbalcxfcbc;Kbz:xjjjb8Aadcd4adfhvcehoinaogrcethoarav6mbkalcuarcdtgoarcFFFFi0Ecbyd;y:L:cjbHjjjjbbgvBdxavcFeaoz:xjjjbhwdnadTmbaicd4hDarcufhqcbhkindndnawcbaeakaD2cdtfgrydlgiaicjjjj94SEgocH4ao7c:F:b:DD2cbarydbgxaxcjjjj94SEgocH4ao7c;D;O:B8J27cbarydwgmamcjjjj94SEgrcH4ar7c:3F;N8N27aqGgvcdtfgrydbgocuSmbam::hPai::hsax::hzcehiinaihrdnaeaoaD2cdtfgiIdbaz9CmbaiIdlas9CmbaiIdwaP9BmikarcefhiawavarfaqGgvcdtfgrydbgocu9hmbkkarakBdbakhokabakcdtfaoBdbakcefgkad9hmbkkalydxcbyd;C:L:cjbH:bjjjbbalc;Wbf8Kjjjjbk9teiucbcbyd;G:L:cjbgeabcifc98GfgbBd;G:L:cjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaik;LeeeudndnaeabVciGTmbabhixekdndnadcz9pmbabhixekabhiinaiaeydbBdbaiclfaeclfydbBdbaicwfaecwfydbBdbaicxfaecxfydbBdbaeczfheaiczfhiadc9Wfgdcs0mbkkadcl6mbinaiaeydbBdbaeclfheaiclfhiadc98fgdci0mbkkdnadTmbinaiaeRbb86bbaicefhiaecefheadcufgdmbkkabk;aeedudndnabciGTmbabhixekaecFeGc:b:c:ew2hldndnadcz9pmbabhixekabhiinaialBdbaicxfalBdbaicwfalBdbaiclfalBdbaiczfhiadc9Wfgdcs0mbkkadcl6mbinaialBdbaiclfhiadc98fgdci0mbkkdnadTmbinaiae86bbaicefhiadcufgdmbkkabk9teiucbcbyd;G:L:cjbgeabcrfc94GfgbBd;G:L:cjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaikTeeucbabcbyd;G:L:cjbge9Rcifc98GaefgbBd;G:L:cjbdnabZbcztge9nmbabae9RcFFifcz4nb8Akk6eiucbhidnadTmbdninabRbbglaeRbbgv9hmeaecefheabcefhbadcufgdmbxdkkalav9Rhikaikk;0vdbcj:Gdk;yvFFuuFFuuFFuuFFuFFFuFFFuFbbbbbbbbebbbdbbbbbbbebbbebbbdbbbbbbbbbbbeeeeeebebbeebbebbebbbeeebbbbebbbbbbbbbbbbbbbbbbbeeeeeeebebbbeeebbeebbbbbebbbbbebebbbbbbbbbbbbbbbdiorbelvlbodveribbbbbbbbbbbbbbbbbbbbbbebbbbbbbbbbbbbbbbbbbbbibbbbbbbbbbbbbbbbbbbbbobbbbbbbbbbbbbbbbbbbbbrbaebbbbbbbbbbbbbbbbbbsd8We8YbbbbbbbhiaebbbbbbQe8Ke9cebbbbbbbbbbbbbbbbLb8KebbbbbbbbbbbbbbbbbbKbbbbbbbbbbbbbbbbbbbbbYeJbilbbbbbbbbbbbbbbbbEe80e8WlbbbbbbzlAbbbbbbb5eJdnibbbbbbai8Kbbbbbbb8Ee9ce8Ylcibbbb8Yebbbbbbbb8FdOlAdbbbbbb80e8Ylbbbbbb88eTi8KiJv8Jlbbbbbbbbbbbb89e9td8Kv9qibbbbndlvaibbbbZd8Li8KvbbbbbbJdTibbbbbb9Pe81b9GvoiBvbbbbbbbbbbbb9Re9JbvoWibbbbvibbbbbbbb9VeWi9Gvbbbbbb8WvBbbbbbbb9:b9ceBvbbbbbbbbbbbbbbbbubWibbbbbbbbbbbbbbbbbb;Wd9hvSrbbbbbbWl9NvbbbbbbFbbbbbbbbbbbbbbbbbbbbbFFuuFFuuFFuuFFuFFFuFFFuFbc;y:Ldkxebbbdbbb;W:Obb",e=new Uint8Array([32,0,65,2,1,106,34,33,3,128,11,4,13,64,6,253,10,7,15,116,127,5,8,12,40,16,19,54,20,9,27,255,113,17,42,67,24,23,146,148,18,14,22,45,70,69,56,114,101,21,25,63,75,136,108,28,118,29,73,115]);if(typeof WebAssembly!="object")return{supported:!1};var t,a=WebAssembly.instantiate(n(i),{}).then(function(x){t=x.instance,t.exports.__wasm_call_ctors()});function n(x){for(var y=new Uint8Array(x.length),_=0;_<x.length;++_){var v=x.charCodeAt(_);y[_]=v>96?v-97:v>64?v-39:v+4}for(var S=0,_=0;_<x.length;++_)y[S++]=y[_]<60?e[y[_]]:(y[_]-60)*64+y[++_];return y.buffer.slice(0,S)}function s(x){if(!x)throw new Error("Assertion failed")}function r(x){return new Uint8Array(x.buffer,x.byteOffset,x.byteLength)}function o(x,y,_,v){var S=t.exports.sbrk,R=S(_*4),T=S(_*v*4),I=new Uint8Array(t.exports.memory.buffer);I.set(r(y),T),x(R,T,_,v*4),I=new Uint8Array(t.exports.memory.buffer);var D=new Uint32Array(_);return new Uint8Array(D.buffer).set(I.subarray(R,R+_*4)),S(R-S(0)),D}function c(x,y,_){var v=t.exports.sbrk,S=v(y.length*4),R=v(_*4),T=new Uint8Array(t.exports.memory.buffer),I=r(y);T.set(I,S);var D=x(R,S,y.length,_);T=new Uint8Array(t.exports.memory.buffer);var P=new Uint32Array(_);new Uint8Array(P.buffer).set(T.subarray(R,R+_*4)),v(S-v(0));for(var L=0;L<y.length;++L)y[L]=P[y[L]];return[P,D]}function h(x){for(var y=0,_=0;_<x.length;++_){var v=x[_];y=y<v?v:y}return y}function d(x,y,_,v,S,R,T,I,D){var P=t.exports.sbrk,L=P(4),B=P(_*4),k=P(S*R),N=P(_*4),G=new Uint8Array(t.exports.memory.buffer);G.set(r(v),k),G.set(r(y),N);var j=x(B,N,_,k,S,R,T,I,D,L);G=new Uint8Array(t.exports.memory.buffer);var W=new Uint32Array(j);r(W).set(G.subarray(B,B+j*4));var te=new Float32Array(1);return r(te).set(G.subarray(L,L+4)),P(L-P(0)),[W,te[0]]}function p(x,y,_,v,S,R,T,I,D,P,L,B,k){var N=t.exports.sbrk,G=N(4),j=N(_*4),W=N(S*R),te=N(S*I),ce=N(D.length*4),he=N(_*4),X=P?N(S):0,ne=new Uint8Array(t.exports.memory.buffer);ne.set(r(v),W),ne.set(r(T),te),ne.set(r(D),ce),ne.set(r(y),he),P&&ne.set(r(P),X);var K=x(j,he,_,W,S,R,te,I,ce,D.length,X,L,B,k,G);ne=new Uint8Array(t.exports.memory.buffer);var le=new Uint32Array(K);r(le).set(ne.subarray(j,j+K*4));var $=new Float32Array(1);return r($).set(ne.subarray(G,G+4)),N(G-N(0)),[le,$[0]]}function u(x,y,_,v,S,R,T,I,D,P,L,B,k){var N=t.exports.sbrk,G=N(4),j=N(S*R),W=N(S*I),te=N(D.length*4),ce=N(_*4),he=P?N(S):0,X=new Uint8Array(t.exports.memory.buffer);X.set(r(v),j),X.set(r(T),W),X.set(r(D),te),X.set(r(y),ce),P&&X.set(r(P),he);var ne=x(ce,_,j,S,R,W,I,te,D.length,he,L,B,k,G);X=new Uint8Array(t.exports.memory.buffer),r(y).set(X.subarray(ce,ce+ne*4)),r(v).set(X.subarray(j,j+S*R)),r(T).set(X.subarray(W,W+S*I));var K=new Float32Array(1);return r(K).set(X.subarray(G,G+4)),N(G-N(0)),[ne,K[0]]}function l(x,y,_,v){var S=t.exports.sbrk,R=S(_*v),T=new Uint8Array(t.exports.memory.buffer);T.set(r(y),R);var I=x(R,_,v);return S(R-S(0)),I}function b(x,y,_,v,S,R,T,I){var D=t.exports.sbrk,P=D(I*4),L=D(_*v),B=S?D(_*R):0,k=new Uint8Array(t.exports.memory.buffer);k.set(r(y),L),S&&k.set(r(S),B);var N=x(P,L,_,v,B,R,T,I);k=new Uint8Array(t.exports.memory.buffer);var G=new Uint32Array(N);return r(G).set(k.subarray(P,P+N*4)),D(P-D(0)),G}function g(x,y,_,v,S,R,T,I,D){var P=t.exports.sbrk,L=P(4),B=P(_*4),k=P(S*R),N=P(_*4),G=T?P(S):0,j=new Uint8Array(t.exports.memory.buffer);j.set(r(v),k),j.set(r(y),N),T&&j.set(r(T),G);var W=x(B,N,_,k,S,R,G,I,D,L);j=new Uint8Array(t.exports.memory.buffer);var te=new Uint32Array(W);r(te).set(j.subarray(B,B+W*4));var ce=new Float32Array(1);return r(ce).set(j.subarray(L,L+4)),P(L-P(0)),[te,ce[0]]}function f(x,y,_,v,S,R,T){var I=t.exports.sbrk,D=I(_*4),P=I(S*R),L=I(_*4),B=new Uint8Array(t.exports.memory.buffer);B.set(r(v),P),B.set(r(y),L);var k=x(D,L,_,P,S,R,T);B=new Uint8Array(t.exports.memory.buffer);var N=new Uint32Array(k);return r(N).set(B.subarray(D,D+k*4)),I(D-I(0)),N}function m(x,y,_,v,S,R){var T=t.exports.sbrk,I=T(_.byteLength),D=T(y.byteLength),P=new Uint8Array(t.exports.memory.buffer);P.set(r(_),I),P.set(r(y),D);var L=_.byteLength/v,B=x(0,0,D,y.length,I,L,v,S,R),k=T(B*9*4),N=x(k,B,D,y.length,I,L,v,S,R);s(N<=B),P=new Uint8Array(t.exports.memory.buffer);var G=new Float32Array(N*9);return r(G).set(P.subarray(k,k+G.byteLength)),T(I-T(0)),G}var M={LockBorder:1,Sparse:2,ErrorAbsolute:4,Prune:8,Regularize:16,Permissive:32,RegularizeLight:64,PreserveFolds:128,ErrorClamped:256,_InternalDebug:1<<30},w={Shell:1,Solve:2,Thicken:0,_InternalDebug:1<<30};return{ready:a,supported:!0,compactMesh:function(x){s(x instanceof Uint32Array||x instanceof Int32Array||x instanceof Uint16Array||x instanceof Int16Array),s(x.length%3==0);var y=x.BYTES_PER_ELEMENT==4?x:new Uint32Array(x),_=c(t.exports.meshopt_optimizeVertexFetchRemap,y,h(x)+1);if(x!==y)for(var v=0;v<y.length;++v)x[v]=y[v];return _},generatePositionRemap:function(x,y){return s(x instanceof Float32Array),s(x.length%y==0),s(y>=3),o(t.exports.meshopt_generatePositionRemap,x,x.length/y,y)},simplify:function(x,y,_,v,S,R){s(x instanceof Uint32Array||x instanceof Int32Array||x instanceof Uint16Array||x instanceof Int16Array),s(x.length%3==0),s(y instanceof Float32Array),s(y.length%_==0),s(_>=3),s(v>=0&&v<=x.length),s(v%3==0),s(S>=0);for(var T=0,I=0;I<(R?R.length:0);++I)s(R[I]in M),T|=M[R[I]];var D=x.BYTES_PER_ELEMENT==4?x:new Uint32Array(x),P=d(t.exports.meshopt_simplify,D,x.length,y,y.length/_,_*4,v,S,T);return P[0]=x instanceof Uint32Array?P[0]:new x.constructor(P[0]),P},simplifyWithAttributes:function(x,y,_,v,S,R,T,I,D,P){s(x instanceof Uint32Array||x instanceof Int32Array||x instanceof Uint16Array||x instanceof Int16Array),s(x.length%3==0),s(y instanceof Float32Array),s(y.length%_==0),s(_>=3),s(v instanceof Float32Array),s(v.length==S*(y.length/_)),s(S>=0),s(T==null||T instanceof Uint8Array),s(T==null||T.length==y.length/_),s(I>=0&&I<=x.length),s(I%3==0),s(D>=0),s(Array.isArray(R)),s(S>=R.length),s(R.length<=32);for(var L=0;L<R.length;++L)s(R[L]>=0);for(var B=0,L=0;L<(P?P.length:0);++L)s(P[L]in M),B|=M[P[L]];var k=x.BYTES_PER_ELEMENT==4?x:new Uint32Array(x),N=p(t.exports.meshopt_simplifyWithAttributes,k,x.length,y,y.length/_,_*4,v,S*4,new Float32Array(R),T,I,D,B);return N[0]=x instanceof Uint32Array?N[0]:new x.constructor(N[0]),N},simplifyWithUpdate:function(x,y,_,v,S,R,T,I,D,P){s(x instanceof Uint32Array||x instanceof Int32Array||x instanceof Uint16Array||x instanceof Int16Array),s(x.length%3==0),s(y instanceof Float32Array),s(y.length%_==0),s(_>=3),s(v instanceof Float32Array),s(v.length==S*(y.length/_)),s(S>=0),s(T==null||T instanceof Uint8Array),s(T==null||T.length==y.length/_),s(I>=0&&I<=x.length),s(I%3==0),s(D>=0),s(Array.isArray(R)),s(S>=R.length),s(R.length<=32);for(var L=0;L<R.length;++L)s(R[L]>=0);for(var B=0,L=0;L<(P?P.length:0);++L)s(P[L]in M),B|=M[P[L]];var k=x.BYTES_PER_ELEMENT==4?x:new Uint32Array(x),N=u(t.exports.meshopt_simplifyWithUpdate,k,x.length,y,y.length/_,_*4,v,S*4,new Float32Array(R),T,I,D,B);if(x!==k)for(var L=0;L<N[0];++L)x[L]=k[L];return N},getScale:function(x,y){return s(x instanceof Float32Array),s(x.length%y==0),s(y>=3),l(t.exports.meshopt_simplifyScale,x,x.length/y,y*4)},simplifyPoints:function(x,y,_,v,S,R){return s(x instanceof Float32Array),s(x.length%y==0),s(y>=3),s(_>=0&&_<=x.length/y),v?(s(v instanceof Float32Array),s(v.length%S==0),s(S>=3),s(x.length/y==v.length/S),b(t.exports.meshopt_simplifyPoints,x,x.length/y,y*4,v,S*4,R||0,_)):b(t.exports.meshopt_simplifyPoints,x,x.length/y,y*4,void 0,0,0,_)},simplifySloppy:function(x,y,_,v,S,R){s(x instanceof Uint32Array||x instanceof Int32Array||x instanceof Uint16Array||x instanceof Int16Array),s(x.length%3==0),s(y instanceof Float32Array),s(y.length%_==0),s(_>=3),s(v==null||v instanceof Uint8Array),s(v==null||v.length==y.length/_),s(S>=0&&S<=x.length),s(S%3==0),s(R>=0);var T=x.BYTES_PER_ELEMENT==4?x:new Uint32Array(x),I=g(t.exports.meshopt_simplifySloppy,T,x.length,y,y.length/_,_*4,v,S,R);return I[0]=x instanceof Uint32Array?I[0]:new x.constructor(I[0]),I},simplifyPrune:function(x,y,_,v){s(x instanceof Uint32Array||x instanceof Int32Array||x instanceof Uint16Array||x instanceof Int16Array),s(x.length%3==0),s(y instanceof Float32Array),s(y.length%_==0),s(_>=3),s(v>=0);var S=x.BYTES_PER_ELEMENT==4?x:new Uint32Array(x),R=f(t.exports.meshopt_simplifyPrune,S,x.length,y,y.length/_,_*4,v);return R=x instanceof Uint32Array?R:new x.constructor(R),R},remesh:function(x,y,_,v,S){s(x instanceof Uint32Array||x instanceof Int32Array||x instanceof Uint16Array||x instanceof Int16Array),s(x.length%3==0),s(y instanceof Float32Array),s(y.length%_==0),s(_>=3),s(v>=4&&v<=256);for(var R=0,T=0;T<(S?S.length:0);++T)s(S[T]in w),R|=w[S[T]];var I=x.BYTES_PER_ELEMENT==4?x:new Uint32Array(x);return m(t.exports.meshopt_remesh,I,y,_*4,v,R)}}})();var RM=(function(){var i="b9H79Tebbbe:neP9Geueu9Geub9Gbb9Giuuueu9Gmuuuuuuuuuuu9999eu9Gouuuuuueu9Gruuuuuuub9Gxuuuuuuuuuuuueu9Gxuuuuuuuuuuu99eu9GPuuuuuuuuuuuuu99b9Gouuuuuub9Gwuuuuuuuub9Gvuuuuub9GluuuubiQXdilvorwDqokoqxmbiibeilve9Weiiviebeoweuecj:Gdkr;Zeqo9TW9T9VV95dbH9F9F939H79T9F9J9H229F9Jt9VV7bb8A9TW79O9V9Wt9F9I919P29K9nW79O2Wt79c9V919U9KbeY9TW79O9V9Wt9F9I919P29K9nW79O2Wt7S2W94bd39TW79O9V9Wt9F9I919P29K9nW79O2Wt79t9W9Ht9P9H2bo39TW79O9V9Wt9F9J9V9T9W91tWJ2917tWV9c9V919U9K7bw39TW79O9V9Wt9F9J9V9T9W91tW9nW79O2Wt9c9V919U9K7bkE9TW79O9V9Wt9F9J9V9T9W91tW9t9W9OWVW9c9V919U9K7bxL9TW79O9V9Wt9F9V9Wt9P9T9P96W9nW79O2WtbPl79IV9RbsDwebcekdOAq;W:leXdbkIbabaec9:fgefcufae9Ugeabci9Uadfcufad9Ugbaeab0Ek:88JDPue99eux99due99euo99iu8Jjjjjbc:WD9Rgm8KjjjjbdndnalmbcbhPxekamc:Cwfcbc;Kbz:rjjjb8AcuaocdtgsaocFFFFi0Ehzcbyd;0:G:cjbhHdndnalcb9imbaoal9nmbamazaHHjjjjbbgHBd:CwamceBd;8wamazcbyd;0:G:cjbHjjjjbbgOBd:GwamcdBd;8wamcualcdtalcFFFFi0Ecbyd;0:G:cjbHjjjjbbgABd:KwamciBd;8waihzalhsinaHazydbcdtfcbBdbazclfhzascufgsmbkaihzalhsinaHazydbcdtfgCaCydbcefBdbazclfhzascufgsmbkaihzalhCcbhXindnaHazydbcdtgQfgsydbcb9imbaOaQfaXBdbasasydbgQcjjjj94VBdbaQaXfhXkazclfhzaCcufgCmbkalci9UhLdnalci6mbcbhzaihsinascwfydbhCasclfydbhXaOasydbcdtfgQaQydbgQcefBdbaAaQcdtfazBdbaOaXcdtfgXaXydbgXcefBdbaAaXcdtfazBdbaOaCcdtfgCaCydbgCcefBdbaAaCcdtfazBdbascxfhsaLazcefgz9hmbkkaihzalhsindnaHazydbcdtgCfgXydbgQcu9kmbaXaQcFFFFrGgQBdbaOaCfgCaCydbaQ9RBdbkazclfhzascufgsmbxdkkamazaHHjjjjbbgHBd:CwamceBd;8wamazcbyd;0:G:cjbHjjjjbbgOBd:GwamcdBd;8wamcualcdtalcFFFFi0Ecbyd;0:G:cjbHjjjjbbgABd:KwamciBd;8waHcbasz:rjjjbhXaihzalhsinaXazydbcdtfgCaCydbcefBdbazclfhzascufgsmbkalci9UhLdnaoTmbcbhzaOhsaXhCaohQinasazBdbasclfhsaCydbazfhzaCclfhCaQcufgQmbkkdnalci6mbcbhzaihsinascwfydbhCasclfydbhQaOasydbcdtfgKaKydbgKcefBdbaAaKcdtfazBdbaOaQcdtfgQaQydbgQcefBdbaAaQcdtfazBdbaOaCcdtfgCaCydbgCcefBdbaAaCcdtfazBdbascxfhsaLazcefgz9hmbkkaoTmbcbhzaohsinaOazfgCaCydbaXazfydb9RBdbazclfhzascufgsmbkkamaLcbyd;0:G:cjbHjjjjbbgzBd:OwamclBd;8wazcbaLz:rjjjbhYamcuaLcK2alcjjjjd0Ecbyd;0:G:cjbHjjjjbbg8ABd:SwamcvBd;8wJbbbbhEdnalci6g3mbarcd4hKaihsa8AhzaLhrJbbbbh5inavasclfydbaK2cdtfgCIdlh8EavasydbaK2cdtfgXIdlhEavascwfydbaK2cdtfgQIdlh8FaCIdwhaaXIdwhhaQIdwhgazaCIdbg8JaXIdbg8KMaQIdbg8LMJbbnn:vUdbazclfaXIdlaCIdlMaQIdlMJbbnn:vUdbaQIdwh8MaCIdwh8NaXIdwhyazcxfa8EaE:tg8Eagah:tggNaaah:tgaa8FaE:tghN:tgEJbbbbJbbjZa8Ja8K:tg8FahNa8Ea8La8K:tg8KN:tghahNaEaENaaa8KNa8FagN:tgEaENMMg8K:rg8E:va8KJbbbb9BEg8KNUdbazczfaEa8KNUdbazcCfaha8KNUdbazcwfa8Maya8NMMJbbnn:vUdba5a8EMh5ascxfhsazcKfhzarcufgrmbka5aL:Z:vJbbbZNhEkamcuaLcdtalcFFFF970Ecbyd;0:G:cjbHjjjjbbgCBd:WwamcoBd;8waq:Zhhdna3mbcbhzaChsinasazBdbasclfhsaLazcefgz9hmbkkaEahNhhamcuaLcltalcFFFFd0Ecbyd;0:G:cjbHjjjjbbg8PBd:0wamcrBd;8wcba8Pa8AaCaLcbz:djjjb8AJFFuuh8MJFFuuh8NJFFuuhydnalci6mbJFFuuhya8AhzaLhsJFFuuh8NJFFuuh8MinazcwfIdbgEa8Ma8MaE9EEh8MazclfIdbgEa8Na8NaE9EEh8NazIdbgEayayaE9EEhyazcKfhzascufgsmbkkah:rhEamaocetgzcuaocu9kEcbyd;0:G:cjbHjjjjbbgCBd:4wdndnaoal9nmbaihzalhsinaCazydbcetfcFFi87ebazclfhzascufgsmbxdkkaCcFeazz:rjjjb8AkaEJbbbZNh8JcuhIdnalci6mbcbhsJFFuuhEa8AhzcuhIinazcwfIdba8M:tghahNazIdbay:tghahNazclfIdba8N:tghahNMM:rghaEaIcuSahaE9DVgXEhEasaIaXEhIazcKfhzaLascefgs9hmbkkamczfcbcjwz:rjjjb8Aam9cb83iwam9cb83ibaxa8JNh8RJbbjZak:th8Lcbh8SJbbbbhRJbbbbh8UJbbbbh8VJbbbbh8WJbbbbh8XJbbbbh8Ycbh8ZcbhPinJbbbbhEdna8STmbJbbjZa8S:Z:vhEkJbbbbhhdna8Ya8YNa8Wa8WNa8Xa8XNMMg8KJbbbb9BmbJbbjZa8K:r:vhhka8VaENh8Ka8UaENh5aRaENh8EaIhLdndndndndna8SaPVTmbamydwg80Tmea8YahNh8Fa8XahNhaa8WahNhgaeamydbcdtfh81cbh3JFFuuhEcvhQcuhLindnaHa81a3cdtfydbcdtgzfydbgvTmbaAaOazfydbcdtfhsindndnaCaiasydbgKcx2fgzclfydbgrcetf8Vebcs4aCazydbgXcetf8Vebcs4faCazcwfydbglcetf8Vebcs4fgombcbhzxekcehzaHaXcdtfydbgXceSmbcehzaHarcdtfydbgrceSmbcehzaHalcdtfydbglceSmbdnarcdSaXcdSfalcdSfcd6mbaocefhzxekaocdfhzkdnazaQ9kmba8AaKcK2fgXIdwa8K:tghahNaXIdba8E:tghahNaXIdla5:tghahNMM:ra8J:va8LNJbbjZMJ9VO:d86JbbjZaXIdCa8FNaXIdxagNaaaXIdzNMMakN:tghahJ9VO:d869DENghaEazaQ6ahaE9DVgXEhEaKaLaXEhLazaQaXEhQkasclfhsavcufgvmbkka3cefg3a809hmbkkaLcu9hmekama8KUd:ODama5Ud:KDama8EUd:GDamcuBd:qDamcFFF;7rBdjDa8Pcba8AaYamc:GDfamc:qDfamcjDfz:ejjjbamyd:qDhLdndnaxJbbbb9ETmba8SaD6mbaLcuSmeceh3amIdjDa8R9EmixdkaLcu9hmekdna8STmbabaPcltfgHam8Piw83dwaHam8Pib83dbaPcefhPkc3hHinamc:CwfaHfydbcbyd;4:G:cjbH:bjjjbbaHc98fgHc989hmbxvkkcbh3a8Saq9pmbamydwaCaiaLcx2fgzydbcetf8Vebcs4aCazcwfydbcetf8Vebcs4faCazclfydbcetf8Vebcs4ffaw9nmekcbhzcbhsdna8ZTmbcbhsamczfhXinamczfascdtfaXydbgQBdbaXclfhXasaYaQfRbbTfhsa8Zcufg8ZmbkkamydwhlamydbhXam9cu83i:GDam9cu83i:ODam9cu83i:qDam9cu83i:yDinamcjDfazfcFFF;7rBdbazclfgzcz9hmbkasc;8easclfc:bd6Eg8Zcdth80dnalTmbaeaXcdtfhocbhrindnaHaoarcdtfydbcdtgzfydbgvTmbaAaOazfydbcdtfhscuhQcuhzinaHaiasydbgKcx2fgXclfydbcdtfydbaHaXydbcdtfydbfaHaXcwfydbcdtfydbfgXazaXaz6gXEhzaKaQaXEhQasclfhsavcufgvmbkaQcuSmba8AaQcK2fgsIdwa8M:tgEaENasIdbay:tgEaENasIdla8N:tgEaENMM:rhEcbhsindndnazamc:qDfasfgvydbgX6mbazaX9hmeaEamcjDfasfIdb9FTmekavazBdbamc:GDfasfaQBdbamcjDfasfaEUdbxdkasclfgscz9hmbkkarcefgral9hmbkkamczfa80fhQcbhzcbhsindnamc:GDfazfydbgXcuSmbaQascdtfaXBdbascefhskazclfgzcz9hmbkasa8Zfg8ZTmbJFFuuhhcuhKamczfhza8ZhvcuhQina8AazydbgXcK2fgsIdwa8M:tgEaENasIdbay:tgEaENasIdla8N:tgEaENMM:rhEdndnaHaiaXcx2fgsclfydbcdtfydbaHasydbcdtfydbfaHascwfydbcdtfydbfgsaQ6mbasaQ9hmeaEah9DTmekaEhhashQaXhKkazclfhzavcufgvmbkaKcuSmbaKhLkdnamaiaLcx2fgrydbarclfydbarcwfydbaCabaeadaPawaqa3z:fjjjbTmbaPcefhPJbbbbhRJbbbbh8UJbbbbh8VJbbbbh8WJbbbbh8XJbbbbh8YkcbhXinaAaOaraXcdtfydbcdtgsfydbcdtfgKhzaHasfgvydbgQhsdnaQTmbdninazydbaLSmeazclfhzascufgsTmdxbkkazaKaQcdtfc98fydbBdbavavydbcufBdbkaXcefgXci9hmbka8AaLcK2fgzIdbhEazIdlhhazIdwh8KazIdxh5azIdzh8EazIdCh8FaYaLfce86bba8Ya8FMh8Ya8Xa8EMh8Xa8Wa5Mh8Wa8Va8KMh8Va8UahMh8UaRaEMhRamydxh8Sxbkkamc:WDf8KjjjjbaPkjoivuv99lu8Jjjjjbca9Rgo8Kjjjjbdndnalcw0mbaiydbhraeabcitfgwalcdtciVBdlawarBdbdnalcd6mbaiclfhralcufhDawcxfhwinarydbhqawcuBdbawc98faqBdbawcwfhwarclfhraDcufgDmbkkalabfhwxekcbhqaocbBdKao9cb83izaocbBdwao9cb83ibJbbjZhkJbbjZhxinadaiaqcdtfydbcK2fhDcbhwinaoczfawfgraDawfIdbgmarIdbgP:tgsaxNaPMgPUdbaoawfgrasamaP:tNarIdbMUdbawclfgwcx9hmbkJbbjZakJbbjZMgk:vhxaqcefgqal9hmbkcbhradcbcecdaoIdlgmaoIdwgP9GEgwaoIdbgsaP9GEawasam9GEgzcdtgwfhHaoczfawfIdbhmaihwalhDinaiarcdtfgqydbhOaqawydbgABdbawaOBdbawclfhwaraHaAcK2fIdbam9DfhraDcufgDmbkdndnarcv6mbavc8X9kmbaralc98f6mekaiydbhraeabcitfgwalcdtciVBdlawarBdbaiclfhralcufhDawcxfhwinarydbhqawcuBdbawc98faqBdbawcwfhwarclfhraDcufgDmbkalabfhwxekaeabcitfgwamUdbawawydlc98GazVBdlabcefaeadaiaravcefgqz:djjjbhDawawydlciGaDabcu7fcdtVBdlaDaeadaiarcdtfalar9Raqz:djjjbhwkaocaf8Kjjjjbawk;Oddvue99dninabaecitfgrydlgwcd4gDTmednawciGgqci9hmbcihqdnawcl6mbabaecitfhbcbheawhqcehkindnaiabydbgDfRbbmbcbhkadaDcK2fgwIdwalIdw:tgxaxNawIdbalIdb:tgxaxNawIdlalIdl:tgxaxNMM:rgxaoIdb9DTmbaoaxUdbavaDBdbarydlhqkabcwfhbaecefgeaqcd46mbkakceGTmikaraqciGBdlskdnabcbaDalaqcdtfIdbarIdb:tgxJbbbb9FEgwaD7aecefgDfgecitfydlabawaDfgDcitfydlVci0mbaraqBdlkabaDadaialavaoz:ejjjbax:laoIdb9Fmbkkkjlevudndnabydwgxaladcetfgm8Vebcs4alaecetfgP8Vebgscs4falaicetfgz8Vebcs4ffaD0mbakmbcbhDabydxaq6mekavawcltfgxab8Pdw83dwaxab8Pdb83dbabydbhDdnabydwgwTmbaoaDcdtfhxawhsinalaxydbcetfcFFi87ebaxclfhxascufgsmbkkabaDawfBdbabydxhxab9cb83dwababydlaxci2fBdlaP8VebhscehDcbhxkdnascztcz91cu9kmbabaxcefBdwaPax87ebaoabydbcdtfaxcdtfaeBdbkdnam8Uebcu9kmbababydwgxcefBdwamax87ebaoabydbcdtfaxcdtfadBdbkdnaz8Uebcu9kmbababydwgxcefBdwazax87ebaoabydbcdtfaxcdtfaiBdbkarabydlfabydxci2faPRbb86bbarabydlfabydxci2fcefamRbb86bbarabydlfabydxci2fcdfazRbb86bbababydxcefBdxaDk:mPrHue99eue99eue99iu8Jjjjjbc;W;Gb9Rgx8KjjjjbdndnalmbcbhmxekcbhPaxc:m;Gbfcbc;Kbz:rjjjb8Aaxcualci9UgscltascjjjjiGEcbyd;0:G:cjbHjjjjbbgzBd:m9GaxceBd;S9GaxcuascK2gHcKfalcpFFFe0Ecbyd;0:G:cjbHjjjjbbgOBd:q9GaxcdBd;S9Gdnalci6gAmbarcd4hCascdthXaOhQazhLinavaiaPcx2fgrydwaC2cdtfhKavarydlaC2cdtfhYavarydbaC2cdtfh8AcbhraLhEinaQarfgma8Aarfg3Idbg5aYarfg8EIdbg8Fa5a8F9DEg5UdbamaKarfgaIdbg8Fa5a8Fa59DEg8FUdbamcxfgma3Idbg5a8EIdbgha5ah9EEg5UdbamaaIdbgha5aha59EEg5UdbaEa8Fa5MJbbbZNUdbaEaXfhEarclfgrcx9hmbkaQcKfhQaLclfhLaPcefgPas9hmbkkaOaHfgr9cb83dbar9cb83dzar9cb83dwaxcuascx2gralc:bjjjl0Ecbyd;0:G:cjbHjjjjbbgHBdN9GaxciBd;S9GascdthgazarfhvaxcwVhPaxclVhCaHh8Jazh8KcbhLinaxcbcj;Gbz:rjjjbhEaLas2cdthadnaAmba8Khrash3inaEarydbgmc8F91cjjjj94Vam7gmcQ4cx2fg8Ea8EydwcefBdwaEamcd4cFrGcx2fg8Ea8EydbcefBdbaEamcx4cFrGcx2fgmamydlcefBdlarclfhra3cufg3mbkkazaafh8AaHaafhXcbhmcbh3cbh8EcbhainaEamfgrydbhQara3BdbarcwfgKydbhYaKaaBdbarclfgrydbhKara8EBdbaQa3fh3aYaafhaaKa8Efh8Eamcxfgmcj;Gb9hmbkdnaAmbcbhravhminamarBdbamclfhmasarcefgr9hmbkavhrashminaEa8Aarydbg3cdtfydbg8Ec8F91a8E7cd4cFrGcx2fg8Ea8Eydbg8EcefBdbaXa8Ecdtfa3Bdbarclfhramcufgmmbka8JhrashminaCa8Aarydbg3cdtfydbg8Ec8F91a8E7cx4cFrGcx2fg8Ea8Eydbg8EcefBdbava8Ecdtfa3BdbarclfhramcufgmmbkavhrashminaPa8Aarydbg3cdtfydbg8Ec8F91cjjjj94Va8E7cQ4cx2fg8Ea8Eydbg8EcefBdbaXa8Ecdtfa3Bdbarclfhramcufgmmbkka8Jagfh8Ja8Kagfh8KaLcefgLci9hmbkaEaocetgrcuaocu9kEcbyd;0:G:cjbHjjjjbbgKBd:y9GaEclBd;S9Gdndnaoal9nmbaihralhminaKarydbcetfcFFi87ebarclfhramcufgmmbxdkkaKcFearz:rjjjb8Akcbh8EaEascbyd;0:G:cjbHjjjjbbg8ABd:C9GaOaHaHascdtfaHascitfa8AascbazaKaiawaDaqakz:hjjjbdndnalci6mba8Ahrashmina8EarRbbfh8EarcefhramcufgmmbkaE9cb83iwaE9cb83ibalawc9:fgrfcufar9UgrasaDfcufaD9Ugmaram0EhYcbhmcbhra8Ehaincbh3dnarTmba8AarfRbbceSh3kamaEaiaHydbcx2fgQydbaQclfydbaQcwfydbaKabaeadamawaqa3a3ce7a8EaY9nVaaamfaY6VGz:fjjjbfhmaHclfhHaaa8AarfRbb9Rhaasarcefgr9hmbkaEydxTmeabamcltfgraE8Piw83dwaraE8Pib83dbamcefhmxekaE9cb83iwaE9cb83ibcbhmkczhrinaEc:m;Gbfarfydbcbyd;4:G:cjbH:bjjjbbarc98fgrc989hmbkkaxc;W;Gbf8Kjjjjbamk:wKDQue99iue99iul9:euw99iu8Jjjjjbc;qb9RgP8Kjjjjbaxhsaxhzdndnavax0gHmbdnavTmbcbhOaehzavhAinawaDazydbcx2fgCcwfydbcetfgX8VebhQawaCclfydbcetfgL8VebhKawaCydbcetfgC8VebhYaXce87ebaLce87ebaCce87ebaOaKcs4aYcs4faQcs4ffhOazclfhzaAcufgAmbkaehzavhAinawaDazydbcx2fgCcwfydbcetfcFFi87ebawaCclfydbcetfcFFi87ebawaCydbcetfcFFi87ebazclfhzaAcufgAmbkcehzaqhsaOaq0mekalce86bbalcefcbavcufz:rjjjb8AxekaPaiBdxaPadBdwaPaeBdlavakaqci9Ug8Aaka8Aak6EaHEgK9RhEaxaK9Rh3aKcufh5aKceth8EaKcdtgCc98fh8FavcitgOaC9Rarfc98fhaascufhhavcufhgaraOfh8JJbbjZas:Y:vh8KcbazceakaxSEg8Lcdtg8M9Rh8NJFFuuhycuh8PcbhIcbh8RinaPclfa8RcdtfydbhQaPcb8Pd:y:G:cjbg8S83i9iaPcb8Pd:q:G:cjbgR83inaPcb8Pd1:G:cjbg8U83iUaPcb8Pdj:G:cjbg8V83i8WaPa8S83iyaPaR83iaaPa8U83iKaPa8V83izaQavcdtgYfh8WcbhXinabaQaXcdtgLfydbcK2fhAcbhzinaPc8WfazfgCaAazfgOIdbg8XaCIdbg8Ya8Xa8Y9DEUdbaCczfgCaOcxfIdbg8XaCIdbg8Ya8Xa8Y9EEUdbazclfgzcx9hmbkaba8WaXcu7cdtfydbcK2fhAcbhzaPIdUh8ZaPId9ih80aPId80h81aPId9ehBaPId8Wh83aPIdnhUinaPczfazfgCaAazfgOIdbg8XaCIdbg8Ya8Xa8Y9DEUdbaCczfgCaOcxfIdbg8XaCIdbg8Ya8Xa8Y9EEUdbazclfgzcx9hmbkaraLfgza80a8Z:tg8XaUa83:tg8YNa8YaBa81:tg8ZNa8Za8XNMMUdbazaYfaPIdyaPIdK:tg8XaPIdaaPIdz:tg8YNa8YaPId8KaPIdC:tg8ZNa8Za8XNMMUdbaXcefgXav9hmbkcbh85dnaHmbcbhAaQhza8JhCavhXinawaDazydbcx2fgOcwfydbcetfgL8Vebh8WawaOclfydbcetfg858Vebh86awaOydbcetfgO8Vebh87aLce87eba85ce87ebaOce87ebaCaAa86cs4a87cs4fa8Wcs4ffgABdbazclfhzaCclfhCaXcufgXmbkavhCinawaDaQydbcx2fgzcwfydbcetfcFFi87ebawazclfydbcetfcFFi87ebawazydbcetfcFFi87ebaQclfhQaCcufgCmbka8Jh85kdndndndndndndndndndndnava8E6mba8Eax9nmeavavaK9UgzaK29Raza320mda5aE9pmqa85Th87ceh8WaEhQxwka5ag9pmDa8Eax9nmixokavaK6mea5aE9pmwcehQaEhXa85Tmixlka5ag6mlxrka5ag9pmokcbhQaghXa85mekJFFuuh8XcbhLa5hzindnazcefgCaK6mbaQavaC9RgOaK6GmbarazcdtfIdbg8YaC:YNaravaz9RcdtfaYfc94fIdbg8ZaO:YNMg80a8X9Embdndna8KaOahf:YNg81:lJbbb9p9DTmba81:OhAxekcjjjj94hAka8ZasaA2aO9R:YNh8Zdndna8Kazasf:YNg81:lJbbb9p9DTmba81:OhOxekcjjjj94hOkamasaO2aC9R:Ya8YNa8ZMNa80Mg8Ya8Xa8Ya8X9DgOEh8XaCaLaOEhLkaza8LfgzaX6mbxlkkJFFuuh8XcbhLaEhCaahAa8FhOaKhzindnazaK6mbaQaCaK6GmbaraOfIdbg8Yaz:YNaAIdbg8ZaC:YNMg80a8X9Embdndna8Ka85aOfydbgYahf:YNg81:lJbbb9p9DTmba81:Oh8Wxekcjjjj94h8Wkamasa8W2aY9R:Yg81a8YNa8Za81NMNa80Mg8Ya8Xa8Ya8X9DgYEh8XazaLaYEhLkaCa8L9RhCaAa8NfhAaOa8MfhOaza8LfgzcufaX6mbxikka85Th87cbh8WaghQkJFFuuh8XcbhLaEhCaahAa8FhOaKhzindnazazaK9UgXaK29RaXa320mbdna8WTmbaCaCaK9UgXaK29RaXa320mekaraOfIdbg8Yaz:YNaAIdbg8ZaC:YNMg80a8X9EmbazhXaChYdna87mba85aOfydbgXhYkdndna8KaYahf:YNg81:lJbbb9p9DTmba81:Oh86xekcjjjj94h86ka8Zasa862aY9R:YNh8Zdndna8KaXahf:YNg81:lJbbb9p9DTmba81:OhYxekcjjjj94hYkamasaY2aX9R:Ya8YNa8ZMNa80Mg8Ya8Xa8Ya8X9DgXEh8XazaLaXEhLkaCa8L9RhCaAa8NfhAaOa8MfhOaza8LfgzcufaQ6mbkkaLTmba8Xay9DTmba8XhyaLhIa8Rh8Pka8Rcefg8Rci9hmbkdndnaoc8X9kmba8Pcb9omeka8Acufh85cbhYindndndnavaY9RaxaYaxfav0Eg8WTmbcbhAaeaYcdtfgzhCa8WhXinawaDaCydbcx2fgOcwfydbcetfgQ8VebhbawaOclfydbcetfgL8VebhrawaOydbcetfgO8VebhKaQce87ebaLce87ebaOce87ebaAarcs4aKcs4fabcs4ffhAaCclfhCaXcufgXmbka8WhOinawaDazydbcx2fgCcwfydbcetfcFFi87ebawaCclfydbcetfcFFi87ebawaCydbcetfcFFi87ebazclfhzaOcufgOmbkaAaq0mekalaYfgzce86bbazcefcba8Wcufz:rjjjb8AxekalaYfgzce86bbazcefcba85z:rjjjb8Aa8Ah8Wka8WaYfgYav9pmdxbkkaravcdtg8WfhLdnaITmbaPclfa8PcdtfydbhzaIhCinaLazydbfcb86bbazclfhzaCcufgCmbkkdnavaI9nmbaPclfa8PcdtfydbaIcdtfhzavaI9RhCinaLazydbfce86bbazclfhzaCcufgCmbkkcbhYindnaYa8PSmbcbhzaraPclfaYcdtfydbgKa8Wz:qjjjbhCavhXaIhOinaKaOazaLaCydbgQfRbbgAEcdtfaQBdbaCclfhCaOaAfhOazaA9RcefhzaXcufgXmbkkaYcefgYci9hmbkabaeadaialaIaocefgCarawaDaqakaxamz:hjjjbabaeaIcdtgzfadazfaiazfalaIfavaI9RaCarawaDaqakaxamz:hjjjbkaPc;qbf8Kjjjjbk:Seeru8Jjjjjbc:q;ab9Rgo8Kjjjjbaoc:q8WfcFecjzz:rjjjb8AcbhrdnadTmbaehwadhDinaoarcdtfawydbgqBdbaoc:q8WfaqcFiGcdtfgkydbhxakaqBdbawclfhwaraxaq9hfhraDcufgDmbkkabaeadaoaraiavz:jjjjbaoc:q;abf8Kjjjjbk;Sqloud99euD998Jjjjjbc:W;ab9Rgr8KjjjjbdndnadTmbaocd4hwcbhDcbhqindnavaeclfydbaw2cdtfgkIdbavaeydbaw2cdtfgxIdbgm:tgPavaecwfydbaw2cdtfgsIdlaxIdlgz:tgHNakIdlaz:tgOasIdbam:tgAN:tgCaCNaOasIdwaxIdwgX:tgQNakIdwaX:tgOaHN:tgHaHNaOaANaPaQN:tgPaPNMMgOJbbbb9Bmbarc8WfaDcltfgkaCaO:rgO:vgCUdwakaPaO:vgPUdlakaHaO:vgHUdbakaCaXNaHamNazaPNMM:mUdxaDcefhDkaecxfheaqcifgqad6mbkab9cb83dyab9cb83daab9cb83dKab9cb83dzab9cb83dwab9cb83dbaDTmearcbBd8Sar9cb83iKar9cb83izarczfavalaoarc8Sfcbcraiz:kjjjbarIdKhQarIdChLarIdzhKar9cb83iwar9cb83ibararc8WfaDczarc8Sfcbcicbz:kjjjbJbbbbhmdnarIdwgzazNarIdbgHaHNarIdlgXaXNMMgCJbbbb9BmbJbbjZaC:r:vhmkazamNhCaXamNhXaHamNhHJbbjZhmarc8WfheaDhvinaecwfIdbaCNaeIdbaHNaXaeclfIdbNMMgzamazam9DEhmaeczfheavcufgvmbkabaQUdwabaLUdlabaKUdbabarId3UdxdndnamJ;n;m;m899FmbJbbbbhzarc8WfheinaecxfIdbaQaecwfIdbgPNaKaeIdbgONaLaeclfIdbgANMMMaCaPNaHaONaXaANMM:vgPazaPaz9EEhzaeczfheaDcufgDmbkabaCUd8KabaXUdaabaHUd3abaQaCazN:tUdKabaLaXazN:tUdCabaKaHazN:tUdzabJbbjZamamN:t:rgmUdydndnaCJbbj:;aCJbbj:;9GEgzJbbjZazJbbjZ9FEJbb;:9cNJbbbZJbbb:;aCJbbbb9GEMgz:lJbbb9p9DTmbaz:Ohexekcjjjj94hekabae86b8UdndnaXJbbj:;aXJbbj:;9GEgzJbbjZazJbbjZ9FEJbb;:9cNJbbbZJbbb:;aXJbbbb9GEMgz:lJbbb9p9DTmbaz:Ohvxekcjjjj94hvkabav86bRdndnaHJbbj:;aHJbbj:;9GEgzJbbjZazJbbjZ9FEJbb;:9cNJbbbZJbbb:;aHJbbbb9GEMgz:lJbbb9p9DTmbaz:Ohwxekcjjjj94hwkabaw86b8SdndnaecKtcK91:YJbb;:9c:vaC:t:lavcKtcK91:YJbb;:9c:vaX:t:lawcKtcK91:YJbb;:9c:vaH:t:lamMMMJbb;:9cNJbbjZMgm:lJbbb9p9DTmbam:Ohexekcjjjj94hekaecFbaecFb9iEhexekabcjjj;8iBdycFbhekabae86b8Vxekab9cb83dyab9cb83daab9cb83dKab9cb83dzab9cb83dwab9cb83dbkarc:W;abf8Kjjjjbk;7woDuo99eue99euv998Jjjjjbcje9Rgw8Kjjjjbawc;abfcbaocdtgDz:rjjjb8Aawc;GbfcbaDz:rjjjb8AawcafhDawhqaohkinaqcFFF97BdbaDcFFF;7rBdbaqclfhqaDclfhDakcufgkmbkavcd4hxaicd4hmdnadTmbaocx2hPcbhsinashzdnarTmbarascdtfydbhzkaeazam2cdtfgDIdwhHaDIdlhOaDIdbhAalazax2cdtfIdbhCcbhDawcafhqawc;Gbfhvawhkawc;abfhiinaCaDc:O:G:cjbfIdbaHNaDc:G:G:cjbfIdbaANaDc:K:G:cjbfIdbaONMMgXMhQazhLdnaXaC:tgXaqIdbgK9DgYmbavydbhLkavaLBdbazhLdnaQakIdbg8A9EmbaiydbhLa8AhQkaiaLBdbakaQUdbaqaXaKaYEUdbaiclfhiakclfhkavclfhvaqclfhqaPaDcxfgD9hmbkascefgsad9hmbkkJbbbbhQcbhLawc;GbfhDawc;abfhqcbhkinalaqydbgvax2cdtfIdbalaDydbgiax2cdtfIdbaeavam2cdtfgvIdwaeaiam2cdtfgiIdw:tgCaCNavIdbaiIdb:tgCaCNavIdlaiIdl:tgCaCNMM:rMMgCaQaCaQ9EgvEhQakaLavEhLaqclfhqaDclfhDaoakcefgk9hmbkJbbbbhCdnaeawc;abfaLcdtgqfydbgkam2cdtfgDIdwaeawc;Gbfaqfydbgvam2cdtfgqIdwgH:tgXaXNaDIdbaqIdbgA:tg8Aa8ANaDIdlaqIdlgE:tgOaONMMgKJbbbb9ETmbaK:rgCalakax2cdtfIdbMalavax2cdtfIdb:taCaCM:vhCkaQJbbbZNhKaXaCNaHMhHaOaCNaEMhOa8AaCNaAMhAdnadTmbcbhqarhkinaqhDdnarTmbakydbhDkdnalaDax2cdtfIdbg3aeaDam2cdtfgDIdwaH:tgQaQNaDIdbaA:tgCaCNaDIdlaO:tgXaXNMMg5:rgEMg8EaK9ETmbJbbbbh8Adna5Jbbbb9ETmba8EaK:taEaEM:vh8Aka8AaQNaHMhHa8AaXNaOMhOa8AaCNaAMhAa3aKaEMMJbbbZNhKkakclfhkadaqcefgq9hmbkkabaKUdxabaHUdwabaOUdlabaAUdbawcjef8Kjjjjbk:reevu8Jjjjjbcj8W9Rgr8Kjjjjbaici2hwcbhDdnaiTmbarhiawhqinaiaeadRbbgkcdtfydbBdbaDakcefgkaDak0EhDaiclfhiadcefhdaqcufgqmbkkabarawaeaDalaoz:jjjjbarcj8Wf8Kjjjjbk:Eeeeu8Jjjjjbca9Rgo8Kjjjjbab9cb83dyab9cb83daab9cb83dKab9cb83dzab9cb83dwab9cb83dbdnadTmbaocbBd3ao9cb83iwao9cb83ibaoaeadaialaoc3falEavcbalEcrcbz:kjjjbabao8Pib83dbabao8Piw83dwkaocaf8Kjjjjbk::meQu8Jjjjjbcjz9Rgv8KjjjjbcbhoavcjPfcbaez:rjjjb8Aavcjxfcbaez:rjjjb8AdnaiTmbadhoaihrinavcjxfaoRbbfgwawRbbcef86bbavcjxfaocefRbbfgwawRbbcef86bbavcjxfaocdfRbbfgwawRbbcef86bbaocifhoarcufgrmbkcbhDcjehoadhqcehkindndnalTmbcbhxcuhmaqhrakhwcuhPinawcufamaoavcjPfarcefRbbgsfRbb9RcFeGgzci6aoavcjPfarRbbgHfRbb9RcFeGgOci6faoavcjPfarcdfRbbgAfRbb9RcFeGgCci6fgXcOtaOcFr7azaCf9RcwtVavcjxfaAfRbbgzavcjxfaHfRbbgHavcjxfasfRbbgsaHas6Egsazas6EcFe7VgsaP9kgzEhmaXcd6gHaxcefgOal9iVce9hmdasaPazEhPaxaOaHEhxarcifhrawai6hsawcefhwasmbxdkkcuhmaqhrakhwcuhxinawcufamaoavcjPfarcefRbbfRbb9RcFeGci6aoavcjPfarRbbfRbb9RcFeGci6faoavcjPfarcdfRbbfRbb9RcFeGci6fgPax9kgsEhmaPce0meaPaxasEhxarcifhrawai6hPawcefhwaPmbkkadamci2fgrcdfRbbhwarcefRbbhxarRbbhPadaDci2fgrcifaramaD9Rci2zNjjjb8AaPavcjPffaocefgo86bbaPavcjxffgmamRbbcuf86bbaxavcjPffao86bbaxavcjxffgmamRbbcuf86bbarcdfaw86bbarcefax86bbaraP86bbawavcjPffao86bbawavcjxffgrarRbbcuf86bbaqcifhqakcefhkaDcefgDai9hmbkcbhzdnalcb9mmbcbhsavcjPfcbaez:rjjjb8Aadcvfhlinadasci2fgxcefgDRbbhoaxcdfgqRbbhrdndnavcjPfaxRbbgmfRbbmbavcjPfarfRbbhwdndndnavcjPfaofRbbTmbawcFeGTmexikawcFeGmdascefgAai9pmdasc980mdascifhQcbhLarcFeGhCamcFeGhXalhwcbhKcbhYinawcufRbbhPawRbbhOcehkdndnawc9:fRbbgHao9hmbaPcFeGamSmekdnaPcFeGao9hmbaOcFeGamSmekaHamSaOcFeGaoSGhkkceh8AaYceGhYdndnaHar9hmbaPcFeGaoSmekdnaPcFeGar9hmbaOcFeGaoSmekaHaoSaOcFeGarSGh8AkakaYVhYaLaHcFeGgHaXSaPcFeGgPaCSGaPaXSaOcFeGgPaCSGVaHaCSaPaXSGVVhLa8AaKceGVhKdnaAcefgPai9pmbawcifhwaAaQ6hHaPhAaHmekkaYTmeaKmekarhwaohPaohHarhOamhrxdkdnaYTaLVceGTmbaYaKTVaLVceGmekamhwarhParhHamhOaohrxekaohwamhPamhHaohOkavcjPfarfce86bbavcjPfawfce86bbaxaH86bbaqar86bbaDaO86bbavcjPfaPfce86bbalcifhlascefgsai9hmbkkavcFeaecetz:rjjjbhwaici2hrindnawadRbbgmcetfgx8Uebgocu9kmbaxaz87ebawcjlfazcdtfabamcdtfydbBdbazhoazcefhzkadao86bbadcefhdarcufgrmbkazcdthokabavcjlfaoz:qjjjb8Aavcjzf8KjjjjbkObabaiaeadcbz:njjjbk9teiucbcbyd;8:G:cjbgeabcifc98GfgbBd;8:G:cjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaik;LeeeudndnaeabVciGTmbabhixekdndnadcz9pmbabhixekabhiinaiaeydbBdbaiclfaeclfydbBdbaicwfaecwfydbBdbaicxfaecxfydbBdbaeczfheaiczfhiadc9Wfgdcs0mbkkadcl6mbinaiaeydbBdbaeclfheaiclfhiadc98fgdci0mbkkdnadTmbinaiaeRbb86bbaicefhiaecefheadcufgdmbkkabk;aeedudndnabciGTmbabhixekaecFeGc:b:c:ew2hldndnadcz9pmbabhixekabhiinaialBdbaicxfalBdbaicwfalBdbaiclfalBdbaiczfhiadc9Wfgdcs0mbkkadcl6mbinaialBdbaiclfhiadc98fgdci0mbkkdnadTmbinaiae86bbaicefhiadcufgdmbkkabk9teiucbcbyd;8:G:cjbgeabcrfc94GfgbBd;8:G:cjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaikTeeucbabcbyd;8:G:cjbge9Rcifc98GaefgbBd;8:G:cjbdnabZbcztge9nmbabae9RcFFifcz4nb8Akk:3qeludndnadch6mbadTmeabaead;8qbbabskabaeSmbdnaeadabfgi9Rcbadcet9R0mbadTmeabaead;8qbbabskaeab7ciGhldndndnabae9pmbdnalTmbadhvabhixikdnabciGmbadhvabhixdkadTmiabaeRbb86bbadcufhvdnabcefgiciGmbaecefhexdkavTmiabaeRbe86beadc9:fhvdnabcdfgiciGmbaecdfhexdkavTmiabaeRbd86bdadc99fhvdnabcifgiciGmbaecifhexdkavTmiabaeRbi86biabclfhiaeclfheadc98fhvxekdnalmbdnaiciGTmbadTmlabadcufgifglaeaifRbb86bbdnalciGmbaihdxekaiTmlabadc9:fgifglaeaifRbb86bbdnalciGmbaihdxekaiTmlabadc99fgifglaeaifRbb86bbdnalciGmbaihdxekaiTmlabadc98fgdfaeadfRbb86bbkadcl6mbdnadc98fgocxGcxSmbaocd4cefciGhiaec98fhlabc98fhvinavadfaladfydbBdbadc98fhdaicufgimbkkaocx6mbaec9Wfhvabc9WfhoinaoadfgicxfavadfglcxfydbBdbaicwfalcwfydbBdbaiclfalclfydbBdbaialydbBdbadc9Wfgdci0mbkkadTmdadhidnadciGglTmbaecufhvabcufhoadhiinaoaifavaifRbb86bbaicufhialcufglmbkkadcl6mdaec98fhlabc98fhvinavaifgecifalaifgdcifRbb86bbaecdfadcdfRbb86bbaecefadcefRbb86bbaeadRbb86bbaic98fgimbxikkavcl6mbdnavc98fglc3Gc3Smbavalcd4cefcrGgdcdt9RhvinaiaeydbBdbaeclfheaiclfhiadcufgdmbkkalc36mbinaiaeydbBdbaiclfaeclfydbBdbaicwfaecwfydbBdbaicxfaecxfydbBdbaiczfaeczfydbBdbaicCfaecCfydbBdbaicKfaecKfydbBdbaic3faec3fydbBdbaecafheaicafhiavc9Gfgvci0mbkkavTmbdndnavcrGgdmbavhlxekavc94GhlinaiaeRbb86bbaicefhiaecefheadcufgdmbkkavcw6mbinaiaeRbb86bbaicefaecefRbb86bbaicdfaecdfRbb86bbaicifaecifRbb86bbaiclfaeclfRbb86bbaicvfaecvfRbb86bbaicofaecofRbb86bbaicrfaecrfRbb86bbaicwfhiaecwfhealc94fglmbkkabkk:pedbcj:GdktFFuuFFuuFFuubbbbFFuFFFuFFFuFbbbbbbjZbbbbbbbbbbbbbbjZbbbbbbbbbbbbbbjZ86;nAZ86;nAZ86;nAZ86;nA:;86;nAZ86;nAZ86;nAZ86;nA:;86;nAZ86;nAZ86;nAZ86;nA:;bc;0:Gdkxebbbdbbbj:qbb",e=new Uint8Array([32,0,65,2,1,106,34,33,3,128,11,4,13,64,6,253,10,7,15,116,127,5,8,12,40,16,19,54,20,9,27,255,113,17,42,67,24,23,146,148,18,14,22,45,70,69,56,114,101,21,25,63,75,136,108,28,118,29,73,115]);if(typeof WebAssembly!="object")return{supported:!1};var t,a=WebAssembly.instantiate(n(i),{}).then(function(g){t=g.instance,t.exports.__wasm_call_ctors()});function n(g){for(var f=new Uint8Array(g.length),m=0;m<g.length;++m){var M=g.charCodeAt(m);f[m]=M>96?M-97:M>64?M-39:M+4}for(var w=0,m=0;m<g.length;++m)f[w++]=f[m]<60?e[f[m]]:(f[m]-60)*64+f[++m];return f.buffer.slice(0,w)}function s(g){if(!g)throw new Error("Assertion failed")}function r(g){return new Uint8Array(g.buffer,g.byteOffset,g.byteLength)}var o=48,c=16;function h(g,f){var m=g.meshlets[f*4+0],M=g.meshlets[f*4+1],w=g.meshlets[f*4+2],x=g.meshlets[f*4+3];return{vertices:g.vertices.subarray(m,m+w),triangles:g.triangles.subarray(M,M+x*3)}}function d(g,f,m,M,w,x,y,_,v,S){var R=t.exports.sbrk,T=t.exports.meshopt_buildMeshletsBound(f.length,x,y),I=R(T*c),D=R(f.length*4),P=R(f.length),L=R(f.byteLength),B=R(m.byteLength),k=new Uint8Array(t.exports.memory.buffer);k.set(r(f),L),k.set(r(m),B);var N=g(I,D,P,L,f.length,B,M,w,x,y,_,v,S);k=new Uint8Array(t.exports.memory.buffer);for(var G=k.subarray(I,I+N*c),j=new Uint32Array(G.buffer,G.byteOffset,G.byteLength/4).slice(),W=0;W<N;++W){var te=j[W*4+0],ce=j[W*4+1],M=j[W*4+2],he=j[W*4+3];t.exports.meshopt_optimizeMeshlet(D+te*4,P+ce,he,M)}var X=N?j[(N-1)*4+0]+j[(N-1)*4+2]:0,ne=N?j[(N-1)*4+1]+j[(N-1)*4+3]*3:0,K={meshlets:j,vertices:new Uint32Array(k.buffer,D,X).slice(),triangles:new Uint8Array(k.buffer,P,ne).slice(),meshletCount:N};return R(I-R(0)),K}function p(g){var f=new Float32Array(t.exports.memory.buffer,g,o/4);return{centerX:f[0],centerY:f[1],centerZ:f[2],radius:f[3],coneApexX:f[4],coneApexY:f[5],coneApexZ:f[6],coneAxisX:f[7],coneAxisY:f[8],coneAxisZ:f[9],coneCutoff:f[10]}}function u(g,f,m,M){var w=t.exports.sbrk,x=[],y=w(f.byteLength),_=w(g.vertices.byteLength),v=w(g.triangles.byteLength),S=w(o),R=new Uint8Array(t.exports.memory.buffer);R.set(r(f),y),R.set(r(g.vertices),_),R.set(r(g.triangles),v);for(var T=0;T<g.meshletCount;++T){var I=g.meshlets[T*4+0],D=g.meshlets[T*4+1],P=g.meshlets[T*4+3];t.exports.meshopt_computeMeshletBounds(S,_+I*4,v+D,P,y,m,M),x.push(p(S))}return w(y-w(0)),x}function l(g,f,m,M){var w=t.exports.sbrk,x=w(o),y=w(g.byteLength),_=w(f.byteLength),v=new Uint8Array(t.exports.memory.buffer);v.set(r(g),y),v.set(r(f),_),t.exports.meshopt_computeClusterBounds(x,y,g.length,_,m,M);var S=p(x);return w(x-w(0)),S}function b(g,f,m,M,w){var x=t.exports.sbrk,y=x(o),_=x(g.byteLength),v=M?x(M.byteLength):0,S=new Uint8Array(t.exports.memory.buffer);S.set(r(g),_),M&&S.set(r(M),v),t.exports.meshopt_computeSphereBounds(y,_,f,m,v,M?w:0);var R=p(y);return x(y-x(0)),R}return{ready:a,supported:!0,buildMeshlets:function(g,f,m,M,w,x){s(g.length%3==0),s(f instanceof Float32Array),s(f.length%m==0),s(m>=3),s(M>=3&&M<=256),s(w>=1&&w<=512),x=x||0;var y=g.BYTES_PER_ELEMENT==4?g:new Uint32Array(g);return d(t.exports.meshopt_buildMeshletsFlex,y,f,f.length/m,m*4,M,w,w,x,0)},buildMeshletsFlex:function(g,f,m,M,w,x,y,_){s(g.length%3==0),s(f instanceof Float32Array),s(f.length%m==0),s(m>=3),s(M>=3&&M<=256),s(w>=1&&x<=512),s(w<=x),y=y||0,_=_||0;var v=g.BYTES_PER_ELEMENT==4?g:new Uint32Array(g);return d(t.exports.meshopt_buildMeshletsFlex,v,f,f.length/m,m*4,M,w,x,y,_)},buildMeshletsSpatial:function(g,f,m,M,w,x,y){s(g.length%3==0),s(f instanceof Float32Array),s(f.length%m==0),s(m>=3),s(M>=3&&M<=256),s(w>=1&&x<=512),s(w<=x),y=y||0;var _=g.BYTES_PER_ELEMENT==4?g:new Uint32Array(g);return d(t.exports.meshopt_buildMeshletsSpatial,_,f,f.length/m,m*4,M,w,x,y)},extractMeshlet:function(g,f){return s(f>=0&&f<g.meshletCount),h(g,f)},computeClusterBounds:function(g,f,m){s(g.length%3==0),s(g.length/3<=512),s(f instanceof Float32Array),s(f.length%m==0),s(m>=3);var M=g.BYTES_PER_ELEMENT==4?g:new Uint32Array(g);return l(M,f,f.length/m,m*4)},computeMeshletBounds:function(g,f,m){return s(f instanceof Float32Array),s(f.length%m==0),s(m>=3),u(g,f,f.length/m,m*4)},computeSphereBounds:function(g,f,m,M){return s(g instanceof Float32Array),s(g.length%f==0),s(f>=3),s(!m||m instanceof Float32Array),s(!m||m.length%M==0),s(!m||M>=1),s(!m||g.length/f==m.length/M),M=M||0,b(g,g.length/f,f*4,m,M*4)}}})();var CM=(function(){var i="b9H79Tebbbe9vx9Geueu9Geub9Gbb9Gkuuuuuuuuuuub9Gouuuuuub9Gwuuuuuu9999b9Giuuueu9Ge98e999Gvuuuuueu9Gd99ueu9Ge99e999Gd98ue98isPdilvboberrwDqklve9Weiiviebeoweuecj:Gdkr9Avo9TW9T9VV95dbH9F9F939H79T9F9J9H229F9Jt9VV7bbK9TW79O9V9Wt9F9NW9UWV9HtW9u9H9U9NW9Ut7beL9TW79O9V9Wt9F9NW9UWV9HtW9o9VV9T9H27bil79IV9RblDwebcekdorq;X9PPdbk;e8EvHuw99euv99wu8Jjjjjbc;Wb9Rgk8Kjjjjbakcxfcbc;Kbz:fjjjb8AakcualcdtalcFFFFi0Ecbyd:W:2:cjbHjjjjbbgxBdxakceBd2adci9Uhmalcd4alfhPcehsinasgzcethsazaP6mbkakcuazcdtgsazcFFFFi0Ecbyd:W:2:cjbHjjjjbbgPBdzakcdBd2aPcFeasz:fjjjbhHaDcd4hOarcd4hAavcd4hCdnalTmbazcufhrcbhvindndnaHcbaiavaC2cdtfgzydlgDaDcjjjj94SEgPcH4cbaoavaA2cdtfgsydlgXcs4aXcjjjj94SE7aP7c:F:b:DD2cbazydbgQaQcjjjj94SEgPcH4cbasydbgLcs4aLcjjjj94SE7aP7c;D;O:B8J27cbazydwgKaKcjjjj94SEgzcH4cbasydwgYcs4aYcjjjj94SE7az7c:3F;N8N27awavaO2cdtfgzydlg8AazydbgE7cFFFFrGgzcm4az7c:fjjK27arGgPcdtfgzydbgscuSmba8A::h3aE::h5aY::h8EaX::h8FaL::haaK::hhaD::hgaQ::h8JcehDinaDhzdnaiasaC2cdtfgDIdba8J9CmbaDIdlag9CmbaDIdwah9CmbaoasaA2cdtfgDIdbaa9CmbaDIdla8F9CmbaDIdwa8E9CmbawasaO2cdtfgDIdba59CmbaDIdla39BmikazcefhDaHaPazfarGgPcdtfgzydbgscu9hmbkkazavBdbavhskaxavcdtfasBdbavcefgval9hmbkkcbhPaHcbyd:0:2:cjbH:bjjjbbakceBd2ak9cb83ibakaeadaxalakcxfz:cjjjbcuamcltadcFFFFd0Ecbyd:W:2:cjbHjjjjbbh8Kakcxfakyd2gKcdtfa8KBdbakaKcefgYBd2dnadci6mbaehsa8KhzamhvindndnaeTmbascwfydbhDasclfydbhHasydbhrxekaPcdfhDaPcefhHaPhrkJbbbbh8JJbbbbJbbbbJbbbbJbbbbJbbjZJbbj:;awaHaO2cdtfgXIdbawaraO2cdtfgQIdbga:tawaDaO2cdtfgLIdlaQIdlgh:tggNaXIdlah:tghaLIdbaa:tN:tgaJbbbb9EEaaJbbbb9BEg5aiaraC2cdtfgrIdwgaaiaHaC2cdtfgHIdwg39BEa5arIdlg8FaHIdlg8L9BEa5arIdbg8EaHIdbg8M9BEg5aaaiaDaC2cdtfgDIdwg8N9BEa5a8FaDIdlgy9BEa5a8EaDIdbg8P9BEg5a3a8N9BEa5a8Lay9BEa5a8Ma8P9BEh5dnaga3aa:tNaha8Naa:tN:tgaaaNaga8Ma8E:tNaha8Pa8E:tN:tg8Ea8ENaga8La8F:tNahaya8F:tN:tggagNMMghJbbbb9Bmba5ah:r:vh8Jkazcxfa5Udbazcwfaaa8JNUdbazclfaga8JNUdbaza8Ea8JNUdbascxfhsazczfhzaPcifhPavcufgvmbkkcbhzakcxfaYcdtfcuadcdtadcFFFFi0Ecbyd:W:2:cjbHjjjjbbgDBdbakaKcdfgPBd2dnadTmbaDhsinasazBdbasclfhsadazcefgz9hmbkkakcxfaPcdtfcuamcdtadcFFFF970Ecbyd:W:2:cjbHjjjjbbgvBdbakaKcifgzBd2akcxfazcdtfamcbyd:W:2:cjbHjjjjbbgYBdbakaKclfBd2dnadci6mba8KcxfhsavhPcbhzinaPazBdbaYazfcdcbasIdbg8JJbbbb9DEa8JJbbbb9EV86bbaPclfhPasczfhsamazcefgz9hmbkkdnalTmbcbhIakydlh8Rakydbh8SinaIcdthzdna8SaIcefgIcdtfydbgsa8SazfydbgzSmbasaz9RhQa8RazcdtfhLcbhRinaLaRcdtfg8Uydbgzcd4g8Vci2g8WazciGcdtgsyd:e:G:cjbfhza8Wasydj:G:cjbfhsdnaeTmbaeazcdtfydbhzaeascdtfydbhskdnaRcefgRaQ9pmbaxazcdtfydbhKaxascdtfydbhEaYa8Vfh8Aava8Vcdtfh8XaRhwinaLawcdtfgXydbgzcd4gsci2gOazciGcdtgzyd:e:G:cjbfhPaOazydj:G:cjbfhzdnaeTmbaeaPcdtfydbhPaeazcdtfydbhzkdndnaxazcdtfydbaKSmbaxaPcdtfydbaE9hmekaYasfRbbgza8ARbbgPVciSmbdnazaPGmba8VhPdna8Va8XydbgzSmba8XhHinaHavazgPcdtfgrydbgzBdbarhHaPaz9hmbkkdnasavascdtfgHydbgzSmbinaHavazgscdtfgrydbgzBdbarhHasaz9hmbkkaPasSmbaYasfgHRbbaYaPfgzRbbVciSmeavascdtfaPBdbazazRbbaHRbbV86bbkdna8UydbciGa8WfgsaDascdtfgPydbgzSmbinaPaDazgscdtfgHydbgzBdbaHhPasaz9hmbkkdnaXydbciGaOfgPaDaPcdtfgHydbgzSmbinaHaDazgPcdtfgrydbgzBdbarhHaPaz9hmbkkasaPSmbaDaPcdtfasBdbkawcefgwaQ9hmbkkaRaQ9hmbkkaIal9hmbkkdnadTmbcbhrinarhsdnaraDarcdtfgwydbgzSmbawhPinaPaDazgscdtfgHydbgzBdbaHhPasaz9hmbkkawasBdbarcefgrad9hmbkcbh8Vabcbadcltz:fjjjbhQdnadci6mbaqceGhKaDhLaeh8Acbh8Windna8Ka8WcltfgPIdxJbbbb9Bmbaea8Wci2gEcdtfhXcbhsa8VhwinaQaLasfydbcltfhzdndnaeTmba8AasfydbhHaXasc:e:G:cjbfydbcdtfydbhOaXascj:G:cjbfydbcdtfydbhxxekasc:e:G:cjbfydbaEfhOascj:G:cjbfydbaEfhxawhHkazaPIdbghaoaHaA2cdtfgrIdbg8JaPIdwg8EarIdwggNaha8JNaPIdlg5arIdlghNMMgaN:tg8FJbbbbJbbjZa8EagaaN:tg8Ea8ENa8Fa8FNa5ahaaN:tgaaaNMMg8F:r:va8FJbbbb9BEJ;As6nJbbjZaiaxaC2cdtfgrIdwaiaHaC2cdtfgHIdwg3:tg8Faga8FagNarIdbaHIdbg8L:tg8Ma8JNaharIdlaHIdlg8N:tgyNMMg8FN:tg5aiaOaC2cdtfgHIdwa3:tg3aga3agNaHIdba8L:tg8Pa8JNahaHIdla8N:tg8NNMMg3N:tggNa8Ma8Ja8FN:tg8La8Pa8Ja3N:tg8JNayaha8FN:tg8Fa8Naha3N:tghNMMJbbbbJbbjZa5a5Na8La8LNa8Fa8FNMMagagNa8Ja8JNahahNMMNg8J:rgg:va8JJbbbb9BENgh:lg8Ja8JJbbjZ9EEg8Ja8JJ7;A9s89NJ:L9t9s::MNJ;ob;jZMJbbjZa8J:t:rNg8J:ta8JahJbbbb9DENg8Jaga8JNaKEg8JNazIdbMUdbazaaa8JNazIdlMUdlaza8Ea8JNazIdwMUdwawcefhwasclfgscx9hmbkkaLcxfhLa8Acxfh8Aa8Vcifh8Va8Wcefg8Wam9hmbkcbhrinarhsdnaravarcdtfgPydbgzSmbinaPavazgscdtfgHydbgzBdbaHhPasaz9hmbkkaQarc8W2fgzc3fJbbjZJbbj:;aYasfRbbceGEg8JUdbazc8Sfa8JUdbaza8JUdxarcefgram9hmbkkaqcdGhvcbhsaDhPaQhzindnasaPydb9hmbdndnazcwfgHIdbg8Ja8JNazIdbggagNazclfgrIdbghahNMMgaJbbbb9BmbaHa8JJbbjZaa:r:vgaNUdbarahaaNUdbazagaaNg8JUdbxekaHa8JJbbbbNUdbarahJbbbbNUdbazagJbbbbNg8JUdba8JJbbjZavEh8Jkaza8JUdbkaPclfhPazczfhzadascefgs9hmbkcbhzaQhsindnazaDydbgPSmbasaQaPcltfgPydwBdwasaP8Pdb83dbkaDclfhDasczfhsadazcefgz9hmbkkdnakyd2gsTmbascdtakcxffc98fhzinazydbcbyd:0:2:cjbH:bjjjbbazc98fhzascufgsmbkkakc;Wbf8Kjjjjbk;:levucualcefgocdtaocFFFFi0Ecbyd:W:2:cjbHjjjjbbhoavavyd9GgrcdtfaoBdbavarcefBd9GabaoBdbcuadcdtadcFFFFi0Ecbyd:W:2:cjbHjjjjbbhoavavyd9GgrcdtfaoBdbavarcefBd9GabaoBdlabydbclfcbalcdtz:fjjjbhoadci9UhwdnadTmbdnaeTmbaehvadhrinaoaiavydbcdtfydbcdtfgDaDydbcefBdbavclfhvarcufgrmbxdkkadhraihvinaoavydbcdtfgDaDydbcefBdbavclfhvarcufgrmbkkdnalTmbcbhraohvinavydbhDavarBdbavclfhvaDarfhralcufglmbkkdnadci6mbabydlhrcbhlcdhvindndnaeTmbaiaealfgqydbcdtfhDaiaqcwfydbcdtfhdaiaqclfydbcdtfhqxekaialfgDcwfhdaDclfhqkadydbhdaqydbhqaoaDydbcdtfgDaDydbgDcefBdbaraDcdtfavc9:fBdbaoaqcdtfgDaDydbgDcefBdbaraDcdtfavcufBdbaoadcdtfgDaDydbgDcefBdbaraDcdtfavBdbalcxfhlavclfhvawcufgwmbkkabydbcbBdbk:SEvxui99duv99xu8Jjjjjbc;Wb9Rgw8Kjjjjbawcxfcbc;Kbz:fjjjb8AawcualcdtalcFFFFi0Ecbyd:W:2:cjbHjjjjbbgDBdxawceBd2adci9Uhqalcd4alfhkaoz:mjjjbhocehxinaxgmcethxamak6mbkawcuamcdtgxamcFFFFi0Ecbyd:W:2:cjbHjjjjbbgkBdzawcdBd2akcFeaxz:fjjjbhPavcd4hsdnalTmbamcufhzcbhHindndnaPcbaiaHas2cdtfgmydlgvavcjjjj94SEgxcH4ax7c:F:b:DD2cbamydbgOaOcjjjj94SEgxcH4ax7c;D;O:B8J27cbamydwgAaAcjjjj94SEgmcH4am7c:3F;N8N27azGgkcdtfgmydbgxcuSmbaA::hCav::hXaO::hQcehvinavhmdnaiaxas2cdtfgvIdbaQ9CmbavIdlaX9CmbavIdwaC9BmikamcefhvaPakamfazGgkcdtfgmydbgxcu9hmbkkamaHBdbaHhxkaDaHcdtfaxBdbaHcefgHal9hmbkkcbhkaPcbyd:0:2:cjbH:bjjjbbawceBd2aw9cb83ibawaeadaDalawcxfz:cjjjbcuaqcltadcFFFFd0Ecbyd:W:2:cjbHjjjjbbhLawcxfawyd2gKcdtfaLBdbawaKcefgOBd2dnadci6mbaehxaLhmaqhHindndnaeTmbaxcwfydbhzaxclfydbhvaxydbhPxekakcdfhzakcefhvakhPkJbbbbhQdnaiavas2cdtfgvIdbaiaPas2cdtfgPIdbgX:tgYaiazas2cdtfgzIdlaPIdlgC:tg8ANavIdlaC:tgCazIdbaX:tgEN:tgXaXNaCazIdwaPIdwg3:tg5NavIdwa3:tg3a8AN:tgCaCNa3aENaYa5N:tgYaYNMMg8AJbbbb9BmbJbbjZa8A:r:vhQkamcxfa8AJbbbb9CBdbamcwfaXaQNUdbamclfaYaQNUdbamaCaQNUdbaxcxfhxamczfhmakcifhkaHcufgHmbkkcbhmawcxfaOcdtfcuadcdtg8EadcFFFFi0Ecbyd:W:2:cjbHjjjjbbgvBdbawaKcdfg8FBd2dnadTmbavhxinaxamBdbaxclfhxadamcefgm9hmbkkdnalTmbcbhaawydlhhawydbhginaacdthmdnagaacefgacdtfydbgxagamfydbgmSmbaxam9RhAahamcdtfh8Jcbh8Kina8Ja8Kcdtfg8Lydbgmcd4gkci2g8MamciGcdtgxyd:e:G:cjbfhma8Maxydj:G:cjbfhxdnaeTmbaeamcdtfydbhmaeaxcdtfydbhxkdna8Kcefg8KaA9pmbaLakcltfhOaDamcdtfydbh8NaDaxcdtfydbhya8KhHina8JaHcdtfg8Pydbgmcd4gkci2gzamciGgPcdtgmyd:e:G:cjbfhxazamydj:G:cjbfhmdnaeTmbaeaxcdtfydbhxaeamcdtfydbhmkdndnaDamcdtfydba8NSmbaDaxcdtfydbay9hmekaOIdwaLakcltfgmIdwNaOIdbamIdbNaOIdlamIdlNMMao9ETmbaOydxamydx9hmbdna8LydbciGa8MfgxavaxcdtfgkydbgmSmbinakavamgxcdtfgPydbgmBdbaPhkaxam9hmbka8PydbciGhPkdnaPazfgkavakcdtfgPydbgmSmbinaPavamgkcdtfgzydbgmBdbazhPakam9hmbkkaxakSmbavakcdtfaxBdbkaHcefgHaA9hmbkka8KaA9hmbkkaaal9hmbkkdndndnadTmbcbhzinazhxdnazavazcdtfgHydbgmSmbaHhkinakavamgxcdtfgPydbgmBdbaPhkaxam9hmbkkaHaxBdbazcefgzad9hmbkcbh8Mabcbadcx2z:fjjjbh8Padcd9nmeavhAaeh8NcbhyinaLaycltfhkaeayci2g8JcdtfhDcbhxa8MhHina8PaAaxfydbcx2fhmdndnaeTmba8NaxfydbhzaDaxc:e:G:cjbfydbcdtfydbhOaDaxcj:G:cjbfydbcdtfydbhPxekaxc:e:G:cjbfydba8JfhOaxcj:G:cjbfydba8JfhPaHhzkamakIdbaiaPas2cdtfgPIdwaiazas2cdtfgzIdwgC:tgoaoNaPIdbazIdbgY:tgQaQNaPIdlazIdlg8A:tgXaXNMMaiaOas2cdtfgPIdwaC:tgCaCNaPIdbaY:tgYaYNaPIdla8A:tg8Aa8ANMMNgE:rg3J;As6nJbbjZaoaCNaQaYNaXa8ANMMJbbbbJbbjZa3:vaEJbbbb9BENgQ:lgoaoJbbjZ9EEgoaoJ7;A9s89NJ:L9t9s::MNJ;ob;jZMJbbjZao:t:rNgo:taoaQJbbbb9DENgoNamIdbMUdbamakIdlaoNamIdlMUdlamakIdwaoNamIdwMUdwaHcefhHaxclfgxcx9hmbkaAcxfhAa8Ncxfh8Na8Mcifh8MaycefgyaqSmdxbkkabcbadcx2z:fjjjb8Axekcbhxavhka8Phmindnaxakydb9hmbJbbbbhodnamcwfgPIdbgQaQNamIdbgXaXNamclfgzIdbgCaCNMMgYJbbbb9BmbJbbjZaY:r:vhokaPaQaoNUdbazaCaoNUdbamaXaoNUdbkakclfhkamcxfhmadaxcefgx9hmbkkdnarJbbbb9ETmbawcxfa8Fcdtfcuadcltg8Pa8EcFFFFi0Ecbyd:W:2:cjbHjjjjbbg8JBdbdndnar:ngo:lJbbb9p9DTmbao:Ohmxekcjjjj94hmkaKcifh8Famce9imbamcqamcq9iEh8Nadci6hLcbhAina8Jcba8Pz:fjjjbhPdnaLmbcbhDavhOinavaDcx2fhecbhxinabaOaxfydbgzcx2fgmIdwhoabaeaxcj:G:cjbfydbcdtfydbgHcx2fgkIdwhQamIdbhXakIdbhCamIdlhYakIdlh8AaPazcltfgmamIdxJbbjZMUdxamamIdbaCaX:taoaQNaXaCNaYa8ANMMgXaXNJbbbbaXJbbbb9EEgXNgCMUdbamamIdla8AaY:taXNgYMUdlamaQao:taXNgoamIdwMUdwaPaHcltfgmamIdxJbbjZMUdxamamIdbaC:tUdbamamIdlaY:tUdlamamIdwao:tUdwaxclfgxcx9hmbkaOcxfhOaDcefgDaq9hmbkkdnadTmbaraA:Z:tgoJbbjZaoJbbjZ9DEJbbbZNh8AcbhxavhkabhzaPhmindnaxakydb9hmbamcxfIdbgQJbbbb9ETmbJbbbbhodnamcwfIdba8AaQ:vgQNazcwfgPIdbMgXaXNamIdbaQNazIdbMgCaCNamclfIdbaQNazclfgHIdbMgQaQNMMgYJbbbb9BmbJbbjZaY:r:vhokaPaXaoNUdbaHaQaoNUdbazaCaoNUdbkakclfhkazcxfhzamczfhmadaxcefgx9hmbkkaAcefgAa8N9hmbkkdnadTmbcbhmabhxindnamavydbgkSmbaxabakcx2fgkydwBdwaxak8Pdb83dbkavclfhvaxcxfhxadamcefgm9hmbkkdna8FTmba8Fcdtawcxffc98fhminamydbcbyd:0:2:cjbH:bjjjbbamc98fhma8Fcufg8Fmbkkawc;Wbf8Kjjjjbk9teiucbcbyd:4:2:cjbgeabcifc98GfgbBd:4:2:cjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaik;aeedudndnabciGTmbabhixekaecFeGc:b:c:ew2hldndnadcz9pmbabhixekabhiinaialBdbaicxfalBdbaicwfalBdbaiclfalBdbaiczfhiadc9Wfgdcs0mbkkadcl6mbinaialBdbaiclfhiadc98fgdci0mbkkdnadTmbinaiae86bbaicefhiadcufgdmbkkabk9teiucbcbyd:4:2:cjbgeabcrfc94GfgbBd:4:2:cjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaikTeeucbabcbyd:4:2:cjbge9Rcifc98GaefgbBd:4:2:cjbdnabZbcztge9nmbabae9RcFFifcz4nb8Akk9pee98abab:Igbabab:Ige:Iab9e9P9q;U;G9c:t;58::I9e8N8Es;O:h;a9w:;:G:Iae9e9c86v;H9t9v:LZ:Iab9e:b9ExpFF;F:;:I9ebbbbbb;WZ:G:G:G:2k0ed98ababab:Ige:Igdaeae:I:Iae9e:NS87:m:h;n;g8::I9et;N;k;I;5bI:;:G:Iadae9e:Y;79U:jzH:bZ:I9e93:S;l9u9v9v;f:;:G:Iab:G:G:2k:K8Flqud98zul988Jjjjjbc:Wl9Rgv8Kjjjjbcbhoadc99fcK9Tgrcbarcb9kEgwc9O2adfhDdnalcdtc:q:G:cjbfydbgqaicufgkfgdcb9imbawak9RhxdnadTmbaqaifgdceGhmawcdtaicdt9Rc:O:G:cjbfhradc9:GhPavc;adfhdcbhoin9ebbbbbbbbhs9ebbbbbbbbhzdnaxaofgHcb9imbarc98fydb:3hzkadaz85ibdnaHcu9imbarydb:3hskadcwfas85ibadczfhdarcwfhraPaocdfgo9hmbkamTmeaxaofhxkdndnaxcb9omb9ebbbbbbbbhzxekaxcdtyd:G:G:cjb:3hzkavc;adfaocitfaz85ibkaDc9OfhOcbhdaqcbaqcb9kEhmaic;:FFFrGhHaiceGhAaicitavc;adffc9WfhPinadhxdndnaice9omb9ebbbbbbbbhzxekcbhr9ebbbbbbbbhzdnakTmbaPhdabhoinaocwf8Ribad8Rib:Iao8Ribadcwf8Rib:Iaz:G:Ghzadc9WfhdaoczfhoaHarcdfgr9hmbkaATmekabarcitf8Ribavc;adfaxakfar9Rcitf8Rib:Iaz:Ghzkavaxcitfaz85ibaPcwfhPaxcefhdaxam9hmbkaic;:FFFrGhHaiceGhCc8VaD9RhXc8WaD9RhQavc;Gifc98fgLaqcdtfhKawcdtc:G:G:cjbfhwavc;adfc94fhYavc;Gifc9Wfh8Aavc9WfhEaDc9Nfh3aqhxdninavaxcitgdf8Ribhzdnaxce9imbcbhrdndnaxce9hmbaxhdxekaxceGhmaxc;:FFFrGhPaEadfhdcbhravc;Gifhoinaoaz9ebbbbbb9W8::I;8d:3gs9ebbbbbb9W;b:Iaz:G;8dBdbaoclfadcwf8Ribas:Ggz9ebbbbbb9W8::I;8d:3gs9ebbbbbb9W;b:Iaz:G;8dBdbad8Ribas:Ghzaocwfhoadc9WfhdaParcdfgr9hmbkamTmeaxar9Rhdkavc;Gifarcdtfaz9ebbbbbb9W8::I;8d:3gs9ebbbbbb9W;b:Iaz:G;8dBdbavadcitfc94f8Ribas:GhzkazaOz:njjjbgz9ebbbbbb;aZ:I:C9ebbbbbba;a:Iaz:Ggzaz;8dg5:3:HhzdndndndndnaOce9ig8Embavc;Gifaxcdtfc98fgdadydbgdadaQ91gdaQt9RgoBdbaoaX91h8Fada5fh5xekaOmeavc;Gifaxcdtfc98fydbcL91h8Fka8Fce9imdxekcdh8Faz9ebbbbbb;GZ9Mmbcbh8Fxekcehodnaxce9imbcbhrcbhPdnaxceSmbaxceGhaaxc;:FFFrGhAcbhravc;GifhdcbhPinadydbhodndndndnaPTmbcFFFrhPxekaoTmecjjjwhPkadaPao9RBdbcbhPxekcehPkadclfgmydbhodndndndnaPmbcFFFrhPxekaoTmecjjjwhPkamaPao9RBdbcehPcbhoxekcbhPcehokadcwfhdaAarcdfgr9hmbkaaTmekavc;GifarcdtfgrydbhddndnaPTmbcFFFrhoxekcehoadTmecjjjwhokaraoad9RBdbcbhokdna8EmbcFFFihddndna3PdebdkcFFFehdkavc;Gifaxcdtfc98fgrarydbadGBdbka5cefh5a8Fcd9hmb9ebbbbbb;WZaz:Hhzcdh8Faombaz9ebbbbbb;WZaOz:njjjb:Hhzkdnaz9ebbbbbbbb9Imbdnaxaq9mmbaxaq9RgdciGhrcbhoaxhPdndnaqax9Rc980mbadc98Ghma8AaxcdtfhdcbhoaxhPinadydbadclfydbadcwfydbadcxfydbaoVVVVhoadc9WfhdaPc98fhPamc98fgmmbkarTmekaLaPcdtfhdinadydbaoVhoadc98fhdarcufgrmbkkaoTmbavc;Gifaxcdtfc98fhdinaxcufhxaOc9OfhOadydbhoadc98fhdaoTmbxlkkaKhdaxhPinaPcefhPadydbhoadc98fhdaoTmbkaYaiaxfcitfhminavc;adfaxaifgAcitfawaxcefgxcdtfydb:385ibdndnaice9omb9ebbbbbbbbhzxekcbhr9ebbbbbbbbhzdnakTmbamhdabhoinaocwf8Ribad8Rib:Iao8Ribadcwf8Rib:Iaz:G:Ghzadc9WfhdaoczfhoaHarcdfgr9hmbkaCTmekabarcitf8Ribavc;adfaAar9Rcitf8Rib:Iaz:Ghzkavaxcitfaz85ibamcwfhmaxaP9imbkaPhxxekkdndnazcKaD9Rz:njjjbgz9ebbbbbb9Wc9MTmbavc;Gifaxcdtfaz9ebbbbbb9W8::I;8dgd:39ebbbbbb9W;b:Iaz:G;8dBdbaxcefhxaDhOxekaz;8dhdkavc;GifaxcdtfadBdbkdnaxcb9imb9ebbbbbb;WZaOz:njjjbhzdndnaxceGTmbaxhoxekavaxcitfazavc;Gifaxcdtfydb:3:I85ibaxcufhoaz9ebbbbbb9W8::IhzkdnaxTmbaocefhraocdtavc;Giffc98fhdaocitavfc94fhoinaoaz9ebbbbbb9W8::Igsadydb:3:I85ibaocwfazadclfydb:3:I85ibadc94fhdaoc9Wfhoas9ebbbbbb9W8::Ihzarc9:fgrmbkkavaxcitfhHaxhdindndnaqaxadgi9RgAaqaA9iEgdcb9omb9ebbbbbbbbhzxekadcefgociGhrdndnadci9pmbcbhd9ebbbbbbbbhzxekcbhPcbaoc98G9Rhm9ebbbbbbbbhzcbhdinadc1:2:cjbf8RibaHadfgocKf8Rib:Iadcj:2:cjbf8Ribaoczf8Rib:Iadc;4:1:cjbf8Ribaocwf8Rib:Iadc;W:1:cjbf8Ribao8Rib:Iaz:G:G:G:GhzadcafhdamaPc98fgP9hmbkarTmecbaP9Rhdkadcithdinadc;W:1:cjbf8RibaHadf8Rib:Iaz:Ghzadcwfhdarcufgrmbkkavc:GefaAcitfaz85ibaHc94fhHaicufhdaicb9kmbkkdndndndndnalPleddblk9ebbbbbbbbhhdnaxce9imbaxhddnaxceGTmbavc:Gefaxcitfgdc94fgoao8Ribgzad8Ribgs:Ggg85ibadasazag:H:G85ibaxcufhdkaxceSmbadcdfhoadcitavc:Geffc9Wfhdinadad8Ribgsadcwfgr8RibggadczfgH8Ribg8J:Ggz:Gg8K85ibaHa8Jagaz:H:G85ibarazasa8K:H:G85ibadc9Wfhdaoc9:fgocd9kmbkaxceSmbaxcefhoaxcitavc:Geffc94fhdinadad8Ribgzadcwfgr8Ribgs:Ggg85ibarasazag:H:G85ibadc94fhdaocufgocd0mbkaxcefhoavc:Gefaxcitfhd9ebbbbbbbbhhinahad8Rib:Ghhadc94fhdaocufgocd0mbkkav8Ri:Gehza8Fmdaeaz85ibaeah85izaeav8Ri:Oe85iwxikdndnaxcb9omb9ebbbbbbbbhzxekdndnaxciGci9hmb9ebbbbbbbbhzaxhoxekaxcefciGhravc:Gefaxcitfhd9ebbbbbbbbhzaxhoinaocufhoazad8Rib:Ghzadc94fhdarcufgrmbkkaxci6mbaocefhraocitavc:Geffc9OfhdinazadcKf8Rib:Gadczf8Rib:Gadcwf8Rib:Gad8Rib:Ghzadc9Gfhdarc98fgrmbkkaeaz:Aaza8FE85ibxdkdndnaxcb9omb9ebbbbbbbbhzxekdndnaxciGci9hmb9ebbbbbbbbhzaxhoxekaxcefciGhravc:Gefaxcitfhd9ebbbbbbbbhzaxhoinaocufhoazad8Rib:Ghzadc94fhdarcufgrmbkkaxci6mbaocefhraocitavc:Geffc9OfhdinazadcKf8Rib:Gadczf8Rib:Gadcwf8Rib:Gad8Rib:Ghzadc9Gfhdarc98fgrmbkkaeaz:Aaza8FE85ibav8Ri:Geaz:Hhzcehddnaxce9imbaxciGhodnaxcufci6mbaxc;8FFFrGhHavc:Gefcafhdcbhrinazadc9Of8Rib:Gadc9Wf8Rib:Gadc94f8Rib:Gad8Rib:GhzadcafhdaHarclfgr9hmbkaoTmearcefhdkavc:Gefadcitfhdinazad8Rib:Ghzadcwfhdaocufgombkkaeaz:Aaza8FE85iwxekaeaz:A85ibaeah:A85izaeav8Ri:Oe:A85iwkavc:Wlf8Kjjjjba5crGk:ediiue98eu8Jjjjjbcz9Rgd8Kjjjjbdndnab:8gicFFFFrGglc;A:F:K;Ul0mbaeab:7gvav9e:d;i;j9T8W9F;KZ:I9ebbbbbbUJ:G9ebbbbbbU;d:Ggv9ebbb9q;7h;5:;:I:Gav9e9J9I8A9H:0z9r:::I:G85ibav;8dhlxekdnalcjjj;8r6mbaeabab:t:785ibcbhlxekadalalcL4c;Q9:fgocLt9R:::785iwadcwfadaocecbz:kjjjbhlad8Ribhvdnaicu9kmbaeav:A85ibcbal9Rhlxekaeav85ibkadczf8Kjjjjbalk;piiiue99e988Jjjjjbcz9Rge8Kjjjjbdndnab:8gdcFFFFrGgic;A:F:K;6i0mbJbbjZhlaicjjj;mi6meab:7z1jjjbhlxekdnaic;r:N;T:dl0mbdnaic;K:x;Bjl6mb9eKR9e9u;7hDn9eKR9e9u;7hD;aadcb9iEab:7:Gz1jjjb:mhlxdkab:7hvdnadcu9kmbav9eKR9e9u;7h;5Z:Gz:jjjjbhlxdk9eKR9e9u;7h;5Zav:Hz:jjjjbhlxekdnaic;v;J1:hl0mbdnaic;G;B:;:fl6mb9eKR9e9u;7hYn9eKR9e9u;7hY;aadcb9iEab:7:Gz1jjjbhlxdkdnadcu9kmb9e;sh8Zu98;zO;aab:7:Hz:jjjjbhlxdkab:79e;sh8Zu98;zO;a:Gz:jjjjbhlxekdnaicjjj;8r6mbabab:thlxekabaecwfz:ljjjbhiae8RiwhvdndndndnaiciGPlbedibkavz1jjjbhlxikav:Az:jjjjbhlxdkavz1jjjb:mhlxekavz:jjjjbhlkaeczf8Kjjjjbalk:Uebdndnaecjw9imbab9ebbbbbb;Gu:IhbdnaecFs9pmbaec:b94fhexdkab9ebbbbbb;Gu:IhbaecpLaecpL6Ec:c9Wfhexekaec:b949kmbab9ebbbbbb9Gi:Ihbdnaec:49W9nmbaec;jrfhexekab9ebbbbbb9Gi:Ihbaec;W9Oaec;W9O0EcMsfhekabaecFrf:T9c80:g:;:Ikk;mQdbcj:Gdk:WQebbbdbbbbbbbebbbibbblbbblbbbobbb:d;5:Ib9e9o9Ub;88PXb;r9x8Nb;D80;1b9I;B;ab88:z:vbc:qJb9J9r;:b:7;E:Rb:39H;fb869U8Kb;s9n9cb6o;GbD;Q8Ub3M;rb;R5;:b8P:X3b;O8::Nb;181:cb9e:78Ub:C;P:eb:08M9Wbc9:9Fb;w:r85b9t:d85b:C;085b:l9F:eby;5:9b;48F87b;EF:xbs:yvbH8V;Vbq9A:lb9T8F9Tb;p9:BbD;l8NbS9p:3b:E9MZbR;Q9Fb:68N91b;L;R;hb8997;Xb;385rbM9s:kb;79R;Qb8F:X9Fbw9D:nb8Wi9wb97;8Sb;W:R9Rba:8;pbB;0:Ab;J:P5b9E9H:rbwE;Mb:f:zWb:GC9Fb:nn9Obj;yFb8N79nboo8Xb;k9wXb;j:O7b97;I9Gb9R:m;abY;e9hb;n9N;dbD;O;Cb9z:dIb:l4;eb:M3:wb9e:V;DbY9x;rb:L8:vbvrFb8Z9:Zb;c8Y;Ob:y9p;Eb:7998Yb8M89;db8E9R;Vb:F;49Eb818F86bu;Y;kb;X:h5b98:qhbf8K98b;v9U;6b8WR93bX87Jb:1C;gb;dY:Db:T;e;cb8S9ncbxb9Db:g99Sb;JGRb:B;g:Ab8Z9Ibb:0;s98b:0:N:xb839v;vb;x8:;2b:JzKb9n4;8b9K:DIb9W;x:Rb9J98;4b96:W9xbLX;Nb;a69wb87;w;zb:N:eUb8K8J;lb;w:k93b9A9u8Jbb8F:5b;XqEbY;o;Fb:F8XFb9M8Efb:z9x9Hb:S;79hb9:u;ybgW:3b8Y;O:jb;M:;9Gb;V;e;nb2BDb9DZ;ubQ;E;xb9y87;Eb;E:BMb;sgyby:g;Ob;I9y9nb;g;k8Ybw;JQb;G99;lbL;a9qb;Z5:NbK;G9Bb8UA80b:dO9Ib:d9ieb;1:o9Bb:T:Wub8E;P;Yb9i9kJbz9N;tb:Q;D;yb:U9F9cbf9H;obqy:Kb;t:z:0bo:M;Yb9C93ub:J;c:db9H881b:k794b:V:m9Ab9V;x:9bR:M9Jb;0:;;lb:n:b;Vb8M;b9Nb9v;kTb;k;zBby:O;sb;c9H:nbO;j93bl8MCbOS:Bb;e9z;eb;i;f9eb9n:Y:rbbL;Zb;uJ:Tb8P6;Lbp;vzbb::;8b8EN;mb9W;o;UbA8:;1b;S;Xjb:Z;N;db;h;4yb:tvNb;bG8:b8UD:ZbkT;Zb1O:Cb:Ra97b8U:1:Fb9hM;cb978Y8Vbx9v9TbV:N:qb9R;N8Fb8X;l:wb95Q9kbc95;Ib;0;F:jb;ON:xb;I;M:eb:z8X:xb1;T9Rb9F9FBb:7pPb9i:A:0b9N:K2bGV9cb:n9D8Yb:FX:4b:8;LDb:n8X8Lb;3t85b8Wv3bmxeb0w9Ob8S;U9yb9h:Q:qbt;Ndb:9;w8Kb;399:Mb9U9iVb:FQ;Vb:oN:Mb:0:r;2b;r9t9rb;pq;Yba:y8Zb;109:b:Y9J9Ob;D8:9Fbn9Dib:f:jub9v9s8Pb839K;ab9T;yzb8Y9i8Yb9B9m91b9oG;ubT9u9UbkD;bbI;19PbC9M;vb8Nr:Db9Dl9qb:087;Bb;Q4;fb:h;5Lb69R99b58N:6b:w9P8Pb;g;m:Sb:TC9ub:q;Ifb1;z:jb8SV9qbl:K::b93rNb;Z8W9Wbb;88Nb;QG:Ob9M;c6b9K;G89b:x;D:db:JZ:xbJNpbm:g:mb8Xc;EbM85:Db;D9W:mbL:3;Nbw;F87bX838Rb9Cj:Gb9Aj:tbzHMbs;O;yb2j:Vb;BF0bU:qsb9zK4b9I:LXb9H;l:7b;h:j:5bzn:9b;s;Ylb6918Nb;R:2;2b;Bg:7bqC:Qb:j8M8Vb9K:d4bD878ZbPN8Ab9r86:Qb5:J;cb:V;T:Ub9C8MOb9T;c9nbR96:Cb;a9w:xbiZ:dbD;W;2b8Rn:mb9T8X:zb85:0rbxaXb;y;d9Bb;1M;eb;g:T0b9o;k:Lb:N83;nb;M:PBb:RMNb;D9c9ObY9J;Eb4:m;Vb9O:l9sb;8;B83b:U:H:Rb;FX8Xbb:U:Hbx;7;Ab9K9n9Mb;Tv:3b8PW8Wb9x9w:;b9hF86bf;5:5b91::;Zby:t;Fb:Rj8Wb9M:m;2bl;lXb;6gob;z;K5b89:Z:Kb9xE:pbB;nDb9o9c;PbA:::Kb8Z8J:1b;W:Q8Ab9pW:Ob;s;b:LbkZsb9B94;nb8J;54b97:llb:jLVb;g:M9tb9V9U;Ib;V;Rbb:B9k9yb;e;A:3b:Q9M:6b4;p;pb;rd5b:X;XRb:m:z;bb;d:T93b:g9i;Ab;39D:Gb;gj;0b:S;W8Vb;D;S:AbZ9C:8b;q;E9Tb:q;h8FbI;B:2b:J8L86bb:V:Ab:T9t:tb:29xlb8PR:0b0j9:b;Ar:Nb4:QPb979z:HbQOIb;C:3Rb;6;Lpb:j;B;:b:j::pb;K42bo:P;8b8:j9Wb:f9UXbp:hFby8:rb9H9N8ZbIK:gb9n:9;Qb:Z;N:Vb:p9T9Ub:v9N85b8X:;9Bb:e;x9ib8W;FQb;hRJb8L9H81b;j9W;ob8W;l:4b:;2pb:Kb:Ibv2;Kb9A;D:Gbh9V9hb9IO;sb:59C:eb9W9H6b9R9w;Gb:z9seb9q9v83b8E;v:3b8Z;X;ebA9U9Fb9D8W;Kb:f8U:Pb5:Y;db:H8YBbw:3:Kb;Q:X;ubQ;3hb:p9P;Kb8NF93bxijb:nnRb9p;n:Gba:L:zb:Z:I;tb8V9Dqb:0;59cbH;A;lb99::;qb:B;B;bb:RL:9b;k:I:bbwf9Cb8U9vLb8Nb9vbuC;Wb;Hr:gbCk9Kb:wc:nb:h::;Eb;ApIb9R8L:2b97:j80bv;Z;:b:5:;:Eb9Of9pb9kI:Ob9p;e9AbR;4:8b;x9A:yb;0;h:vbm9n:nba86:Mb:K9x9FbCZ:XbjU:vb;maebG;D:gb;j;E:2b:;9G;1b9nWHber9Rb:m:W:Sb:Y;a;qb9r9v9ib8E;7Pb:vV;db:Jo87b;an81bo;C97b;GT;mb9o8P;6b;w;k;ib;O;Zcb989K;Eb:B9K;yb;z::8Xb:K:x;db939y;ub9P;J;fb;W;AAb:68688bSKSb9v919Fb;s:9;1b9UM;gb:S8U9DbP9e;Tb38:9cb9H;e:hb8Pp;Pb;N;w;Zbg98;kb9V:r81bw;G;fbF;x:nb9Uf;Ib:Wp;gb:tw;bb989Dtb9R:T:Yb;n9U:Db8:V97b;gHfb;3;p:Pb8P7;Fb:1;j:6b:3b9rb;I:Ymbt:68Kb;L999Gbt;y:kbmX8Sb:bKxb9:9MNbe8PQb:F964bpp::b9wT;Vb;z9:Bb;S;zAb:l:6:5b;e:x;8b8X:O8Nb;X9U;dbN;fBb;y:O9wb:0:O:1b;p;mPbO:jRb9V9x80b8S9w:jb:z;o;Jb;wa:5b9R9E:Qb8:I:CbH9F;mbpk9kb;H;0;7b:o879Tb;I:g8Sb;P;u:eb;8:0:Pb;V;U;rb8U81;jb8V859HbUh9ebE;z;ib:b;8qb;79kfb8V3;yb9t:0:eb9o:z:mb9ug;mbI9v;Cb;a;g;wbkY:wb8A9W:4b9P:v9Kb8M9A9GbZ9s;UbuHsb;0:1Hb;8;l;1b80:8Rb80:8;Ub;O9D;mb;D9E9Gb9N:o:BbM8Z;Vb;jL:4b9H9y:Bb;H9x:8b9r:d;gb;y8:zb;DG9ibR3;Db:VK:Hbh8SSb9z;Z;xb;z96:yb:E9u;ab9p:g;6b9wo;8b;L95:Ub:jgBbU:Tgb9N:t;Cb9v;O:Qb:c8MUb;k;N:Bb9rm:Kb:z8Z:Xb:P;xPb9Pv9ibW:Y;Wbu1:Nb19m:xb;5;rBbhM:Zb97:c9kb:y;phbn:F;Cb;C9h9vb;Ht86b9N;R9cb;::D;Fb9E;u9Fb979N:Kb:6:S96b9v;2:Ib8R18Jbc:69vb9z9UwbhI:gb859h:db:j;J;Mb;L:E;ub6;7nbF9w;Pb3s;kb;f9z:kbN;68Rb;t;b;fbs;f;pb;B9A:Ub9h;f:gb:fJ9Ibh:g87b8S95Nbz9H:hbI9m97bj8S8AbJ:;Ob18M:qb9488:jb:O;e;Kb;L;B97b;e86;cb8M;0;Qb;39N:kbmM:;bW:J8Rb89:t:Xb:998kb:K9r;Cb8N;D9Jb9P;H;Db:ANYb:O8P:vb9O;oybD;T:0b9e:Fab9o:y;kb9W:c9Jb9:988Jbs:58Yb:N;1:obC9w;Nbh;Xwb:1:DIb9V9:9nb:LY9rb:1;5:Rb:c;F;wb:w;D9HbQBdb;e86:Fb:d:I:HbV;T9Tb85:n96b:c:4:Pb9R8Y9CbS8N9Bbb80;Tb;sb93b;8;09vbe9z9nb;GGjbbbbbbbbbbbbn;7h;5ZbbbbR9et8:bbbj:yS;488bbb9G9r;m9487bbbj:dE;W85bbbna8L96Ubbbjg:c;JBbbbb5;Z9P81bc:W:2dkxebbbdbbbn:Bbb",e=new Uint8Array([32,0,65,2,1,106,34,33,3,128,11,4,13,64,6,253,10,7,15,116,127,5,8,12,40,16,19,54,20,9,27,255,113,17,42,67,24,23,146,148,18,14,22,45,70,69,56,114,101,21,25,63,75,136,108,28,118,29,73,115]);if(typeof WebAssembly!="object")return{supported:!1};var t,a=WebAssembly.instantiate(n(i),{}).then(function(d){t=d.instance,t.exports.__wasm_call_ctors()});function n(d){for(var p=new Uint8Array(d.length),u=0;u<d.length;++u){var l=d.charCodeAt(u);p[u]=l>96?l-97:l>64?l-39:l+4}for(var b=0,u=0;u<d.length;++u)p[b++]=p[u]<60?e[p[u]]:(p[u]-60)*64+p[++u];return p.buffer.slice(0,b)}function s(d){if(!d)throw new Error("Assertion failed")}function r(d){return new Uint8Array(d.buffer,d.byteOffset,d.byteLength)}function o(d,p,u,l,b,g,f,m,M,w){var x=t.exports.sbrk,y=x(p*16),_=d?x(d.byteLength):0,v=x(u.byteLength),S=x(g.byteLength),R=x(m.byteLength),T=new Uint8Array(t.exports.memory.buffer);d&&T.set(r(d),_),T.set(r(u),v),T.set(r(g),S),T.set(r(m),R),t.exports.meshopt_generateTangents(y,_,p,v,l,b*4,S,f*4,R,M*4,w),T=new Uint8Array(t.exports.memory.buffer);var I=new Float32Array(T.buffer,y,p*4).slice();return x(y-x(0)),I}function c(d,p,u,l,b,g,f){var m=t.exports.sbrk,M=m(p*12),w=d?m(d.byteLength):0,x=m(u.byteLength),y=new Uint8Array(t.exports.memory.buffer);d&&y.set(r(d),w),y.set(r(u),x),t.exports.meshopt_generateNormals(M,w,p,x,l,b*4,g,f),y=new Uint8Array(t.exports.memory.buffer);var _=new Float32Array(y.buffer,M,p*3).slice();return m(M-m(0)),_}var h={Compatible:1,ZeroFallback:2};return{ready:a,supported:!0,generateTangents:function(d,p,u,l,b,g,f,m){s(d===null||d instanceof Uint32Array||d instanceof Int32Array||d instanceof Uint16Array||d instanceof Int16Array),s(d===null||d.length%3==0),s(p instanceof Float32Array),s(p.length%u==0),s(u>=3),s(l instanceof Float32Array),s(l.length%b==0),s(b>=3),s(g instanceof Float32Array),s(g.length%f==0),s(f>=2),s(p.length/u==l.length/b),s(p.length/u==g.length/f),s(d!==null||p.length/u%3==0);for(var M=0,w=0;w<(m?m.length:0);++w)s(m[w]in h),M|=h[m[w]];var x=p.length/u,y=d?d.length:x,_=d===null||d.BYTES_PER_ELEMENT==4?d:new Uint32Array(d);return o(_,y,p,x,u,l,b,g,f,M)},generateNormals:function(d,p,u,l,b){s(d===null||d instanceof Uint32Array||d instanceof Int32Array||d instanceof Uint16Array||d instanceof Int16Array),s(d===null||d.length%3==0),s(p instanceof Float32Array),s(p.length%u==0),s(u>=3),s(d!==null||p.length/u%3==0),s(l>=0&&l<=Math.PI),b=b||0;var g=p.length/u,f=d?d.length:g,m=d===null||d.BYTES_PER_ELEMENT==4?d:new Uint32Array(d);return c(m,f,p,g,u,l,b)}}})();var qn=window.__A||{},cf={},W0=async i=>new Uint8Array(await(await fetch(i)).arrayBuffer()),Xn={};async function sn(i,e,t){let a=await createImageBitmap(await(await fetch(i)).blob(),{imageOrientation:"flipY",colorSpaceConversion:"none",premultiplyAlpha:"none"}),n=new Vt(a);return n.anisotropy=8,n.generateMipmaps=!0,n.minFilter=ka,n.colorSpace=e?Ht:fa,t&&(n.wrapS=n.wrapT=fi),n.needsUpdate=!0,n}async function q0(i){await ec.ready;let e=await W0(qn["m_"+i]),t=new DataView(e.buffer).getUint32(0,!0),a=JSON.parse(new TextDecoder().decode(e.subarray(4,4+t))),n=4+t;Xn[i]=a;let s=new Uint8Array(a.v*a.st);ec.decodeVertexBuffer(s,a.v,a.st,e.subarray(n,n+a.vl)),n+=a.vl;let r=(m,M)=>{let w=new Uint8Array(m*4);ec.decodeIndexBuffer(w,m,4,e.subarray(n,n+M)),n+=M;let x=new Uint32Array(w.buffer);return new Mt(a.v<65536?new Uint16Array(x):x,1)},o=r(a.i,a.il),c=r(a.n1,a.l1),h=r(a.n2,a.l2),d=a.v,p=new Int16Array(d*4),u=new Int8Array(d*4),l=new DataView(s.buffer),b=a.col?new Uint8Array(d*4):null,g=a.col?new Float32Array(d*2):new Uint16Array(d*2);for(let m=0;m<d;m++){let M=m*a.st;p[m*4]=l.getInt16(M,!0),p[m*4+1]=l.getInt16(M+2,!0),p[m*4+2]=l.getInt16(M+4,!0),p[m*4+3]=32767;let w=l.getInt8(M+6)/127,x=l.getInt8(M+7)/127,y=1-Math.abs(w)-Math.abs(x);if(y<0){let v=(1-Math.abs(x))*(w>=0?1:-1),S=(1-Math.abs(w))*(x>=0?1:-1);w=v,x=S}let _=127/Math.hypot(w,x,y);if(u[m*4]=w*_,u[m*4+1]=x*_,u[m*4+2]=y*_,b){g[m*2]=l.getFloat32(M+8,!0),g[m*2+1]=l.getFloat32(M+12,!0);for(let v=0;v<4;v++)b[m*4+v]=s[M+16+v]}else g[m*2]=l.getUint16(M+8,!0),g[m*2+1]=l.getUint16(M+10,!0)}let f=new It;return f.setAttribute("position",new Mt(p,4,!0)),f.setAttribute("normal",new Mt(u,4,!0)),f.setAttribute("uv",new Mt(g,2,!a.col)),b&&f.setAttribute("aCol",new Mt(b,4,!0)),[o,c,h].map(m=>{let M=new It;for(let w in f.attributes)M.setAttribute(w,f.attributes[w]);return M.setIndex(m),M.boundingSphere=new za(new z,1.75),M})}var X0={bootie:{sheen:.5,sheenRoughness:.7},pennant:{sheen:.55,sheenRoughness:.6},handle:{clearcoat:.55,clearcoatRoughness:.1},slider:{clearcoat:.55,clearcoatRoughness:.1},bobber:{clearcoat:.5,clearcoatRoughness:.05},badge:{clearcoat:.35,clearcoatRoughness:.08},house:{clearcoat:.12,clearcoatRoughness:.2},umbrella:{sheen:.25,sheenRoughness:.5},acorn:{clearcoat:.18,clearcoatRoughness:.14}};function Jn(i){return cf[i]=cf[i]||(async()=>{let[e,t,a,n]=await Promise.all([q0(i),qn["c_"+i]&&sn(qn["c_"+i],!0),qn["o_"+i]&&sn(qn["o_"+i]),qn["n_"+i]&&sn(qn["n_"+i])]),s=X0[i]||{},r=e[0],o;return r.attributes.aCol?o=Gt(new Ct({color:16777215,roughness:.88,sheenColor:new Ge("#fff3e0"),...s,side:jt}),{key:"yarn",vh:"attribute vec4 aCol; varying vec4 vC; varying vec2 vY;",vb:"vC=vec4(pow(aCol.rgb,vec3(2.2)),aCol.a); vY=uv;",fh:"varying vec4 vC; varying vec2 vY; float gAO;",fc:"float pl=sin((vY.x+vY.y)*12.566); float pw=fwidth((vY.x+vY.y)*12.566); pl*=1.-smoothstep(1.2,3.,pw); gAO=vC.a; diffuseColor.rgb=vC.rgb*(.90+.13*pl)*mix(.42,1.,gAO);",fo:"outgoingLight*=mix(.55,1.,gAO);"}):o=Gt(new Ct({map:t||null,normalMap:n||null,roughnessMap:a||null,metalnessMap:a||null,aoMap:a||null,roughness:1,metalness:a?1:0,aoMapIntensity:1,sheenColor:new Ge("#ffffff"),...s,side:jt}),{key:"std"}),{g:r,gs:e,m:o,h:Xn[i]}})()}async function ks(i,e=0){let t=await Jn(i),a=new ct(t.gs[e],t.m);a.userData.lod=t.gs[2],a.scale.setScalar(t.h.R);let n=new sa;return n.add(a),n.userData.h=t.h,n.name=i,n}var tc=class{constructor(){this.p=[],this.c=[],this.loads=[],this.arms=[],this.cords=[],this.floorY=-1/0,this.floor=null,this.wind={x:0,y:0,z:0},this.asleep=!1,this.still=0,this.t=0,this.minZ=24,this.damp=.62,this.vm=1900,this.lev=0,this.rig=0,this.fv={x:0,y:0},this.x0=-1/0}part(e,t,a,n,s=0){let r={x:e,y:t,z:a,px:e,py:t,pz:a,vx:0,vy:0,vz:0,w:n>0?1/n:0,m:n,r:s,fx:0,fy:0,fz:0,drag:1};return this.p.push(r),r}link(e,t,a,n=!1){let s={a:e,b:t,len:a,one:n};return this.c.push(s),s}wake(){this.asleep=!1,this.still=0}hang(e,t,a,n,s=0){let r=this.part(t,a,n,s);r.fixed=!0;let o=this._weigh(e);return this._place(o,r,t,a,n,0),{root:r,tree:o}}_weigh(e){if(e.kids){e.kids.forEach(n=>this._weigh(n));let t=e.kids[0].W,a=e.kids[1].W;e.W=t+a+(this.rig||.42),e.bal=e.s??a/(t+a)}else e.W=e.m||1;return e}_place(e,t,a,n,s,r){let o=e.cord??60;if(e.kids){let c=e.h??12,h=e.arm,d=e.yaw||0,p=Math.cos(d),u=Math.sin(d),l=n-o,b=this.rig,g=b||.3,f=this.part(a,l,s,b?0:.12),m=h*e.bal,M=h-m,w=this.part(a-m*p,l-c,s-m*u,g*(1-e.bal)),x=this.part(a+M*p,l-c,s+M*u,g*e.bal);w.eye=x.eye=1;let y={A:w,B:x,P:f,len:h,h:c,yaw:d,s:e.bal,bal:e.bal,spec:e,kY:e.kY??1.7,cY:e.cY??.32,mA:e.kids[0].W,mB:e.kids[1].W,depth:r};y.cAB=this.link(w,x,h),b||(y.cA=this.link(w,f,Math.hypot(m,c)),y.cB=this.link(x,f,Math.hypot(M,c))),y.cord=this.cord(t,f,o,e.thick,e.color),b&&(y.cord.rig=y),this.arms.push(y),e.ref=y,this._place(e.kids[0],w,w.x,w.y,w.z,r+1),this._place(e.kids[1],x,x.x,x.y,x.z,r+1),y.ka=e.kids[0].ref.cord,y.kb=e.kids[1].ref.cord}else{let c=e.off||0,h=n-o-c,d=this.part(a,h,s,e.m||1,e.r||0);d.drag=e.drag??1;let p={p:d,spec:e,off:c,from:t,yaw:e.yaw||0,yawV:0,yaw0:e.yaw||0,ky:e.kYaw??1.6,cy:e.cYaw??.55,tx:0,tz:0,up:{x:0,y:1,z:0},taut:1,name:e.load};p.cord=this.cord(t,d,o+c,e.thick,e.color),p.cord.off=c,p.cord.load=p,this.loads.push(p),e.ref=p}}cord(e,t,a,n=1.7,s=0){let r=this.link(e,t,a,!0);return r.thick=n,r.color=s,this.cords.push(r),r}setPivot(e,t){e.s=t;let a=e.len*t,n=e.len-a;e.cA.len=Math.hypot(a,e.h),e.cB.len=Math.hypot(n,e.h)}step(e){if(this.asleep)return!1;if(this.lag=(this.lag||0)+e,this.lag<.003)return!0;e=Math.min(this.lag,1/30),this.lag=0;let t=Math.max(2,Math.round(e*600)),a=e/t,n=this.p,s=this.c,r=this.wind;this.t+=e;for(let u of n)u.qx=u.x,u.qy=u.y,u.qz=u.z;let o=Math.exp(-(this.damp+(this.mv0<18?1.5:0))*a),c=n.length,h=this.fv,d=this.vm;if(!this.rig)for(let u of this.arms)this._tors(u,0);for(let u of this.loads)if(u.goal){let l=u.p,b=420*l.m,g=34*l.m;l.fx+=(u.goal.x-l.x)*b-l.vx*g,l.fy+=(u.goal.y-l.y)*b-l.vy*g+2600*l.m,l.fz+=(u.goal.z-l.z)*b*.4-l.vz*g}for(let u=0;u<t;u++){if(this.sub&&this.sub(a,(u+1)/t),this.rig)for(let l of this.arms)this._tors(l,a);for(let l=0;l<c;l++){let b=n[l];if(!b.w){b.px=b.x,b.py=b.y,b.pz=b.z;continue}let g=b.drag*.9;b.vx+=(b.fx*b.w+(r.x-b.vx)*g*(r.on||0))*a,b.vy+=(-2600+b.fy*b.w+r.y*g)*a,b.vz+=(b.fz*b.w+(r.z-b.vz)*g*(r.on||0))*a,b.vx=h.x+(b.vx-h.x)*o,b.vy=h.y+(b.vy-h.y)*o,b.vz*=o,b.px=b.x,b.py=b.y,b.pz=b.z,b.x+=b.vx*a,b.y+=b.vy*a,b.z+=b.vz*a}for(let l=0;l<3;l++){let b=l&1;for(let g=0;g<s.length;g++){let f=s[b?s.length-1-g:g];if(f.rig){this._rig(f,f.rig);continue}let m=f.a,M=f.b,w=M.x-m.x,x=M.y-m.y,y=M.z-m.z,_=Math.sqrt(w*w+x*x+y*y)||1e-6;if(f.one&&(_<=f.len||M.kin))continue;let v=m.w+M.w;if(!v)continue;let S=(_-f.len)/_/v;m.x+=w*S*m.w,m.y+=x*S*m.w,m.z+=y*S*m.w,M.x-=w*S*M.w,M.y-=x*S*M.w,M.z-=y*S*M.w}this._touch()}for(let l=0;l<c;l++){let b=n[l];if(!b.w)continue;let g=(b.x-b.px)/a,f=(b.y-b.py)/a,m=(b.z-b.pz)/a,M=g*g+f*f+m*m;if(M>d*d){let w=d/Math.sqrt(M);g*=w,f*=w,m*=w}b.vx=g,b.vy=f,b.vz=m}}let p=0;for(let u=0;u<c;u++){let l=n[u];l.fx=l.fy=l.fz=0,l.w&&(p=Math.max(p,(Math.abs(l.x-l.qx)+Math.abs(l.y-l.qy)+Math.abs(l.z-l.qz))/e))}for(let u of this.loads)p=Math.max(p,this._pose(u,e));if(this.mv0=p,p<2.6&&!r.on){if(this.still+=e,this.still>.35){this.asleep=!0;for(let u of n)u.vx=u.vy=u.vz=0}}else this.still=0;return!0}_tors(e,t){if(e.lie>=1)return;let a=e.B.x-e.A.x,n=e.B.z-e.A.z,s=Math.hypot(a,n)||1,r=Math.cos(e.yaw),o=Math.sin(e.yaw),c=-n/s,h=a/s,d=x=>{let y=x.b;if(y.kin)return 0;let _=y.x-x.a.x,v=y.y-x.a.y,S=y.z-x.a.z;return _*_+v*v+S*S>x.len*x.len*.96?1:0},p=.15+d(e.ka)*e.mA,u=.15+d(e.kb)*e.mB,l=Math.atan2(a*o-n*r,a*r+n*o),b=e.len*e.s,g=e.len-b,f=((e.B.vx-e.A.vx)*c+(e.B.vz-e.A.vz)*h)/s,m=e.kY*e.kY*l-2*e.cY*e.kY*f,M=-m*b*p,w=m*g*u;if(t){let x=e.A,y=e.B,_=M*x.w*t,v=w*y.w*t;x.vx+=c*_,x.vz+=h*_,y.vx+=c*v,y.vz+=h*v}else e.A.fx+=c*M,e.A.fz+=h*M,e.B.fx+=c*w,e.B.fz+=h*w;if(this.lev){let x=Math.atan2(e.B.y-e.A.y,s),y=(e.B.vy-e.A.vy)/e.len,_=this.lev*this.lev*x+2*.45*this.lev*y;e.A.fy+=_*b*p,e.B.fy-=_*g*u}}_rig(e,t){let a=t.A,n=t.B,s=e.a,r=t.P,o=t.s,c=n.x-a.x,h=n.y-a.y,d=n.z-a.z,p=Math.sqrt(c*c+h*h+d*d)||1e-6;c/=p,h/=p,d/=p;let u=t.h/Math.sqrt(Math.max(1e-4,1-h*h));r.x=a.x+c*p*o-c*h*u,r.y=a.y+h*p*o+(1-h*h)*u,r.z=a.z+d*p*o-d*h*u;let l=r.x-s.x,b=r.y-s.y,g=r.z-s.z,f=Math.sqrt(l*l+b*b+g*g)||1e-6;if(f<=e.len)return;l/=f,b/=f,g/=f;let m=t.h/p*(l*c+b*h+g*d),M=1-o,w=M*b+m,x=o*b-m,y=l*l+g*g,_=s.w+a.w*(M*M*y+w*w)+n.w*(o*o*y+x*x);if(!_)return;let v=(f-e.len)/_,S=v*a.w,R=v*n.w;s.x+=l*v*s.w,s.y+=b*v*s.w,s.z+=g*v*s.w,a.x-=l*M*S,a.y-=w*S,a.z-=g*M*S,n.x-=l*o*R,n.y-=x*R,n.z-=g*o*R}_touch(){let e=this.loads,t=this.floor;for(let a=0;a<e.length;a++){let n=e[a].p;if(n.z<this.minZ+n.r*.5&&(n.z=this.minZ+n.r*.5),n.w&&n.x-n.r<this.x0&&(n.x+=(this.x0-n.x+n.r)*.06),t&&n.y-e[a].fr<t.y){n.y=t.y+e[a].fr;let s=t.mu??.5;n.x+=(n.px-n.x)*s,n.z+=(n.pz-n.z)*s}if(n.r)for(let s=a+1;s<e.length;s++){let r=e[s].p;if(!r.r)continue;let o=r.x-n.x,c=r.y-n.y,h=r.z-n.z,d=(n.r+r.r)*(this.soft??1),p=o*o+c*c+h*h;if(p>=d*d||p<1e-6)continue;let u=n.w+r.w;if(!u)continue;let l=Math.sqrt(p),b=(l-d)/l/u*.5;n.x+=o*b*n.w,n.y+=c*b*n.w,n.z+=h*b*n.w,r.x-=o*b*r.w,r.y-=c*b*r.w,r.z-=h*b*r.w}}if(t)for(let a of this.arms)for(let n of[a.A,a.B,a.P])n.w&&n.y<t.y+6&&(n.y=t.y+6)}_pose(e,t){let a=e.p,n=e.from,s=n.x-a.x,r=n.y-a.y,o=n.z-a.z,c=Math.hypot(s,r,o)||1,h=1-Math.exp(-t*26);e.taut=c/e.cord.len;let d=e.taut>.985?1:0,p=e.up,u=d?s/c:0,l=d?r/c:1,b=d?o/c:0;p.x+=(u-p.x)*h,p.y+=(l-p.y)*h,p.z+=(b-p.z)*h;let g=e.armYaw?e.armYaw():0,f=e.yaw-e.yaw0-g;return e.wrap&&(f=Math.atan2(Math.sin(f),Math.cos(f))),e.yawV+=(-f*e.ky*e.ky*4-e.yawV*e.cy*2.2+(e.tw||0))*t,e.tw=0,e.yaw+=e.yawV*t,Math.abs(e.yawV)*30}};var rn=(i,e,t,a)=>{let n=new Ia(new Float32Array(a*t),t);return n.setUsage(Es),i.setAttribute(e,n),n},ya=["#0b3b47","#FF6B1A","#F3EEE4","#B98A45","#00303C","#e9e2d6"].map(va),hf="uniform float uFl; attribute vec3 aE; attribute vec3 iA; attribute vec3 iB; attribute vec4 iP; attribute vec3 iC; varying vec4 vCd; varying vec3 vCc;",Hh="vec3 cA=iA,cB=iB; float cR=max(iP.x,1.1),cK=min(5.*cR/max(length(cB-cA),1.),.22),ct=aE.x<-.5?cK*aE.y:aE.x>.5?1.-cK*aE.y:mix(cK,1.-cK,position.y); vec3 cc=mix(cA,cB,ct); cc.y-=iP.y*4.*ct*(1.-ct); vec3 td=normalize(cB-cA+vec3(1e-5)); td.y-=iP.y*4.*(1.-2.*ct)/max(length(cB-cA),1.); if(cc.y<uFl+iP.x){ cc.y=uFl+iP.x; td.y=0.; td.x+=1e-4; } td=normalize(td); vec3 s1=normalize(cross(td,vec3(.02,.05,1.))); vec3 s2=cross(s1,td);",ac=class{constructor(e=80){let t=[[-1,0,1],[-1,.1,1.75],[-1,.82,1.75],[-1,1,1]],a=[...t,...Array.from({length:19},(b,g)=>[0,0,1,(g+1)/20]),...t.slice().reverse().map(([,b,g])=>[1,b,g])],n=9,s=[],r=[],o=[],c=[];a.forEach(([b,g,f,m=b<0?0:1],M)=>{for(let w=0;w<=n;w++){let x=w/n*2*Math.PI,y=Math.sin(x),_=Math.cos(x);if(s.push(y,m,_),r.push(y,0,_),o.push(b,g,f),M&&w<n){let v=M*(n+1)+w,S=v-n-1;c.push(S,S+1,v,v,S+1,v+1)}}});let h=new _i;h.setIndex(c),h.setAttribute("position",new at(s,3)),h.setAttribute("normal",new at(r,3)),h.setAttribute("aE",new at(o,3)),this.a=rn(h,"iA",3,e),this.b=rn(h,"iB",3,e),this.p=rn(h,"iP",4,e),this.c=rn(h,"iC",3,e),this.g=h,this.n=0,this.max=e;let d=Hh+"transformed=cc+(s1*position.x+s2*position.z)*(aE.z>1.?mix(cR*aE.z,iP.x,iP.w):iP.x); vCd=vec4(ct*length(cB-cA),atan(position.z,position.x),iP.x,iP.z); vCc=iC;",p=Hh+"objectNormal=normalize(s1*position.x+s2*position.z);";this.fl={value:-1e5};let u=Gt(new Ct({color:16777215,roughness:.78,clearcoat:.001}),{key:"cord",uniforms:{uFl:this.fl},vh:hf,vb:d.replace(Hh,""),vn:p,fh:"varying vec4 vCd; varying vec3 vCc;",fc:"float ph=vCd.x*1.55/max(vCd.z,.6), tw=sin(ph+vCd.y*2.)*(1.-smoothstep(.9,2.4,fwidth(ph))); diffuseColor.rgb=vCc*(.88+.18*tw);"});this.mesh=new ct(h,u),this.mesh.frustumCulled=!1;let l=Wn({vh:hf,vb:d,vn:"",uniforms:{uFl:this.fl}});this.mesh.userData.depthMat=l.depthMat,this.mesh.userData.maskMat=l.maskMat}begin(){this.n=0}add(e,t,a,n,s,r,o,c=1.2,h=ya[0],d=0){let p=this.n++;if(p>=this.max)return;this.a.setXYZ(p,e,t,a),this.b.setXYZ(p,n,s,r);let u=Math.hypot(e-n,t-s,a-r),l=o>u*1.004?Math.min(Math.sqrt(.375*u*(o-u))||0,u*.22+10):0;this.p.setXYZW(p,c,l,0,d),this.c.setXYZ(p,h.x,h.y,h.z)}end(){this.g.instanceCount=Math.min(this.n,this.max);for(let e of[this.a,this.b,this.p,this.c,this.u].filter(Boolean))e.needsUpdate=!0}},lf=`attribute vec4 aR; attribute vec3 iA; attribute vec3 iB; attribute vec4 iP; attribute vec3 iC; attribute vec3 iU; varying vec3 vCc;
vec3 rodAt(float u,out vec3 t){ vec3 d=iB-iA; float L=length(d); vec3 dx=d/L; vec3 up=normalize(iU-dx*dot(iU,dx)); float s=iP.y,h=iP.x; float k=u<s?(1.-u/max(s,.02)):((u-s)/max(1.-s,.02)); float arch=iP.w; float y=h*(1.-k*k)*arch; float dy=(u<s?2.*k/max(s,.02):-2.*k/max(1.-s,.02))*h*arch/L; t=normalize(dx+up*dy); return iA+d*u+up*y; }`,df="vec3 rt; vec3 rc; { float L=length(iB-iA); float sl=2.*iP.x*iP.w/(max(aR.x<.5?iP.y:1.-iP.y,.02)*L); float u=aR.x+aR.y/(L*sqrt(1.+sl*sl)); rc=rodAt(clamp(u,0.,1.),rt); } vec3 rs=normalize(cross(rt,iU+vec3(0.,0.,1e-4))); vec3 ru=cross(rs,rt); objectNormal=normalize(rt*normal.x+ru*normal.y+rs*normal.z);",ff="float ex=aR.z; transformed=rc+rt*ex+(ru*position.y+rs*position.z)*mix(1.,iP.z,aR.w); vCc=iC;",nc=class{constructor(e=24,t){let a=[],n=[],s=[],r=[];for(let u=0;u<=72;u++){let l=u/72,b=.74+.26*Math.pow(Math.sin(Math.PI*Math.min(1,Math.max(0,l))),.5);for(let g=0;g<=14;g++){let f=g/14*2*Math.PI;a.push(0,Math.cos(f)*b,Math.sin(f)*b),n.push(0,Math.cos(f),Math.sin(f)),s.push(l,(1-2*l)*5.6,0,1)}}for(let u=0;u<72;u++)for(let l=0;l<14;l++){let b=u*15+l,g=b+14+1;r.push(b,b+1,g,g,b+1,g+1)}for(let u of[0,1]){let l=new Ba(4.6,1.75,12,28),b=a.length/3,g=u?1:-1;for(let f=0;f<l.attributes.position.count;f++)a.push(0,l.attributes.position.getY(f),l.attributes.position.getZ(f)),n.push(l.attributes.normal.getX(f),l.attributes.normal.getY(f),l.attributes.normal.getZ(f)),s.push(u,0,l.attributes.position.getX(f),0);for(let f of l.index.array)r.push(f+b)}let h=new _i;h.setAttribute("position",new at(a,3)),h.setAttribute("normal",new at(n,3)),h.setAttribute("aR",new at(s,4)),h.setIndex(r),this.a=rn(h,"iA",3,e),this.b=rn(h,"iB",3,e),this.p=rn(h,"iP",4,e),this.c=rn(h,"iC",3,e),this.u=rn(h,"iU",3,e),this.g=h,this.max=e,this.n=0,this.color=t||ya[0];let d=Gt(new Ct({color:16777215,roughness:.42,metalness:0,clearcoat:.7,clearcoatRoughness:.16}),{key:"arm",vh:lf,vn:df,vb:ff,fh:"varying vec3 vCc;",fc:"diffuseColor.rgb=vCc;"});this.mesh=new ct(h,d),this.mesh.frustumCulled=!1;let p=Wn({vh:lf,vn:df,vb:ff});this.mesh.userData.depthMat=p.depthMat,this.mesh.userData.maskMat=p.maskMat}begin(){this.n=0}add(e,t,a,n,s=2.6,r=this.color,o=1,c=null){let h=this.n++;if(!(h>=this.max)){if(c){let d=t.x-e.x,p=t.y-e.y,u=t.z-e.z,l=c.x-e.x-d*n,b=c.y-e.y-p*n,g=c.z-e.z-u*n,f=(l*d+b*p+g*u)/(d*d+p*p+u*u||1);this.u.setXYZ(h,l,b,g),a=Math.min(a*1.6,Math.max(a*.7,Math.hypot(l-d*f,b-p*f,g-u*f)))}else this.u.setXYZ(h,0,1,0);this.a.setXYZ(h,e.x,e.y,e.z),this.b.setXYZ(h,t.x,t.y,t.z),this.p.setXYZW(h,a,n,s,o),this.c.setXYZ(h,r.x,r.y,r.z)}}end(){this.g.instanceCount=Math.min(this.n,this.max);for(let e of[this.a,this.b,this.p,this.c,this.u].filter(Boolean))e.needsUpdate=!0}};function Vh(i,e,t={}){let a=new yi,n=t.r??8,s=t.clip||0,r=-i/2,o=-e/2;a.moveTo(r+n,o),a.lineTo(r+i-n,o),a.quadraticCurveTo(r+i,o,r+i,o+n),s?(a.lineTo(r+i,o+e-s),a.lineTo(r+i-s,o+e),a.lineTo(r+s,o+e),a.lineTo(r,o+e-s)):(a.lineTo(r+i,o+e-n),a.quadraticCurveTo(r+i,o+e,r+i-n,o+e),a.lineTo(r+n,o+e),a.quadraticCurveTo(r,o+e,r,o+e-n)),a.lineTo(r,o+n),a.quadraticCurveTo(r,o,r+n,o);for(let g of t.holes||[]){let f=new On;f.absellipse(g[0],g[1],g[2],g[2],0,Math.PI*2,!0),a.holes.push(f)}let c=t.d??2,h=Math.min(c*.32,.8),d=new fs(a,{depth:c-2*h,bevelEnabled:!0,bevelThickness:h,bevelSize:h,bevelOffset:-h,bevelSegments:2,curveSegments:28});d.translate(0,0,-(c-2*h)/2);let p=d.attributes.position,u=d.attributes.normal,l=new Float32Array(p.count*2);if(t.curl)for(let g=0;g<p.count;g++)p.setZ(g,p.getZ(g)+t.curl*((p.getY(g)/e*2)**2-.3));for(let g=0;g<p.count;g++){let f=p.getX(g)/i+.5;l[g*2]=u.getZ(g)<-.5?1-f:f,l[g*2+1]=p.getY(g)/e+.5}d.setAttribute("uv",new Mt(l,2));let b=new Float32Array(p.count);for(let g=0;g<p.count;g++)b[g]=u.getZ(g)>.5?1:u.getZ(g)<-.5?-1:0;return d.setAttribute("aSide",new Mt(b,1)),d}var Ps=(i,e,t=0,a=0,n=0)=>{let s=new Ba(i,e,14,48);return s.translate(t,a,n),s},J0="vec3 fb=texture(uPl,vUv0*vec2(1.7,2.3)+vI0*.37).rgb,fb2=texture(uPl,vUv0.yx*7.1+vI0*.71).rgb; float fh=(fb.z-.5)*.10+(fb2.z-.5)*.16;";function ic(i={}){let e=i.atlas;return Gt(new Ct({color:i.color||16777215,roughness:i.rough??.82,metalness:0,clearcoat:.001,specularIntensity:.35}),{key:"stock"+(e?"a":"")+(i.map?"m":"")+(i.key||""),env:1.3,uniforms:{uAt:{value:i.map||null},uAn:{value:e||new oe(1,1)},uBk:{value:new Ge(i.back||i.color||"#fff")}},vh:`attribute float aSide; ${e?"attribute vec2 aCell; attribute vec3 aTint;":""} varying vec2 vUv0; varying float vSd; varying vec2 vCe; varying float vI0; varying vec3 vTi;`,vb:`vUv0=uv; vSd=aSide; vCe=${e?"aCell":"vec2(0.)"}; vTi=${e?"aTint":"vec3(1.)"}; vI0=${e?"aCell.x*3.1+aCell.y":"0."};`,fh:"uniform sampler2D uAt; uniform vec2 uAn; uniform vec3 uBk; varying vec2 vUv0; varying float vSd; varying vec2 vCe; varying float vI0; varying vec3 vTi;",fc:J0+`diffuseColor.rgb*=vTi; ${i.map?`{ vec2 a=(vCe+vec2(vUv0.x,1.-vUv0.y))/uAn; a.y=1.-a.y; vec4 tx=texture(uAt,a); if(vSd>.4) diffuseColor.rgb=mix(diffuseColor.rgb,tx.rgb,tx.a); ${i.backMap||""} }`:""} if(vSd<-.4&&${i.useBack?"true":"false"}) diffuseColor.rgb=uBk; diffuseColor.rgb*=1.+fh; if(abs(vSd)<.4) diffuseColor.rgb*=.90;`,fr:"roughnessFactor=clamp(roughnessFactor+fh*.8,0.,1.);"})}var on=(i,e=.24,t="")=>Gt(new Ct({color:i,roughness:e,metalness:1}),{key:"metal"}),uf=()=>Gt(new Ct({color:"#e6b06a",roughness:.24,metalness:1}),{key:"peg",vh:"varying vec3 vL;",vb:"vL=position;",fh:"varying vec3 vL;",fc:"float bz=texture(uPl,vec2(vL.z*.021,.37)).z*.6+texture(uPl,vec2(vL.z*.13,.11)).z*.4; float an=atan(vL.y,vL.x)/6.2832; float ft=smoothstep(3.,64.,vL.z); diffuseColor.rgb*=(.80+.34*bz)*mix(.40,1.,length(vL.xy)>10.?1.:ft);",fr:"roughnessFactor=clamp(roughnessFactor+(bz-.5)*.36,.08,1.);",fo:"outgoingLight*=mix(.55,1.,length(vL.xy)>10.?1.:ft);"}),bf=(i=150)=>{let e=[[0,0],[17,0],[17.6,1],[17,2.8],[12.5,4.6],[9,6.4],[7.2,9.5],[6.4,15],[6,i-16],[6.6,i-9],[6.6,i-7],[4.9,i-4.5],[4.4,i],[4.9,i+4.5],[6.8,i+7],[9.8,i+8.6],[12,i+12],[12.6,i+15.5],[11.8,i+19],[9,i+22],[4.6,i+23.6],[0,i+24]],t=[];for(let n=0;n<e.length-1;n++)for(let s=0;s<4;s++)t.push(new oe(e[n][0]+(e[n+1][0]-e[n][0])*s/4,e[n][1]+(e[n+1][1]-e[n][1])*s/4));t.push(new oe(...e.at(-1)));let a=new us(t,56);return a.rotateX(Math.PI/2),a};function Wh(i,e,t,a,n){let s=document.createElement("canvas");s.width=i*t,s.height=e*a;let r=s.getContext("2d");for(let c=0;c<t*a;c++)r.save(),r.translate(c%t*i,(c/t|0)*e),r.beginPath(),r.rect(0,0,i,e),r.clip(),n(r,c,i,e),r.restore();let o=new Un(s);return o.colorSpace=Ht,o.anisotropy=8,o.generateMipmaps=!0,o.minFilter=ka,o}var ua=(i,e,t)=>{let a=new ts(i,e,t);return a.frustumCulled=!1,a.instanceMatrix.setUsage(Es),a},Ns=(i,e,t,a)=>{i.setAttribute(e,new Ia(new Float32Array(t),a))};var pf,qh=new z(0,1,0),cn=new z,mf=new zt,Fs=new zt,qe=(i,e=0,t=1)=>Math.min(t,Math.max(e,i)),Lt=(i,e,t)=>i+(e-i)*t,aa=(i,e,t)=>{let a=qe((t-i)/(e-i));return a*a*(3-2*a)},ea=class{constructor(e,t,a={}){this.c=e,this.el=t,this.g=new sa,this.g.visible=!1,e.st.scene.add(this.g),this.w=new tc,this.top=0,this.h=800,this.p=0,this.objs=new Map,this.awake=0,a.cords!==0&&(this.cords=new ac(a.cords||60),this.g.add(this.cords.mesh),e.st.cast(this.cords.mesh)),a.arms!==0&&(this.arms=new nc(a.arms||16,a.armCol),this.g.add(this.arms.mesh),e.st.cast(this.arms.mesh)),this.cc=a.cordCol||ya[0],this.cr=a.cordR||1.25,this.ar=a.armR||2.7}async init(){}add(e,t=!0){return this.g.add(e),t&&this.c.st.cast(e),e}async load(e){let t=await ks(e.spec.load,this.lv||0),a=e.spec.s||1;return t.scale.setScalar(a),this.objs.set(e,t),this.add(t),t}async loads(){await Promise.all(this.w.loads.filter(e=>e.spec.load&&!e.spec.own).map(e=>this.load(e)))}pin(e,t,a){let n=new ct(bf(a),pf=pf||uf());return n.position.set(e,t,0),this.add(n),n}static off(e,t){return(e.top||0)*t}place(e,t){t.position.set(e.p.x,e.p.y,e.p.z),mf.setFromUnitVectors(qh,cn.set(e.up.x,e.up.y,e.up.z).normalize()),Fs.setFromAxisAngle(qh,e.yaw),t.quaternion.copy(mf).multiply(Fs),e.lie>0&&t.quaternion.slerp(e.restQ,e.lie)}sync(){let e=this.w;if(this.cords){this.cords.begin();for(let t of e.cords){if(t.hide)continue;let a=t.b.x,n=t.b.y,s=t.b.z,r=t.len;if(t.off){let d=t.load;if(d){let p=this.objs.get(d);p?Fs.copy(p.quaternion):Fs.setFromUnitVectors(qh,cn.set(d.up.x,d.up.y,d.up.z).normalize()),cn.set(0,t.off,0).applyQuaternion(Fs),a+=cn.x,n+=cn.y,s+=cn.z,r-=t.off}}let o=t.a.x,c=t.a.y,h=t.a.z;if(t.a.eye){let d=4.6*(e.floor?qe((c-e.floor.y-8)/24):1);c-=d,r-=d}if(t.under){let[d,p]=t.under;cn.set(0,10-p,-5).applyQuaternion(this.objs.get(d).quaternion);let u=d.p.y+cn.y,l=qe((c-u)/Math.max(1,c-n));o+=(a-o)*l,c+=(n-c)*l,h=d.p.z+cn.z,r*=1-l}this.cords.add(o,c,h,a,n,s,r,t.thick?this.cr*t.thick:this.cr,t.col||this.cc,t.plain)}this.extra&&this.extra(),this.cords.end()}if(this.arms){this.arms.begin();for(let t of e.arms)this.arms.add(t.A,t.B,t.h,t.s,t.r||this.ar,t.col||this.arms.color,t.arch??1,t.P);this.arms.end()}}pose(){for(let[e,t]of this.objs)this.place(e,t)}layout(){this.g.scale.setScalar(this.c.s),this.g.position.y=-this.top,this.H=(this.hs||this.c.H)/this.c.s,this.W=this.c.W/this.c.s}near(e){return e+this.c.H>this.top-260*this.c.s&&e<this.top+this.h+60}prog(){return this.p}step(e){return this.w.step(e)}update(e){return this.step(e)}proj(e,t,a){let n=this.c,s=n.D/(n.D-a*n.s),r=-this.top+t*n.s,o=-(n.v+n.H/2);return{x:n.W/2+e*n.s*s,y:n.H/2-(r-o)*s,k:s*n.s}}unproj(e,t,a){let n=this.c,s=n.D/(n.D-a*n.s),r=-(n.v+n.H/2);return{x:(e-n.W/2)/s/n.s,y:((n.H/2-t)/s+r+this.top)/n.s}}pick(e,t){let a=null,n=1e9;for(let s of this.w.loads){if(s.nopick)continue;let r=this.proj(s.p.x,s.p.y,s.p.z),o=(s.pr||s.p.r||40)*r.k*1.08,c=Math.hypot(r.x-e,r.y-t);c<o&&c/o-s.p.z*.002<n&&(n=c/o-s.p.z*.002,a=s)}return a}breeze(e,t,a,n){let s=!1;for(let r of this.w.loads){if(r.lie>=1)continue;let o=this.proj(r.p.x,r.p.y,r.p.z),c=(r.p.r||40)*o.k+40,h=Math.hypot(o.x-e,o.y-t);if(h<c){let d=(1-h/c)*r.p.m*9;r.p.fx+=qe(a,-900,900)*d*.1,r.p.fy+=qe(n,-900,900)*d*.04,r.tw=(r.tw||0)+qe(a,-900,900)*.01*(1-h/c),s=!0}}return s&&this.w.wake(),s}take(e,t){e.z0=e.p.z,e.hx=e.p.x,e.hy0=e.p.y;let a=this.unproj(t.x,t.y,e.p.z);e.gx=e.p.x-a.x,e.gy=e.p.y-a.y,e.goal={x:e.p.x,y:e.p.y,z:e.p.z},this.w.wake()}drag(e,t,a){let n=this.unproj(t.x,t.y,e.z0),s=n.x+e.gx*.6-e.hx,r=n.y+e.gy*.6-e.hy0,o=Math.hypot(s,r)||1,c=this.reach||180,h=c*(1-Math.exp(-o/c))/o;e.goal.x=e.hx+s*h,e.goal.y=e.hy0+r*h,e.goal.z=e.z0+30,e.tw=(e.tw||0)+qe(a,-2400,2400)*.055,this.w.wake()}release(e){e.goal=null,this.w.wake()}gust(e){let t=this.w;if(Math.abs(e)<40){t.wind.on=0;return}let a=qe(e/this.c.s,-2600,2600),n=t.t;t.wind.on=.55,t.wind.x=a*.055*Math.sin(n*2.1),t.wind.z=Math.abs(a)*.02*Math.sin(n*1.7+1),t.wind.y=a*.1;for(let s=0;s<t.loads.length;s++){let r=t.loads[s];r.tw=(r.tw||0)+a*.0011*Math.sin(s*2.4+1)}t.wake()}};var Xh={things:{umbrella:{x:88,y:65.5,z:150,q:[-.21224,-.11303,.37592,.89491]},acorn:{x:186,y:26.86,z:262,q:[-.01425,-.03656,.58575,.80954]},bobber:{x:388.5,y:30.29,z:238,q:[.09604,-.04477,-.40995,.90593]},house:{x:603,y:60.3,z:118,q:[0,-.20791,0,.97815]},taxes:{x:360,y:75.5,z:44,q:[-.22918,.003,.01274,.9733]},will:{x:264,y:37,z:84,q:[-.35015,-.00611,-.01635,.93653]},bootie:{x:514,y:52,z:226,q:[0,-.27564,0,.96126]}},arms:[{x:134,z:226,y:[7,7],a:-3,b:1},{x:14,z:280,y:[3,3],a:-5,b:1},{x:160,z:206,y:[3,3],a:2,b:-1},{x:384,z:184,y:[3,3],a:-3,b:-1},{x:248,z:262,y:[3,3],a:-8,b:1},{x:468,z:290,y:[3,3],a:9,b:1}]};var o_=new dt,Fi=(i,e,t)=>new z(i,e,t),Ut=Fi(),En=Fi(),Jh=new zt,Y0=new zt,Ls=Fi(0,1,0),Wa=(i,e=document)=>[...e.querySelectorAll(i)];var kt=(i,e,t,a,n,s={})=>({load:i,s:e,m:t,r:a,cord:n,...s});async function Di(i){if(i.kids)for(let e of i.kids)await Di(e);else i.load&&!i.own&&(await Jn(i.load),i.off=(Xn[i.load].top||0)*i.s)}var vf={value:Array.from({length:8},()=>new rt(0,0,1,0))},yf={value:Array.from({length:6},()=>new rt)},Mf={value:Array.from({length:6},()=>new rt(0,.5,0,3))},gf,_f=i=>gf=gf||(async()=>{let e=new It,t=[],a=[],n=[],s=[],r=1700,o=330,c=38,h=11,d=[];for(let x=0;x<=13;x++){let y=x/13*Math.PI/2;d.push([o-h+Math.sin(y)*h,-h+Math.cos(y)*h,Math.sin(y),Math.cos(y)])}for(let x=0;x<=13;x++){let y=x/13*Math.PI/2;d.push([o-h+Math.cos(y)*h,-c+h-Math.sin(y)*h,Math.cos(y),-Math.sin(y)])}let p=[[0,0,0,1],...d,[o-h,-c,0,-1],[0,-c,0,-1]],u=0,l=p.map((x,y)=>u+=y?Math.hypot(x[0]-p[y-1][0],x[1]-p[y-1][1]):0);for(let x of[-r,r])p.forEach((y,_)=>{t.push(x,y[1],y[0]),a.push(0,y[3],y[2]),n.push((x+850)/1700,_>d.length?1-(y[0]+4)/375:1-Math.min(l[_],373)/375)});let b=p.length;for(let x=0;x<b-1;x++)x!==d.length&&s.push(x,x+1,b+x,b+x,x+1,b+x+1);e.setAttribute("position",new at(t,3)),e.setAttribute("normal",new at(a,3)),e.setAttribute("uv",new at(n,2)),e.setIndex(s);let[g,f,m]=i.c_table?await Promise.all([sn(i.c_table,!0,!0),sn(i.n_table,!1,!0),sn(i.o_table,!1,!0)]):[null,null,null];for(let x of[g,f,m])x&&(x.wrapS=ui);let M=Gt(new Ct({color:g?16777215:"#b98d58",map:g,normalMap:f,roughnessMap:m,roughness:g?1:.55,metalness:0}),{key:"table",uniforms:{uCt:vf,uAt:yf,uAk:Mf},vh:"varying vec3 vBd;",vb:"vBd=position;",fh:`varying vec3 vBd; uniform vec4 uCt[8],uAt[6],uAk[6];
float rest(vec2 q){ float oc=1.; for(int i=0;i<8;i++){ if(uCt[i].w<.004) continue; vec2 d=(q-uCt[i].xy)/uCt[i].z; float e=dot(d,d); oc*=1.-uCt[i].w*(.62*exp(-e*1.7)+.38*exp(-e*7.)); }
  for(int i=0;i<6;i++){ if(uAk[i].z<.004) continue; vec2 a=uAt[i].xy,b=uAt[i].zw,ab=b-a; float L=length(ab); vec2 t=ab/L; float u=dot(q-a,t)/L,s=uAk[i].y; float cu=clamp(u,-.02,1.02); float k=cu<s?1.-cu/s:(cu-s)/(1.-s); float o=uAk[i].x*(1.-min(k*k,1.)); float d=length(vec2(dot(q-a,vec2(-t.y,t.x))-o,(u-cu)*L))/uAk[i].w; oc*=1.-uAk[i].z*(.60*exp(-d*d*.42)+.24*exp(-d*d*.045)); }
  return oc; }`,fo:"if(vBd.y>-6.) outgoingLight*=rest(vBd.xz);"}),w=new ga(2*r,c,150);return w.translate(0,-c/2,75),{g:e,m:M,sg:w}})(),sc=class extends ea{constructor(e,t){super(e,t,{cords:30,arms:10,cordR:.62}),this.lv=1}async init(){let e=this.w,t=this.spec={arm:330,cord:30,h:30,yaw:-.12,kids:[{arm:236,cord:66,h:24,yaw:.3,kids:[kt("umbrella",.86,2.1,78,30,{yaw:-.3}),{arm:196,cord:96,h:20,yaw:-.36,kids:[kt("acorn",1,.9,44,60),kt("taxes",.86,1.2,66,72,{yaw:-.16})]}]},{arm:250,cord:44,h:24,yaw:-.26,kids:[{arm:210,cord:84,h:20,yaw:.3,kids:[kt("will",.84,1,60,20,{yaw:.2}),{arm:150,cord:62,h:16,yaw:-.42,kids:[kt("bobber",.84,.7,34,46),kt("bootie",.98,.95,46,34,{yaw:-.35})]}]},kt("house",1.04,1.7,66,74,{yaw:-.46})]}]};await Di(t),this.rx=302;let{root:a}=e.hang(t,this.rx,-178,176);this.root=a,a.fixed=!0,e.minZ=40,e.soft=.72,e.vm=760,e.lev=4.2,e.damp=2.1,e.x0=-96,this.handle=await ks("handle",1),this.handle.scale.setScalar(.98),this.add(this.handle),this.hp={x:this.rx,y:-100,v:0,ox:0,oy:0,vx:0,vy:0,tilt:0},await this.loads(),await this.table(),this.grip={p:{x:0,y:0,z:176,r:62,m:1,fx:0,fy:0},grip:!0,pr:74},e.arms.forEach((n,s)=>{let r=Xh.arms[s],o=r.a*Math.PI/180,c=Math.cos(o),h=-Math.sin(o),d=n.len*n.s,p=n.len;n.rest={A:[r.x,r.y[0],r.z],B:[r.x+c*p,r.y[1],r.z+h*p],P:[r.x+c*d-h*n.h*r.b,Lt(r.y[0],r.y[1],n.s)+.5,r.z+h*d+c*n.h*r.b]};for(let u of[n.A,n.B,n.P])u.w0=u.w});for(let n of e.loads){let s=n.rest=Xh.things[n.name];n.q0=new zt(...s.q),n.q1=new zt().setFromAxisAngle(Ls,n.yaw0),n.restQ=n.q0.clone(),n.hy=-Xn[n.name].b[0][1]*n.spec.s,n.fr=n.hy,n.p.w0=n.p.w,n.ox=n.oz=0}this.first=!0,this.rise=0,this.go=this.c.DEV}async table(){let e=await _f(this.c.A);this.tab=new ct(e.g,e.m),this.tab.userData.lod=e.sg,this.tab.frustumCulled=!1,this.add(this.tab)}layout(){super.layout(),this.ty=-(this.H-100),this.tab&&(this.tab.position.set(0,this.ty,0),this.w.floor={y:this.ty,mu:.5},xt.uFlr.value=this.ty*this.c.s-this.top);let e=this.note=this.note||this.c.$("#hero .note");if(this.nb=e.offsetTop+e.offsetHeight,!this.root)return;this.yHi=-92;let t=this.w.arms[0].rest.P;if(this.cords.fl.value=this.ty,this.yLo=this.ty+t[1]+102,this.ySt=this.yLo+128,this.x0=t[0],this.first)this.first=!1,this.settle();else{for(let a of this.w.arms)a.lie>=1&&this.lay(a);this.w.wake()}}settle(){let e=this.w,t=()=>{for(let s of e.arms)this.lay(s);for(let s of e.loads)s.on=!0,s.t=0,s.lie=1,s.p.w=0,s.p.kin=!0,s.ox=s.oz=0,s.yaw=s.yaw0,s.yawV=0,this.sit(s,0);this.lift(0),this.hp.y=this.gy,this.hp.x=this.gx,this.hp.v=0,this.root.x=this.gx,this.root.y=this.gy-74,e.wake()},a=this.go,n=this.p;this.p=0,this.rise=0,t(),e.sub=(s,r)=>this.grab(s,r),this.cal=!0;for(let s of[...e.arms,...e.loads])s.mx=0;this.rise=1;for(let s=0;s<170;s++)this.update(1/60);this.cal=!1;for(let s of e.loads)s.ex=Math.max(0,s.mx*1.04+5-s.spec.cord),s.cord.len=s.spec.cord+s.ex+s.off;for(let s of e.arms)s.ex=s.depth?Math.max(0,s.mx*1.04+5-s.spec.cord):0,s.cord.len=s.spec.cord+s.ex;this.rise=0,this.riseT=0,this.go=a,t(),this.p=n}lay(e){e.lie=1;let t=e.rest;for(let a of["A","B","P"]){let n=e[a],s=t[a];n.w=0,n.kin=!0,n.x=n.px=s[0],n.y=n.py=this.ty+s[1],n.z=n.pz=s[2],n.vx=n.vy=n.vz=0}}at(e,t,a){let n=e.rest;return a.x=n.x+e.ox,a.y=this.ty+Lt(n.y,e.hy,t),a.z=n.z+e.oz,a}sit(e,t){let a=e.p;this.at(e,t,a),a.px=a.x,a.py=a.y,a.pz=a.z,a.vx=a.vy=a.vz=0}gap(e,t,a){this.at(e,t,En),Jh.slerpQuaternions(e.q0,e.q1,t),Ut.set(0,e.off,0).applyQuaternion(Jh).add(En);let n=e.from;return Math.hypot(n.x-Ut.x,n.y-Ut.y,n.z-Ut.z)-a}need(e){let t=e.cord.len-e.off;if(this.gap(e,0,t)<=0)return 0;let a=0,n=2;for(let s=1;s<=8;s++)if(this.gap(e,s/8,t)<=0){n=s/8,a=(s-1)/8;break}if(n>1)return 2;for(let s=0;s<7;s++){let r=(a+n)/2;this.gap(e,r,t)<=0?n=r:a=r}return n}lift(e){let t=qe(e/.84),a=t*t*(3-2*t)*.35+t*.65,n=Lt(this.yLo,this.ySt,this.rise);this.gy=Lt(n,this.yHi,a),this.gx=Lt(this.x0,this.rx,aa(0,.5,t)),this.k=a}pick(e,t){let a=this.proj(this.hp.x,this.hp.y,176);return Math.abs(a.x-e)<96*a.k&&Math.abs(a.y-t)<34*a.k?this.grip:super.pick(e,t)}take(e,t){if(!e.grip)return e.on&&this.free(e),super.take(e,t);let a=this.unproj(t.x,t.y,176);this.hold={x:a.x-this.hp.ox,y:a.y-this.hp.oy,tx:this.hp.ox,ty:this.hp.oy},this.w.wake()}drag(e,t,a){if(!e.grip)return super.drag(e,t,a);let n=this.unproj(t.x,t.y,176),s=Math.max(0,this.yHi+60-this.gy);this.hold.tx=qe(n.x-this.hold.x,-300,190),this.hold.ty=qe(n.y-this.hold.y,-120,s),this.w.wake()}release(e){if(!e.grip)return super.release(e);this.hold=null,this.w.wake()}free(e){e.on=!1,e.p.w=e.p.w0,e.p.kin=!1,e.up.x=e.up.z=0,e.up.y=1,e.yaw=e.yaw0,e.yawV=0}update(e){let t=this.w,a=this.hp,n=this.ty;this.rise<1&&this.go&&(this.riseT=(this.riseT||0)+e,this.rise=aa(0,1.5,this.riseT),t.wake()),this.lift(this.p);let s=this.hold?this.hold.tx:0,r=this.hold?this.hold.ty:0,o=this.hold?260:46,c=this.hold?26:8.5;a.vx+=((s-a.ox)*o-a.vx*c)*e,a.vy+=((r-a.oy)*o-a.vy*c)*e,a.ox+=a.vx*e,a.oy+=a.vy*e;let h=this.gy+a.oy,d=this.gx+a.ox;{let b=h-a.y,g=this.hold?5200:1500,f=this.hold?2100:900,m=this.hold?1500:640,M=Math.abs(b),w=Math.sign(b)*Math.min(m,M*9,Math.sqrt(2*(b>0?f:g)*M)*.9);a.v+=qe(w-a.v,-f*e,g*e)}let p=Math.abs(a.v)>.6||Math.abs(h-a.y)>.05||Math.abs(d-a.x)>.02||Math.abs(a.vx)+Math.abs(a.vy)>1;a.y+=a.v*e;let u=(d-a.x)/Math.max(e,.004);if(a.x=d,a.tilt+=(qe(-u*6e-4,-.3,.3)-a.tilt)*(1-Math.exp(-e*9)),p&&t.wake(),this.r0={x:this.root.x,y:this.root.y},this.r1={x:a.x,y:a.y-74},t.fv.x=qe(u,-600,600),t.fv.y=a.v,t.asleep)return this.root.x=a.x,this.root.y=a.y-74,p;for(let b of t.loads)b.on||(b.lie*=Math.exp(-e*9));let l=t.step(e);for(let b of t.loads)b.on&&(b.restQ.slerpQuaternions(b.q0,b.q1,b.t),b.lie=1);return l||p}grab(e,t){let a=this.w,n=this.ty,s=this.root,r=this.r0,o=1-aa(.03,.62,(s.y+74-this.ySt)/(this.yHi-this.ySt));s.x=Lt(r.x,this.r1.x,t),s.y=Lt(r.y,this.r1.y,t);for(let c of a.arms){let h=c.rest,d=c.cord.a,p=Math.hypot(d.x-h.P[0],d.y-n-h.P[1],d.z-h.P[2]);if(c.ex&&(c.cord.len=c.spec.cord+c.ex*o),this.cal&&(c.mx=Math.max(c.mx,p)),c.lie>=1){if(p>c.cord.len&&!(this.cal&&c.depth)){c.lie=0;for(let u of[c.A,c.B,c.P])u.w=u.w0,u.kin=!1}}else if(p<c.cord.len-2){let u=1-Math.exp(-e*7),l=0;for(let b of["A","B","P"]){let g=c[b],f=h[b],m=f[0]-g.x,M=n+f[1]-g.y,w=f[2]-g.z;g.x+=m*u,g.y+=M*u,g.z+=w*u,g.vx*=1-u,g.vy*=1-u,g.vz*=1-u,l=Math.max(l,Math.abs(m)+Math.abs(M)+Math.abs(w))}l<2&&this.lay(c)}}for(let c of a.loads)if(c.ex&&(c.cord.len=c.spec.cord+c.off+c.ex*o),c.on){if(this.cal){c.mx=Math.max(c.mx,this.gap(c,0,0));continue}let h=this.need(c);if(h>1){c.restQ.slerpQuaternions(c.q0,c.q1,c.t),this.sit(c,c.t),this.free(c);continue}c.t+=(h-c.t)*(h>c.t?1:1-Math.exp(-e*5));let d=Math.exp(-e*3);c.ox*=d,c.oz*=d,this.sit(c,c.t),(h<c.t-.002||Math.abs(c.ox)>.2)&&(a.still=0)}else!c.goal&&c.p.y<n+c.hy+4&&(c.q1.setFromAxisAngle(Ls,c.yaw),this.need(c)<1)&&(c.on=!0,c.t=1,c.ox=c.p.x-c.rest.x,c.oz=c.p.z-c.rest.z,c.p.w=0,c.p.kin=!0)}gust(e){this.k<.3||super.gust(e*.45)}extra(){let e=this.hp,t=this.handle;t.position.set(e.x,e.y,176),t.rotation.set(.12,-.16,e.tilt);for(let a of[-1,1])Ut.set(a*77.4,-18.6,0).multiplyScalar(.98).applyQuaternion(t.quaternion),this.cords.add(e.x+Ut.x,e.y+Ut.y,176+Ut.z,this.root.x,this.root.y,176,0,1.35,ya[1])}shade(){let e=Math.max(0,this.top-this.c.v+this.nb-this.proj(0,this.ty-1,327).y);e!==this.nc&&(this.nc=e,this.note.style.clipPath=e?`inset(-1rem -1rem ${e.toFixed(1)}px)`:"")}after(){this.shade(),this.w.loads.forEach((e,t)=>{let a=e.p.y-this.ty-Lt(e.rest.y,e.hy,e.on?e.t:1),n=Z0[e.name];vf.value[t].set(e.p.x+n[1],e.p.z+n[2],n[0]*(1+qe(a/90)*.8),n[3]*(1-aa(0,90,a)))}),this.w.arms.forEach((e,t)=>{let a=Math.max(e.A.y,e.B.y,e.P.y)-this.ty-7,n=(e.B.x-e.A.x)/e.len,s=(e.B.z-e.A.z)/e.len,r=(e.P.x-e.A.x)*-s+(e.P.z-e.A.z)*n;yf.value[t].set(e.A.x,e.A.z,e.B.x,e.B.z),Mf.value[t].set(r,e.s,1-aa(0,26,a),2.7)})}},Z0={umbrella:[62,24,14,.4],house:[84,0,6,.8],taxes:[74,0,34,.62],will:[64,0,28,.62],acorn:[44,4,5,.84],bobber:[38,0,5,.84],bootie:[54,6,6,.8]};async function Q0(i,e,t){let a=r=>r.kids?r.TW:r.m,n=(r,o)=>{r.kids?(r.kids.forEach(c=>n(c,o)),r.TW=a(r.kids[0])+a(r.kids[1])+.42):r.m*=o},s=async(r,o)=>{if(r.load){await Jn(r.load);let f=Xn[r.load].top*r.s;return{m:1,r:60,...r,off:f,cord:r.y-f-o}}let c=r.h||30,h=await s(r.l,r.y+c),d=await s(r.r,r.y+c),p=r.r.x-r.l.x,u=(r.x-r.l.x)/p,l=a(h),b=a(d),g=l*u/(1-u);return g>b?n(d,g/b):n(h,b*(1-u)/u/l),{arm:p,s:u,h:c,cord:r.y-o,yaw:r.yaw||0,kY:r.kY||2.1,kids:[h,d],TW:a(h)+a(d)+.42}};return s(i,t)}var rc=class extends ea{constructor(e,t){super(e,t,{cords:24,arms:8,cordR:.74})}async init(){let e=await Q0({x:104,y:250,yaw:-.1,r:{x:392,load:"plate",s:2,y:480,yaw:-.14},l:{x:34,y:780,h:34,yaw:.1,l:{x:-366,load:"acorn",s:3,y:1050,r:100},r:{x:124,y:1190,yaw:-.12,r:{x:392,load:"taxes",s:2.05,y:1530,yaw:-.22,r:130},l:{x:-6,y:1740,h:34,yaw:.12,l:{x:-374,load:"bobber",s:3.1,y:2010,r:100},r:{x:110,y:2170,h:40,yaw:-.08,r:{x:392,load:"will",s:2.25,y:2480,yaw:-.2,r:130},l:{x:-352,load:"badge",s:2,y:2900,yaw:.24,r:110}}}}}},104,-68);this.w.hang(e,104,68,150),this.w.minZ=60,await this.loads();let t=this.objs.get(this.w.loads.find(n=>n.name==="plate")),a=Gt(new Ct({color:"#0b3b47",roughness:.78}),{key:"std"});for(let n of[-1,1]){let s=new Ba(2.15,.95,10,26);s.applyQuaternion(Jh.setFromUnitVectors(Fi(0,0,1),Fi(n*.845,.535,0).normalize())),s.translate(n*56,30.8,0);let r=new ct(s,a);t.add(r),this.c.st.cast(r)}}},oc=class extends ea{constructor(e,t){super(e,t,{cords:60,arms:0,cordCol:va("#7a2a00"),cordR:1.1})}async init(){let e=Wa("#tagList li").map(p=>p.textContent),t=this.w,a=e.length,n=172,s=118;this.tags=[];let r=Wh(516,354,4,5,(p,u,l,b)=>{if(u>=a){u===a&&(p.fillStyle="#FF6B1A",p.fillRect(0,0,l,b),p.fillStyle="#fff",p.font="300 92px Ivy",p.textAlign="center",p.fillText("Included",l/2,b*.68));return}p.fillStyle="#FBF8F1",p.fillRect(0,0,l,b),p.fillStyle="#00303C",p.textAlign="center";let g=e[u].split(" "),f=[e[u]];if(e[u].length>13){let w=99;for(let x=1;x<g.length;x++){let y=[g.slice(0,x).join(" "),g.slice(x).join(" ")],_=Math.abs(y[0].length-y[1].length);_<w&&(w=_,f=y)}}let m=62;p.font=`300 ${m}px Ivy`;let M=Math.max(...f.map(w=>p.measureText(w).width));M>l-70&&(m*=(l-70)/M),p.font=`300 ${m}px Ivy`,f.forEach((w,x)=>p.fillText(w,l/2,b*(f.length>1?.52:.6)+x*m*1)),p.fillStyle="#d24c05",p.font="600 33px Proxima",p.fillText("Included",l/2,b*.9)}),o=Vh(n,s,{r:7,clip:20,holes:[[0,s/2-15,5.4]],d:2.4});Ns(o,"aCell",e.flatMap((p,u)=>[u%4,u/4|0]),2),Ns(o,"aTint",e.flatMap(()=>[1,1,1]),3);let c=ic({map:r,atlas:new oe(4,5),key:"tag",backMap:"if(vSd<-.4){ vec2 a2=(vec2(0.,4.)+vec2(vUv0.x,1.-vUv0.y))/uAn; a2.y=1.-a2.y; diffuseColor.rgb=texture(uAt,a2).rgb; }"});this.im=this.add(ua(o,c,a)),this.ey=this.add(ua(Ps(8.2,1.9,0,s/2-15,0),on("#e3b061",.26),a));let h=(p,u,l,b)=>{let f=[-940,...b.flatMap((M,w)=>[w?(M+b[w-1])/2:(M-940)/2,M]),(940+b.at(-1))/2,940],m=f.map((M,w)=>t.part(M,p-u*(1-(M/940)**2),92,w===0||w===f.length-1?0:.5));for(let M=1;M<m.length;M++){let w=m[M-1],x=m[M],y=t.link(w,x,Math.hypot(x.x-w.x,x.y-w.y));t.cords.push(Object.assign(y,{thick:1.5,col:ya[2],plain:1}))}b.forEach((M,w)=>{let x=m[f.indexOf(M)],y={load:0,own:1,m:.42,r:0,cord:[34,74,52,26,66,40,80,46][(w+l/4)%8],off:s/2-14,kYaw:1.2,cYaw:.42,drag:1.4,thick:1.1};t._weigh(y),t._place(y,x,x.x,x.y,92+w%2*14,0);let _=t.loads.at(-1);_.pr=78,_.i=l+w,this.tags.push(_)})},d=[-655,-468,-281,-94,93,280,467,654];h(-352,24,0,d),h(-606,20,8,d),this.o=new Nt}release(e){super.release(e)}pose(){let e=this.o;for(let t of this.tags)this.place(t,e),e.updateMatrix(),this.im.setMatrixAt(t.i,e.matrix),this.ey.setMatrixAt(t.i,e.matrix);this.im.instanceMatrix.needsUpdate=this.ey.instanceMatrix.needsUpdate=!0}hover(e,t){let a=this.pick(e,t);a&&a!==this.last&&(a.yaw0=a.yaw0?0:Math.PI,a.yawV+=a.yaw0?3:-3,this.w.wake()),this.last=a}},Ds=i=>(.5*1.07**i+.05*(1.07**i-1)/Math.log(1.07))*(1+(8.65/8.6924-1)*i/30),xf=i=>(.5*1.06**i+.05*(1.06**i-1)/Math.log(1.06))*(1+(7/6.9421-1)*i/30),$0=i=>i>=1?"$"+i.toFixed(2)+"M":"$"+Math.round(i*1e3)+"K",cc=class extends ea{constructor(e,t){super(e,t,{cords:40,arms:0,cordCol:ya[2],cordR:1})}async init(){let e=this.w,t=this.n=31,a=this.R=12.5;this.tu=[],this.yr=-92,this.mix={value:0};let n=()=>{let l=[],b=[],g=[],f=[],M=[[.8,0,-1,0,-.9],[.8,0,-1,0,0],[.83,0,-.7,.7,0],[.9,0,0,1,.06],[.97,0,.7,.7,0],[1,0,1,0,-.09],[1,1,1,0,.09],[.97,1,.7,-.7,0],[.9,1,0,-1,-.06],[.83,1,-.7,-.7,0],[.8,1,-1,0,.1],[.8,1,-1,0,.9]];M.forEach(([x,y,_,v,S])=>{for(let R=0;R<=56;R++){let T=R/56*Math.PI*2,I=Math.cos(T),D=Math.sin(T);l.push(x*I,-y,x*D),b.push(_*I,v,_*D),f.push(S)}});for(let x=0;x<M.length-1;x++)for(let y=0;y<56;y++){let _=x*57+y,v=_+56+1;g.push(_,_+1,v,v,_+1,v+1)}let w=new It;return w.setAttribute("position",new at(l,3)),w.setAttribute("normal",new at(b,3)),w.setAttribute("aE",new at(f,1)),w.setIndex(g),w},s="attribute float aE; varying vec3 vL; varying float vIn;",r="vL=position; vIn=length(position.xz); { float sy=length(instanceMatrix[1].xyz); transformed.y+=sign(aE)*min(abs(aE)*12.5,sy*.47)/max(sy,.001); }",o="float an=atan(vL.z,vL.x)/6.2832; float bs=texture(uPl,vec2(an*3.,vL.y*.35)).z*.6+texture(uPl,vec2(an*11.+.3,vL.y*.12)).z*.4; diffuseColor.rgb*=.90+.20*bs; if(vIn<.815) diffuseColor.rgb*=.14;",c=l=>Gt(new Ct({color:"#f0bd78",roughness:.3,metalness:1,clearcoat:.001,clearcoatRoughness:.08,side:jt}),{key:"tube",uniforms:{uMx:l},vh:s,vb:r,fh:"varying vec3 vL; varying float vIn; uniform float uMx;",fc:o+"diffuseColor.rgb=mix(diffuseColor.rgb,vec3(1.,.147,.0103)*(vIn<.815?.2:1.),uMx);",fr:"roughnessFactor=mix(roughnessFactor+(bs-.5)*.30,.26,uMx);",fm:"metalnessFactor=1.-uMx;"}),h=c({value:0}),d=c(this.mix);d.clearcoat=.6;let p=Wn({vh:"attribute float aE;",vb:"{ float sy=length(instanceMatrix[1].xyz); transformed.y+=sign(aE)*min(abs(aE)*12.5,sy*.47)/max(sy,.001); }"});this.t1=ua(n(),h,t),this.t2=ua(n(),d,t);for(let l of[this.t1,this.t2])l.userData.depthMat=p.depthMat,l.userData.maskMat=p.maskMat,this.add(l);this.pc=[];let u=new en(5,5,3400,28);u.rotateZ(Math.PI/2),this.rail=this.add(new ct(u,on("#e6b26b",.24,"r"))),this.rail.frustumCulled=!1,this.rail.position.set(0,this.yr,96);for(let l=0;l<t;l++){let b=Lt(-664,664,l/(t-1)),g={load:0,own:1,m:1,r:0,cord:16,off:16,cYaw:1};e.hang(g,b,this.yr-4,96);let f=e.loads.at(-1);f.i=l,f.x0=b,f.pr=24,this.tu.push(f);let m={x:b,y:0,px:0,py:0,vx:0,vy:0},M={x:b,y:0,px:0,py:0,vx:0,vy:0};this.pc.push({i:l,a:m,b:M,len:0,s:0,k:0})}this.o=new Nt,this.ui={l:this.c.$("#yr"),n:this.c.$("#yrN"),v:this.c.$("#yrV"),g:this.c.$("#gap"),bt:Wa("#fee .sw button")},this.ui.bt.forEach((l,b)=>l.addEventListener("click",()=>this.c.sc.to(this.rtop+this.len*(b?.97:.52)))),this.t=0,this.lx=null,this.led=this.add(new ct(new ga(3400,16,150),Gt(new Ct({color:"#04323e",roughness:.62}),{key:"std"}))),this.led.frustumCulled=!1;{let l=new ga(3400,16,44);l.translate(0,0,-53),this.led.userData.lod=l}}layout(){super.layout(),this.fy=-(this.H-38),this.K=(this.H-92-226)/8.65,this.led&&this.led.position.set(0,this.fy-8,75)}len_(e,t){return Ds(Math.min(e,t))*this.K}update(e){let t=this.w,a=this.p,n=30*aa(-.05,.5,a);this.t+=(n-this.t)*(1-Math.exp(-e*14)),Math.abs(n-this.t)<.002&&(this.t=n);let s=Math.abs(n-this.t)>.002,r=aa(.52,.6,a);Math.abs(r-this.mix.value)>.001&&(this.mix.value+=(r-this.mix.value)*(1-Math.exp(-e*12)),s=!0);for(let d of this.tu){let p=Math.min(d.i,this.t),u=Ds(p)*this.K,l=this.pc[d.i],b=(Ds(p)-xf(p))*this.K,g=u;d.full=u,d.cutL=b,d.len=g;let f=u/2;if(Math.abs(f-d.off)>.01){let m=f-d.off,M=d.up,w=d.p;w.x-=M.x*m,w.y-=M.y*m,w.z-=M.z*m,d.off=f,d.cord.off=f,d.cord.len=16+f,s=!0}}s&&t.wake();let o=qe((a-.61)/.28);for(let d of this.pc){let p=d.i>0&&o>d.i/31*.92+.02;p&&!d.s?this.cut(d):!p&&d.s&&this.back(d)}let c=t.step(e);for(let d=0;d<2;d++)for(let p=1;p<this.n;p++){let u=this.tu[p-1].p,l=this.tu[p].p,b=l.x-u.x,g=2*this.R+.6;if(b<g&&!t.asleep){let f=(g-b)/2;u.x-=f,l.x+=f;let m=u.vx;u.vx=l.vx*.9,l.vx=m*.9}}let h=this.fall(e);return this.hud(e),c||s||h}cut(e){let t=this.tu[e.i];e.len=Math.max(2.2,t.cutL),Ut.set(t.up.x,t.up.y,t.up.z).normalize();let a=t.off,n=t.p.x,s=t.p.y;e.a.x=n-Ut.x*(a-e.len),e.a.y=s-Ut.y*(a-e.len),e.b.x=n-Ut.x*a,e.b.y=s-Ut.y*a;for(let r of[e.a,e.b])r.vx=(Math.random()-.5)*60,r.vy=-40;e.a.vx+=(Math.random()-.5)*90,e.s=1,e.k=0,e.sl=0}back(e){e.s=0,e.k=1,e.from=[e.a.x,e.a.y,e.b.x,e.b.y]}fall(e){let t=this.pc.filter(p=>p.s&&!(p.sl>.5)),a=!1;for(let p of this.pc)!p.s&&p.k>0&&(p.k=Math.max(0,p.k-e*2.4),a=!0);if(!t.length)return a;let n=this.pc.filter(p=>p.s),s=8,r=Math.min(e,1/40)/s,o=this.R,c=this.fy+o,h=744;for(let p=0;p<s;p++){for(let u of n)for(let l of[u.a,u.b])l.px=l.x,l.py=l.y,!(u.sl>.5)&&(l.vy-=2300*r,l.vx*=.9995,l.x+=l.vx*r,l.y+=l.vy*r);for(let u=0;u<3;u++){for(let l of n){let{a:b,b:g}=l,f=g.x-b.x,m=g.y-b.y,M=Math.hypot(f,m)||.01,w=(M-l.len)/M/2;b.x+=f*w,b.y+=m*w,g.x-=f*w,g.y-=m*w;for(let x of[b,g])x.y<c&&(x.y=c,x.x+=(x.px-x.x)*.35),x.x<-h&&(x.x=-h),x.x>h&&(x.x=h)}for(let l=0;l<n.length;l++)for(let b=l+1;b<n.length;b++){let g=n[l],f=n[b];if(Math.max(g.a.y,g.b.y)+26<Math.min(f.a.y,f.b.y)||Math.max(f.a.y,f.b.y)+26<Math.min(g.a.y,g.b.y)||Math.max(g.a.x,g.b.x)+26<Math.min(f.a.x,f.b.x)||Math.max(f.a.x,f.b.x)+26<Math.min(g.a.x,g.b.x))continue;let[m,M,w,x,y]=ex(g,f),_=2*o;if(y>=_||y<1e-5)continue;let v=w/y,S=x/y,R=(1-m)**2+m*m,T=(1-M)**2+M*M,I=(_-y)/(R+T)*.8;g.a.x-=v*I*(1-m),g.a.y-=S*I*(1-m),g.b.x-=v*I*m,g.b.y-=S*I*m,f.a.x+=v*I*(1-M),f.a.y+=S*I*(1-M),f.b.x+=v*I*M,f.b.y+=S*I*M,u===0&&(g.sl=Math.max(0,g.sl-.3),f.sl=Math.max(0,f.sl-.3))}}for(let u of n)for(let l of[u.a,u.b]){l.vx=(l.x-l.px)/r,l.vy=(l.y-l.py)/r;let b=Math.hypot(l.vx,l.vy);b>2600&&(l.vx*=2600/b,l.vy*=2600/b)}}let d=0;for(let p of n){let u=Math.abs(p.a.vx)+Math.abs(p.a.vy)+Math.abs(p.b.vx)+Math.abs(p.b.vy);d=Math.max(d,u)}if(this.quiet=d<34?(this.quiet||0)+e:0,this.quiet>.5){for(let p of n){p.sl=1;for(let u of[p.a,p.b])u.vx=u.vy=0}return a}return!0}breeze(e,t,a,n){super.breeze(e,t,a,n);let s=this.unproj(e,t,96);for(let r of this.pc)if(r.s){let o=(r.a.x+r.b.x)/2,c=(r.a.y+r.b.y)/2;if(Math.abs(o-s.x)<r.len/2+26&&Math.abs(c-s.y)<26){for(let h of this.pc)h.sl=0;this.quiet=0,r.a.vx+=qe(a,-900,900)*.5,r.b.vx+=qe(a,-900,900)*.3,r.a.vy+=Math.min(260,Math.abs(a)*.25+Math.max(0,-n)*.3)}}}hover(e,t){let a=this.unproj(e,t,96);this.hv=a.y<this.yr+20&&a.y>this.fy+90&&e>0?qe(Math.round((a.x+664)/1328*30),0,30):-1,this.hv>=0&&a.y<this.yr-this.len_(this.hv,this.t)-40&&(this.hv=-1),this.c.kick()}hud(e){let t=this.ui,a=this.p>.63,n=this.hv??-1,s=n>=0?Math.min(n,this.t):this.t,r=Math.round(s),o=a?xf(r):Ds(r),c=r===0?"Today":"Year "+r,h=r===30?a?"$7M":"$8.65M":$0(o);t._a!==c&&(t.n.textContent=t._a=c),t._b!==h&&(t.v.textContent=t._b=h);let d=this.p>.84;t._g!==d&&t.g.classList.toggle("on",t._g=d),t._f!==a&&(t._f=a,t.bt.forEach((w,x)=>w.setAttribute("aria-pressed",String(!!x===a))),t.l.classList.toggle("fee",a));let p=Lt(-664,664,s/30),u=this.yr-20-Ds(s)*this.K;this.lx===null&&(this.lx=p,this.ly=u);let l=1-Math.exp(-e*16);this.lx+=(p-this.lx)*l,this.ly+=(u-this.ly)*l;let b=this.proj(this.lx,this.ly,96),g=t.l.offsetWidth/2,f=72*this.c.s,m=this.top-this.c.v,M=qe(b.x,f+g,this.c.W-f-g);(Math.abs(M-(t.x||0))>.1||Math.abs(b.y-m-(t.y||0))>.1||t.wd!==g)&&(t.x=M,t.y=b.y-m,t.wd=g,t.l.style.transform=`translate(${(M-g-(this.c.W-1512*this.c.s)/2).toFixed(1)}px,${(b.y+14*this.c.s-m).toFixed(1)}px)`)}pose(){let e=this.o;for(let t of this.tu){this.place(t,e);let a=Ut.set(0,1,0).applyQuaternion(e.quaternion).clone(),n=Fi(t.p.x,t.p.y,t.p.z).addScaledVector(a,t.off),s=this.pc[t.i],r=this.mix.value<.012&&!s.s&&s.k<=0,o=r?t.full:t.full-t.cutL;e.position.copy(n),e.scale.set(this.R,Math.max(o,1),this.R),e.updateMatrix(),this.t1.setMatrixAt(t.i,e.matrix);let c=n.clone().addScaledVector(a,-o);if(r||t.cutL<.7)e.scale.set(1e-4,1e-4,1e-4);else if(!s.s&&s.k<=0)e.position.copy(c),e.scale.set(this.R*.999,t.cutL,this.R*.999);else{let h,d,p,u;if(s.s)h=s.a.x,d=s.a.y,p=s.b.x,u=s.b.y;else{let l=aa(0,1,1-s.k),b=s.from,g=c.clone().addScaledVector(a,-t.cutL);h=Lt(b[0],c.x,l),d=Lt(b[1],c.y,l),p=Lt(b[2],g.x,l),u=Lt(b[3],g.y,l)}En.set(h-p,d-u,0).normalize(),e.quaternion.setFromUnitVectors(Ls,En),e.position.set(h,d,96+(s.i%3-1)*3),e.scale.set(this.R,Math.max(2,Math.hypot(h-p,d-u)),this.R)}e.updateMatrix(),this.t2.setMatrixAt(t.i,e.matrix)}this.t1.instanceMatrix.needsUpdate=this.t2.instanceMatrix.needsUpdate=!0}};function ex(i,e){let t=i.a.x,a=i.a.y,n=i.b.x-t,s=i.b.y-a,r=e.b.x-e.a.x,o=e.b.y-e.a.y,c=t-e.a.x,h=a-e.a.y,d=n*n+s*s+1e-9,p=r*r+o*o+1e-9,u=r*c+o*h,l=n*c+s*h,b=n*r+s*o,g=d*p-b*b,f=g>1e-6?qe((b*u-l*p)/g):.5,m=(b*f+u)/p;m<0?(m=0,f=qe(-l/d)):m>1&&(m=1,f=qe((b-l)/d));let M=e.a.x+r*m-t-n*f,w=e.a.y+o*m-a-s*f;return[f,m,M,w,Math.hypot(M,w)]}var hc=class extends ea{constructor(e,t){super(e,t,{cords:8,arms:0,cordCol:ya[1],cordR:1.7})}async init(){let e=this.w,t=420,a=690;this.b=[];let n=["#FFFDF8","#FF6B1A","#063C49"],s=new en(6,6,1420,32);s.rotateZ(Math.PI/2),this.rail=this.add(new ct(s,on("#dca55e",.22,"r"))),this.rail.position.set(0,-402,84);for(let r of[-676,676])this.pin(r,-402,84);for(let r=0;r<3;r++){let o=[-474,0,474][r],c=Vh(t,a,{r:16,clip:46,holes:[[0,a/2-34,11]],d:5}),h=new ct(c,ic({color:n[r],key:"pl"})),d=new sa;d.add(h,new ct(Ps(17,4.2,0,a/2-34,0),on("#e3b061",.22,"r"))),this.add(d);let p={load:0,own:1,m:3,r:0,cord:40,off:a/2-27,kYaw:2.2,cYaw:1.1};e.hang(p,o,-408,84);let u=e.loads.at(-1);u.i=r,u.o=d,u.x0=o,u.pr=330,this.b.push({L:u,G:d,el:this.c.$(".p"+(r+1)+" .in")}),this.objs.set(u,d)}}pick(e,t){for(let{L:a}of this.b){let n=this.proj(a.p.x,a.p.y,a.p.z);if(Math.abs(n.x-e)<210*n.k&&Math.abs(n.y-t)<345*n.k)return a}return null}breeze(e,t,a,n){let s=this.pick(e,t);s&&Math.abs(a)>60&&(s.tw=(s.tw||0)+qe(a,-700,700)*.0011,s.p.fx+=qe(a,-700,700)*.5,this.w.wake())}drag(e,t,a){super.drag(e,t,a*.22),e.goal.x=qe(e.goal.x,e.x0-62,e.x0+62),e.goal.y=qe(e.goal.y,e.hy0-8,e.hy0+9)}update(e){let t=this.step(e),a=24,n=this.b.map(s=>s.L);if(this.w.asleep)return t;for(let s=0;s<2;s++)for(let r=0;r<2;r++){let o=n[r],c=n[r+1],h=o.p.x-o.x0-c.p.x+c.x0-a;if(h<=0)continue;let d=o.goal?0:c.goal?1:.5,p=o.p.vx-c.p.vx;if(o.p.x-=h*d,c.p.x+=h*(1-d),p>0){let u=.9*p;o.goal?c.p.vx+=1.8*p:c.goal?o.p.vx-=1.8*p:(o.p.vx-=u,c.p.vx+=u)}}for(let s of n){let r=s.p.x-s.x0,o=qe(r,-46,46);o!==r&&(s.p.x=s.x0+o,s.p.vx*r>0&&(s.p.vx*=-.4))}return t}after(){let e=this.c;for(let{L:t,G:a,el:n}of this.b){let s=this.proj(t.p.x,t.p.y,t.p.z),r={x:e.W/2+t.x0*e.s,y:e.H/2+(821*e.s+this.top)-(e.v+e.H/2)},o=new Ra().setFromQuaternion(a.quaternion,"ZXY");n.style.transform=`translate(${(s.x-r.x).toFixed(2)}px,${(s.y-r.y).toFixed(2)}px) perspective(${e.D|0}px) rotateZ(${(-o.z).toFixed(4)}rad) rotateX(${(-o.x).toFixed(4)}rad) rotateY(${o.y.toFixed(4)}rad) scale(${(s.k/e.s).toFixed(4)})`}}},lc=class extends ea{constructor(e,t){super(e,t,{cords:26,arms:8,armCol:ya[0],armR:3.2}),this.lv=1}async init(){let t={arm:430,cord:40,h:62,yaw:0,kY:2.4,kids:[{arm:262,cord:54,h:58,yaw:.16,kY:2.4,kids:[kt("acorn",1.12,1.1,50,40),kt("taxes",.98,1.5,76,36,{yaw:-.15})]},{arm:276,cord:26,h:58,yaw:-.16,kY:2.4,kids:[kt("house",1.12,1.9,72,34,{yaw:-.42}),{arm:216,cord:54,h:52,yaw:.2,kY:2.4,kids:[kt("will",.86,1.2,62,34,{yaw:.15}),kt("bobber",1.06,.95,42,40)]}]}]};await Di(t),this.X=234,this.w.damp=1.7,this.w.vm=900,this.w.hang(t,this.X,-66,170),this.sp=t,this.pin(this.X,-66,170);let a=this.w;a.minZ=50;for(let l of a.arms)l.arch=0,l.off=[-.042,.066,-.055,.07][a.arms.indexOf(l)];let n=await Jn("slider"),s=a.arms.length;this.sl=this.add(ua(n.gs[1],n.m,s)),this.slR=n.h.R;let r=new en(1,1,1,18);r.translate(0,.5,0),this.stem=this.add(ua(r,on("#dca55e",.22,"r"),s)),this.top_=this.add(ua(Ps(5.2,1.6),on("#dca55e",.22,"r"),s)),this.ev={};let o=a.arms,c=(l,b)=>a.loads.find(g=>g.name===l&&g.from===b),h=async(l,b,g,f,m,M,w=26)=>{let x=await Jn(l),y=(x.h.top||0)*f,_=c(g,b),v=Xn[g],S=-v.b[0][1]*_.spec.s,R=_.spec.cord+(v.top||0)*_.spec.s+S+w,T={load:l,s:f,m:.001,r:40,cord:R,off:y,yaw:M,thick:1};a._place(T,b,b.x,b.y,b.z,0);let I=a.loads.at(-1),D=this.ev[l]={L:I,m,on:0,len:R+y};I.evt=D,await this.load(I),I.cord.hide=!0,I.cord.under=[_,S],I.nopick=!0,this.objs.get(I).visible=!1,I.p.r=0},[,d,p,u]=o;await h("bootie",d.A,"acorn",1.12,.42,-.35),await h("badge",d.B,"taxes",.84,.5,.2,20),await h("pennant",p.A,"house",.84,.4,-.1),await h("umbrella",u.A,"will",.76,.6,0,20),await h("rings",u.B,"bobber",.95,.3,.3,6),await this.loads(),this.o=new Nt,this.li=Wa("#how .steps li"),this.box=this.c.$("#ev"),Wa("#ev button").forEach(l=>l.addEventListener("click",()=>{let b=this.ev[l.dataset.ev];this.user=!0,this.set(l.dataset.ev,!b.on)})),this.bt={},Wa("#ev button").forEach(l=>this.bt[l.dataset.ev]=l),this.weigh(),a.arms.forEach(l=>{l.cur=qe(l.tar+l.off,.1,.9),a.setPivot(l,l.cur)})}async loads(){let e=this.w;await Promise.all(e.loads.filter(t=>!this.objs.has(t)).map(t=>this.load(t)))}weigh(){let e=this.w,t=a=>{let n=0;for(let s of e.loads)s.from===a&&!(s.evt&&!s.evt.on)&&(n+=s.p.m);for(let s of e.arms)s.cord.a===a&&(n+=t(s.A)+t(s.B)+.42);return n};for(let a of e.arms){let n=t(a.A),s=t(a.B);a.tar=qe(s/(n+s),.08,.92)}}set(e,t){let a=this.ev[e],n=a.L;!!a.on!==t&&(a.on=t?1:0,this.bt[e].setAttribute("aria-pressed",String(t)),t?(n.p.m=a.m,n.p.w=1/a.m,n.p.x=n.from.x+4,n.p.y=n.from.y-a.len*.74,n.p.z=n.from.z-14,n.p.vx=n.p.vz=0,n.p.vy=-120,n.cord.len=a.len,n.cord.hide=!1,n.nopick=!1,this.objs.get(n).visible=!0):(n.cord.len=1e7,n.cord.hide=!0,n.nopick=!0,n.p.r=0,n.goal=null,n.yawV+=2),this.weigh(),this.wait=.55,this.w.wake())}drop(){for(let e in this.ev){let{L:t,on:a}=this.ev[e];!a&&t.p.m>.01&&t.p.y<-this.H-280&&(t.p.m=.001,t.p.w=0,t.p.vy=0,this.objs.get(t).visible=!1)}}update(e){let t=this.p,a=t<.27?0:t<.6?1:2;if(a!==this.st){if(this.st=a,this.li.forEach((r,o)=>r.classList.toggle("on",o===a)),this.box.classList.toggle("on",a===2),a<2){for(let r in this.ev)this.set(r,!1);this.user=!1}this.w.wake()}a===2&&!this.user&&(this.set("bootie",t>.66),this.set("badge",t>.84)),this.drop(),this.wait=Math.max(0,(this.wait||0)-e);let n=a===0?0:a===1?aa(.29,.5,t):1,s=!1;for(let r of this.w.arms){let o=r.tar+r.off*(1-n),c=this.wait>0?0:a===2?3.2:12,h=(o-r.cur)*(1-Math.exp(-e*c));Math.abs(o-r.cur)>4e-4&&(s=!0,r.cur+=h,this.w.setPivot(r,qe(r.cur,.06,.94)),this.w.wake())}return this.w.step(e)||s}pose(){super.pose();let e=this.o;this.w.arms.forEach((a,n)=>{let s=Ut.set(Lt(a.A.x,a.B.x,a.s),Lt(a.A.y,a.B.y,a.s),Lt(a.A.z,a.B.z,a.s)).clone();En.set(a.P.x-s.x,a.P.y-s.y,a.P.z-s.z);let r=En.length();e.quaternion.setFromUnitVectors(Ls,En.normalize()),e.position.copy(s),e.scale.set(1.9,r-3,1.9),e.updateMatrix(),this.stem.setMatrixAt(n,e.matrix),e.position.set(a.P.x,a.P.y,a.P.z),e.scale.setScalar(1),e.updateMatrix(),this.top_.setMatrixAt(n,e.matrix);let o=Math.atan2(-(a.B.z-a.A.z),a.B.x-a.A.x);e.quaternion.multiply(Y0.setFromAxisAngle(Ls,o)),e.position.copy(s).addScaledVector(En,1),e.scale.setScalar(this.slR*1.18),e.updateMatrix(),this.sl.setMatrixAt(n,e.matrix)}),this.sl.instanceMatrix.needsUpdate=this.stem.instanceMatrix.needsUpdate=this.top_.instanceMatrix.needsUpdate=!0}},dc=class extends ea{constructor(e,t){super(e,t,{cords:40,arms:16,armR:2.4})}async init(){let e=this.c.A,t=Wa("#advisors .names li"),a=t.length,n=await Promise.all(t.map((y,_)=>tx(e["p"+_]))),s=420,r=Wh(s,s,4,4,(y,_)=>{if(_<a){y.fillStyle="#e2e0dc",y.fillRect(0,0,s,s);let v=n[_],S=_<4?1.1:1.02;y.drawImage(v,s/2-s*S/2,s/2-s*S/2+(_<4?14:0),s*S,s*S)}}),o=76,c=new en(o,o,5,96,1);c.rotateX(Math.PI/2);let h=c.attributes.position,d=c.attributes.normal,p=new Float32Array(h.count*2),u=new Float32Array(h.count);for(let y=0;y<h.count;y++){p[y*2]=h.getX(y)/o*.5+.5,p[y*2+1]=h.getY(y)/o*.5+.5;let _=d.getZ(y);u[y]=_>.5?1:_<-.5?-1:0,_<-.5&&(p[y*2]=1-p[y*2])}c.setAttribute("uv",new Mt(p,2)),c.setAttribute("aSide",new Mt(u,1)),Ns(c,"aCell",t.flatMap((y,_)=>[_%4,_/4|0]),2),Ns(c,"aTint",t.flatMap(()=>[1,1,1]),3),this.im=this.add(ua(c,ic({map:r,atlas:new oe(4,4),rough:.5,key:"ph",back:"#00303C",backMap:"if(vSd<-.4){ vec2 z=(vUv0-.5)*vec2(94.,63.)/.62; diffuseColor.rgb=vec3(0.,.030,.045); vec2 m=z+vec2(31.2,21.); m.y=42.-m.y; float e=.6; float inR=step(0.,m.y)*step(m.y,42.); float dl=m.x-(41.36-m.y*23.42/42.); float d1=smoothstep(-e,e,dl)*step(m.x,42.2)+step(42.2,m.x)*smoothstep(21.+e,21.-e,length((m-vec2(42.2,21.))*vec2(21./20.2,1.))); float t0=m.x-(16.53-m.y*16.53/42.), t1=(41.36-m.y*41.36/42.)-m.x; float d2=smoothstep(-e,e,t0)*smoothstep(-e,e,t1); float mk=clamp(d1+d2,0.,1.)*inR; diffuseColor.rgb=mix(diffuseColor.rgb,vec3(1.,.147,.0103),mk); }"}),a)),this.rm=this.add(ua(new Ba(o,3.1,16,110),on("#dfa964",.2,"r"),a)),this.ey=this.add(ua(Ps(5,1.5,0,o+7.6,0),on("#dfa964",.2,"r"),a));let l=this.w;l.rig=1,l.damp=1.3;let b=[-664,-868,-1072],g=y=>(y-(a-1)/2)*101,f=[0,7,4,9,1,5,12,2,10,6,3,8,11],m=y=>b[[0,2,1][y%3]];this.L=[];let M=(y,_,v)=>{if(y===_){let D=m(y);return{W:1,x:g(y),leaf:f[y],i:y,cy:D,y:v}}let S=y+_>>1,R=M(y,S,v-35),T=M(S+1,_,v-35),I=(R.W*R.x+T.W*T.x)/(R.W+T.W);return{W:R.W+T.W+l.rig,x:I,y:v,l:R,r:T}},w=M(0,a-1,-424),x=(y,_)=>y.l?{arm:y.r.x-y.l.x,cord:_-y.y,h:16,yaw:0,kY:9,kids:[x(y.l,y.y-16),x(y.r,y.y-16)]}:{load:0,own:1,m:1,r:0,cord:_-y.cy-o-9,off:o+9,kYaw:1.5,cYaw:.5,id:y.leaf};l.hang(x(w,-92),w.x,-92,120),this.pin(w.x,-92,120),l.loads.forEach(y=>{y.i=y.spec.id,y.pr=o+4;let _=t[y.i];y.lab=_,y.lx=y.p.x,y.ly=y.p.y,_.style.left=75.6+y.p.x/10+"rem",_.style.top=(-y.p.y+o+13)/10+"rem"}),this.o=new Nt,this.root=l.p[0],matchMedia("(prefers-reduced-motion: reduce)").matches||l.loads.forEach(y=>{y.back=1,y.yaw=y.yaw0=(y.i%2?1:-1)*Math.PI,y.ky=1.9,y.cy=2.3,y.lab.style.opacity=0}),this.turn=l.loads.filter(y=>y.back)}update(e){if(this.turn.length){let t=this.c,a=0;for(let n of this.turn)if(n.back===1){let s=this.proj(n.lx,n.ly,120);if(s.y>t.H*(.93-.1*s.x/t.W))continue;if(n.wait=(n.wait??.12*s.x/t.W+.05*(a++%5))-e,n.wait>0){this.w.wake();continue}n.back=2,n.yaw0=0,this.w.wake()}else Math.abs(n.yaw)<.02&&Math.abs(n.yawV)<.06&&(n.back=0,n.ky=1.5,n.cy=.5,n.lab.style.opacity="");this.turn.some(n=>!n.back)&&(this.turn=this.turn.filter(n=>n.back))}return this.step(e)}pose(){let e=this.o;for(let t of this.w.loads)this.place(t,e),e.updateMatrix(),this.im.setMatrixAt(t.i,e.matrix),this.rm.setMatrixAt(t.i,e.matrix),this.ey.setMatrixAt(t.i,e.matrix);this.im.instanceMatrix.needsUpdate=this.rm.instanceMatrix.needsUpdate=this.ey.instanceMatrix.needsUpdate=!0}after(){let e=this.c,t=this.w.loads.find(n=>n.goal),a=t&&this.proj(t.p.x,t.p.y,t.p.z);for(let n of this.w.loads){let s=this.proj(n.p.x,n.p.y-89,n.p.z),r=s.x-e.W/2-n.lx*e.s,o=s.y-(this.top-e.v)-(89-n.ly)*e.s;if(n.lab.style.transform=`translate(${r.toFixed(1)}px,${o.toFixed(1)}px)`,n.back)n.lab.style.opacity=aa(.35,.95,Math.cos(n.yaw)).toFixed(3);else{let c=a&&t!==n?aa(70,104,Math.hypot((s.x-a.x)*.72,s.y+12*a.k-a.y)/a.k):1;c!==(n.op??1)&&(n.op=c,n.lab.style.opacity=c<1?c.toFixed(3):"")}}}};async function tx(i){return createImageBitmap(await(await fetch(i)).blob())}var fc=class extends ea{constructor(e,t){super(e,t,{cords:0,arms:0})}async init(){let e=new It,t=[],a=(...K)=>{for(let le=1;le<K.length-1;le++)t.push(...K[0],...K[le],...K[le+1])},n=8.4,s=6.6,r=9.5,o=17.4,c=1.9,h=.9;a([-n,0,s],[n,0,s],[n,r,s],[0,o,s],[-n,r,s]),a([n,0,-s],[-n,0,-s],[-n,r,-s],[0,o,-s],[n,r,-s]),a([n,0,s],[n,0,-s],[n,r,-s],[n,r,s]),a([-n,0,-s],[-n,0,s],[-n,r,s],[-n,r,-s]);let d=(o-r)/n,p=n+c,u=r-d*c+h;a([0,o+h,s+c],[p,u,s+c],[p,u,-s-c],[0,o+h,-s-c]),a([0,o+h,-s-c],[-p,u,-s-c],[-p,u,s+c],[0,o+h,s+c]);for(let K=1;K<t.length;K+=3)t[K]-=9;e.setAttribute("position",new at(t,3)),e.computeVertexNormals();let l=new Float32Array(t.length/3);for(let K=0;K<l.length;K++)l[K]=K>=l.length-12?1:0;e.setAttribute("aRf",new Mt(l,1));let b=404,g=824,f=258,m=316,M=566,w=50,x=480,y=7,_=ax(29),v=(K,le,$,ue,Ue,Ie)=>K>le&&K<$&&ue>Ue&&ue<Ie,S=(K,le)=>{let $=K-b,ue=g-le;if(ue<0)return 0;let Ue=M-Math.abs($)*(M-m+34)/(f+w);return ue>Ue?v($,118,184,ue,200,M+8)&&ue>Ue?3:0:ue>Ue-82&&Math.abs($)<f+w?2:Math.abs($)>f||ue>Ue-82||Math.abs($)<44+y&&(ue<124||Math.hypot($,ue-124)<44+y)||v(Math.abs($),108-y,190+y,ue,132-y,216+y)||Math.hypot($,ue-326)<34+y?0:1},R=this.N=2016,T=this.SN=236;this.st=[];for(let K=0;K<T;K++){let le=(K+.5)/T,$=b-f-w+le*2*(f+w);this.st.push({x:$,X:$,z:0,hs:[],ax:0,az:0,vx:0,vz:0,f:1.7+_()*.7,o:0,vo:0,k:_(),ph:_()*6.28})}for(let K=T-1;K>0;K--){let le=_()*(K+1)|0}let I=Array.from({length:T},(K,le)=>40+148*(le*.618034%1));this.st.forEach((K,le)=>{K.z=I[le],K.kz=1902/(1902-K.z),K.X=K.x,K.x=K.X/K.kz});let D=0,P=this.st.map(K=>{let le=[];for(let $=40;$<g;$+=2){let ue=S(K.X,$);ue&&le.push($),ue===3&&le.push($)}return D+=le.length,le}),L=0,B=0;P.forEach((K,le)=>{L+=K.length/D*R;let $=Math.round(L)-B;B+=$;let ue=this.st[le],Ue=_();for(let Ie=0;Ie<$;Ie++){let Ke=K[Math.min(K.length-1,Math.floor((Ie+.25+.5*((Ue+Ie*.37)%1))/$*K.length))];ue.hs.push({y:x+(Ke-x)/ue.kz,t:S(ue.X,Ke)})}});let k=new Float32Array(R*3),N=va("#FBF6EC"),G=va("#FF6B1A"),j=va("#EADFC9"),W=va("#F4E7D2");this.ho=[];let te=0;this.st.forEach((K,le)=>K.hs.forEach($=>{let ue=$.t===2||$.t===3?G:_()<.5?N:_()<.5?j:W,Ue=.92+_()*.14;k.set([ue.x*Ue,ue.y*Ue,ue.z*Ue],te*3),this.ho.push({s:le,y:$.y,yaw:(_()-.5)*1.5+(_()<.5?.35:-.35),dy:0,vy:0,sc:1.02+_()*.34,ph:_()*6.28}),te++})),this.N=te,e.setAttribute("aT",new Ia(k,3));let ce=Gt(new Ct({color:16777215,roughness:.85,side:jt,flatShading:!1}),{key:"home",vh:"attribute vec3 aT; attribute float aRf; varying vec3 vT; varying float vR; varying vec3 vO;",vb:"vT=aT; vR=aRf; vO=position;",fh:"varying vec3 vT; varying float vR; varying vec3 vO;",fc:"float win=0.; if(vR<.5&&abs(vO.z)>6.5){ vec2 q=vec2(abs(vO.x)-4.1,vO.y+3.4); win=smoothstep(1.75,1.35,max(abs(q.x),abs(q.y))); vec2 dr=vec2(vO.x,vO.y+6.4); win=max(win,smoothstep(1.7,1.4,abs(dr.x))*step(dr.y,1.9)); } diffuseColor.rgb=vT*(vR>.5?1.:.93); diffuseColor.rgb*=1.-.74*win;",fo:"if(!gl_FrontFacing) outgoingLight*=.62;"});this.im=this.add(ua(e,ce,R));let he=new en(.5,.5,1,5,1,!0);he.translate(0,-.5,0),this.th=this.add(ua(he,Gt(new Ct({color:"#8fb0b2",roughness:.8}),{key:"std"}),T),!1),this.o=new Nt,this.live=1;let X=await _f(this.c.A);this.sh=new ct(X.g,X.m),this.sh.userData.lod=X.sg,this.sh.frustumCulled=!1,this.sh.position.set(0,19,0),this.sh.scale.z=.66,this.add(this.sh);for(let K of this.st)K.a=(K.k<.5?-1:1)*(70+250*_()),K.dl=qe((K.X-b+f+w)/2/(f+w));this.rv=Wa("#homes .rev"),this.i=0;let ne=K=>{this.rv[this.i].classList.remove("on"),this.i=(this.i+K+4)%4,this.rv[this.i].classList.add("on"),this.puff(K)};this.c.$("#rN").addEventListener("click",()=>ne(1)),this.c.$("#rP").addEventListener("click",()=>ne(-1))}puff(e){for(let t of this.st)t.vx+=e*.46*(1-.6*t.dl),t.vo+=(t.k-.5)*260;this.live=1}pick(){return null}hover(){}breeze(e,t,a,n){if(Math.hypot(a,n)<30)return;let r=this.c;for(let o of this.st){let c=r.D/(r.D-o.z*r.s),h=r.W/2+o.x*r.s*c;if(Math.abs(h-e)>110)continue;let d=1-Math.abs(h-e)/110;o.vx+=qe(a,-1500,1500)*3e-4*d,o.vz+=qe(n,-1500,1500)*12e-5*d,this.live=1}for(let o of this.ho){let c=this.st[o.s],h=r.D/(r.D-c.z*r.s),d=r.W/2+c.x*r.s*h,p=-this.top-(o.y+c.o)*r.s,u=r.H/2-(p+r.v+r.H/2)*h;Math.abs(d-e)<90&&Math.abs(u-t)<90&&(o.vy+=qe(a,-1500,1500)*.01*(1-Math.hypot(d-e,u-t)/128))}}gust(e){if(Math.abs(e)<40)return;let t=qe(e/this.c.s,-2200,2200),a=performance.now()*.001;this.live=1;for(let n of this.st)n.vx+=t*62e-7*Math.sin(n.x*.011+a*1.6),n.vz+=t*5e-6*Math.cos(n.x*.017+a)}update(e){let t=qe((this.c.v+this.c.H-this.top)/this.c.H);if(t!==this.pr0&&(this.pr0=t,this.live=1),!this.live)return!1;let a=0;for(let n of this.st){let s=aa(0,1,qe((t-.3-n.dl*.16)/.42)),r=n.a*(1-s);n.vo+=((r-n.o)*46-n.vo*9.5)*e,n.o+=n.vo*e;let o=n.f*n.f;n.vx+=(-n.ax*o*1.6-n.vx*1.9)*e,n.vz+=(-n.az*o*1.6-n.vz*1.9)*e,n.ax+=n.vx*e,n.az+=n.vz*e,a=Math.max(a,Math.abs(n.vx)*6+Math.abs(n.vz)*6+Math.abs(n.ax)+Math.abs(n.az)+Math.abs(n.vo)*.02+Math.abs(r-n.o)*.02)}for(let n of this.ho)n.vy+=(-n.dy*2.2-n.vy*1.5)*e,n.dy+=n.vy*e,a=Math.max(a,(Math.abs(n.vy)+Math.abs(n.dy))*.06);return a<.004&&(this.live=0),!0}pose(){let e=this.o,t=this.im.instanceMatrix.array,a=this.th.instanceMatrix.array;for(let n=0;n<this.N;n++){let s=this.ho[n],r=this.st[s.s],o=s.y+r.o+19,c=Math.sin(r.ax),h=Math.sin(r.az),d=Math.cos(r.ax)*Math.cos(r.az),p=s.y+r.o>14;e.position.set(r.x+c*o,-19-d*(o-38),r.z+h*o),e.rotation.set(r.az,s.yaw+s.dy,r.ax,"ZXY"),e.scale.setScalar(p?s.sc:1e-4),e.updateMatrix(),e.matrix.toArray(t,n*16)}this.st.forEach((n,s)=>{let r=n.hs.at(-1).y+n.o-8;e.position.set(n.x,-19,n.z),e.rotation.set(n.az,0,n.ax,"ZXY"),e.scale.set(.75,Math.max(1,r),.75),e.updateMatrix(),e.matrix.toArray(a,s*16)}),this.im.instanceMatrix.needsUpdate=this.th.instanceMatrix.needsUpdate=!0}sync(){}},ax=i=>()=>{i|=0,i=i+1831565813|0;let e=Math.imul(i^i>>>15,1|i);return e=e+Math.imul(e^e>>>7,61|e)^e,((e^e>>>14)>>>0)/4294967296},uc=class extends ea{constructor(e,t){super(e,t,{cords:8,arms:0})}async init(){let e=this.w,t=[-560,-292,-14,262,536],a=[150,84,172,100,158];for(let c=0;c<5;c++){let h=kt("star",1.62,1,0,a[c],{yaw:[-.2,.16,-.1,.2,-.16][c],cYaw:.5});await Di(h),e.hang(h,t[c],-64,120),this.pin(t[c],-64,120),e.loads.at(-1).pr=80}await this.loads(),this.uh={value:0};let n=e.loads[4],s=this.objs.get(n).children[0],o=(await Jn("star")).m.clone();o.userData={},Gt(o,{key:"half",uniforms:{uHf:this.uh},vh:"varying float vX;",vb:"vX=position.x;",fh:"varying float vX; uniform float uHf;",fc:"float hf=uHf*step(0.,vX); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.004,.040,.055),hf);",fr:"metalnessFactor=0.;".replace("metalnessFactor=0.;","")+"roughnessFactor=mix(roughnessFactor,.55,uHf*step(0.,vX));"}),s.material=o,this.pr=Wa("#pl .pr"),this.pr.forEach((c,h)=>c.firstElementChild.addEventListener("click",()=>this.show(h))),this.show(0,!0)}show(e,t){this.i=e,this.pr.forEach((n,s)=>{n.classList.toggle("on",s===e),n.firstElementChild.setAttribute("aria-expanded",String(s===e))});let a=+this.pr[e].dataset.r;this.uh.value=a===4.5?1:0,this.w.loads.forEach((n,s)=>{let r=a>s,o=[-.2,.16,-.1,.2,-.16][s];n.yaw0=r?o:Math.PI/2+o*.3,t||(n.yawV+=r?4.2-s*.3:2.2)}),this.w.wake(),this.c.kick()}},bc=class extends ea{constructor(e,t){super(e,t,{cords:4,arms:0,cordCol:ya[1],cordR:1.7})}async init(){let e=kt("plumb",2.05,3,0,470,{yaw:.4});await Di(e),this.w.hang(e,-262,-62,150),this.pin(-262,-62,150),this.w.loads[0].pr=100,await this.loads(),Wa("#faq .qa").forEach((t,a)=>t.firstElementChild.addEventListener("click",()=>{let n=!t.classList.contains("on");Wa("#faq .qa").forEach(r=>{r.classList.remove("on"),r.firstElementChild.setAttribute("aria-expanded","false")}),n&&(t.classList.add("on"),t.firstElementChild.setAttribute("aria-expanded","true"));let s=this.w.loads[0];s.p.vx+=190,s.yawV+=3,this.w.wake()}))}},pc=class extends ea{constructor(e,t){super(e,t,{cords:6,arms:0,cordCol:ya[2],cordR:1.5})}async init(){let e=this.w;this.o_=await ks("handle"),this.o_.scale.setScalar(1.35),this.add(this.o_),e.hang({load:0,own:1,m:2,r:0,cord:214,off:84},392,-84,160),this.pin(392,-84,160);let t=this.L=e.loads[0];t.pr=120,this.cl=298,t.cord.off=0,t.cord.len=this.cl,t.cord.hide=!0,this.open=0,this.tar=0,this.objs.set(t,this.o_),e.damp=1.1,this.c.$("#endCta").addEventListener("pointerenter",()=>{t.p.vy-=260,t.yawV+=1.2,e.wake()});let n=this.gh=new ea(this.c,this.el,{cords:20,arms:8,cordR:1.5,armR:4.2});n.lv=1;let s=.92,r={arm:330,cord:90,h:30,yaw:-.1,kids:[{arm:250,cord:66,h:24,yaw:.16,kids:[kt("umbrella",.86,2.1,0,30),{arm:196,cord:96,h:20,yaw:-.2,kids:[kt("acorn",1.05,.9,0,50),kt("bootie",1,1,0,86)]}]},{arm:262,cord:44,h:24,yaw:-.16,kids:[{arm:206,cord:84,h:20,yaw:.2,kids:[kt("bobber",.95,.8,0,70),kt("rings",1,.7,0,40)]},kt("house",1.1,1.7,0,60)]}]},o=c=>{c.kids?(c.arm*=s,c.h*=s,c.kids.forEach(o)):c.s*=s,c.cord*=s};o(r),await Di(r),n.w.damp=.8,n.w.lev=2,n.w.hang(r,-560,-352,250),await n.loads(),n.g.traverse(c=>{c.isMesh&&(c.userData.ghost=!0,c.frustumCulled=!1)}),this.g.add(n.g),n.g.visible=!0}pose(){super.pose(),this.gh.pose()}sync(){super.sync(),this.gh.sync()}gust(e){super.gust(e),this.gh.gust(e*.8)}breeze(e,t,a,n){super.breeze(e,t,a,n);let s=this.gh.w;for(let r of s.loads){let o=this.proj(r.p.x+.868*r.p.z,r.p.y-.806*r.p.z,0),c=130*this.c.s,h=Math.hypot(o.x-e,o.y-t);if(h<c){let d=(1-h/c)*r.p.m;r.p.fx+=qe(a,-900,900)*d*1.1,r.p.fy+=qe(n,-900,900)*d*.3,r.tw=(r.tw||0)+qe(a,-900,900)*.009*(1-h/c),s.wake()}}}take(e,t){super.take(e,t),this.tk=performance.now(),this.pull=0,this.o0=this.tar,this.o1=this.open<.5?1:.03}release(e){super.release(e);let t=this.pull<12&&performance.now()-this.tk<280;t&&(e.p.vy-=640),(t||this.pull>46)&&(this.man=this.o1,this.my=this.c.v),this.pull=0,this.w.wake()}drag(e,t,a){super.drag(e,t,a*.3)}update(e){let t=this.L,a=this.w,n=this.c,s=qe((n.v+n.H-this.top)/n.H,0,2),r=aa(.42,1.52,s)*.97+.03;this.man!==void 0&&!t.goal&&Math.abs(n.v-this.my)>240*n.s&&(this.man=void 0),this.tar=t.goal?Lt(this.o0,this.o1,qe(this.pull/84)):this.man??r;let o=this.cl+74*this.open;t.goal?(this.pull=qe(-84-t.goal.y-this.cl-74*this.o0,0,130),t.cord.len=qe(-84-t.goal.y,o,o+120)):t.cord.len+=(o-t.cord.len)*(1-Math.exp(-e*9));let c=this.tar-this.open,h=Math.abs(c)>8e-4;h&&(this.open+=c*(1-Math.exp(-e*(this.man!==void 0?4:7))),a.wake()),xt.uOpen.value!==this.open&&(xt.uOpen.value=this.open,h=!0);let d=this.gh.w.step(e);return a.step(e)||h||d}extra(){let e=this.L,t=e.up,a=e.p.x+t.x*84,n=e.p.y+t.y*84,s=e.p.z+t.z*84;this.cords.add(e.from.x,e.from.y,e.from.z,a,n,s,0,this.cr,this.cc);let r=this.o_.quaternion;for(let o of[-1,1])Ut.set(o*104,14,0).applyQuaternion(r),this.cords.add(a,n,s,e.p.x+Ut.x,e.p.y+Ut.y,e.p.z+Ut.z,0,this.cr*.9,this.cc)}};var qa=i=>window.__lg&&__lg.push(["@"+i,Math.round(performance.now()-(window.__t0||0))]),wf=window.__A||{},hn=new URLSearchParams(location.search),Kn=hn.has("dev"),Us=i=>document.querySelector(i),Te={st:null,W:0,H:0,s:1,v:0,y:0,D:1,A:wf,$:Us,DEV:Kn,q:hn,dirty:!0},nx=[["hero",sc,"#F8F6F2"],["services",rc,"#F8F6F2"],["more",oc,"#FF6B1A"],["fee",cc,"#00303C"],["pricing",hc,"#F8F6F2"],["how",lc,"#F1ECE3"],["advisors",dc,"#F8F6F2"],["homes",fc,"#00303C"],["press",uc,"#F8F6F2"],["faq",bc,"#F8F6F2"],["end",pc,"#00303C"]];function ix(i){let e=new Ge(.535,.59,.675),t=new $a,a=(r,o,c,h,d,p,u,l)=>{let b=new ct(new ga(p,u,l),new xi({color:new Ge(r).multiplyScalar(o).multiply(e)}));return b.position.set(c,h,d),t.add(b),b};a("#cfc8bc",.5,0,0,4,20,12,24).material.side=Wt;for(let r of[1.6,4.6,7.6])a("#fff1dc",13,-9.8,1.6,r,.1,7,2.5),a("#6b6256",.5,-9.7,1.6,r,.12,.22,2.6);return a("#dfeaff",2.4,1,5.9,6,9,.1,6),a("#6a4d33",.42,0,-5.9,4,20,.1,24),a("#16262c",.35,9.8,-.5,6,.1,8,9),a("#2a2622",.3,2,-1,15.6,9,8,.2),a("#fff6ea",2.2,-4,1.5,15.7,3,6,.2),new ki(i).fromScene(t,.012,.1,60).texture}(async()=>{"scrollRestoration"in history&&(history.scrollRestoration="manual"),Kn||window.scrollTo(0,0),hn.has("bench")&&(window.__lg=[]);let i;try{i=Te.st=new Yo(Us("#gl"))}catch{document.documentElement.classList.add("no-gl");return}qa("stage"),window.C=Te,window.U=xt;let e=Te.painter=new $o(i),t=Te.sc=new Qo,a=Us("#hdr"),n=0,[s]=await Promise.all([sn(wf.plaster,!1,!0),document.fonts.load("300 40px Ivy"),document.fonts.load("italic 400 40px Ivy"),document.fonts.load("400 20px Proxima"),document.fonts.load("600 20px Proxima"),document.fonts.load("700 20px Proxima")]);xt.uPl.value=s,qa("fonts");let r=Wn();i.depthMat=i.idepthMat=r.depthMat,i.maskMat=i.imaskMat=r.maskMat,i.scene.environment=ix(i.r),qa("room");let o=Te.S=nx.map(([k,N,G])=>{let j=new N(Te,Us("#"+k));return j.col=G,j.id=k,j}),c=[],h=k=>{let N=k;for(let G of c)N-=Math.min(Math.max(k-G.top,0),G.len);return N};Te.real=k=>{let N=Us("#"+k);return N?N.offsetTop:0};let d=()=>{let k=Te.W=document.documentElement.clientWidth,N=Te.H=innerHeight,G=Te.s=Kn&&+hn.get("s")||Math.max(.5,Math.min(k/1512,N/827));document.documentElement.style.fontSize=10*G+"px",xt.uS.value=G;let j=devicePixelRatio||1,W=Kn?+(hn.get("dpr")||1):Math.min(2,j,j*Math.min(1,screen.width/k));i.resize(k,N,W*(Te.q_||1)),Te.D=i.D,c=[];let te=0;Te.tall=0;for(let he of o){let X=he.el,ne=X.offsetTop,K=X.offsetHeight;if(he.rtop=ne,he.top=ne-te,he.off0=te,he.hs=0,X.classList.contains("pin")){let le=X.firstElementChild,$=le.offsetHeight,ue=parseFloat(getComputedStyle(le).top)||0,Ue=K-$;he.rtop=ne-ue,c.push({top:he.rtop,len:Ue}),he.len=Ue,te+=Ue,he.h=he.hs=$,$<N-1&&(Te.tall=1)}else he.h=K,he.len=0}Te.v=h(Te.y=window.scrollY);let ce=0;xt.uPc.value.forEach(he=>he.set(1,1,1,1e9));for(let he of o)ce&&he.col===o[o.indexOf(he)-1].col||(xt.uPc.value[ce].set(...va(he.col).toArray(),ce?he.top:-1e6),xt.uPg.value[ce].set(he.id==="end"?2:he.col==="#00303C"?.74:he.col==="#FF6B1A"?.62:.56,0,.3,0),ce++);for(let he of o)he.layout();e.build(he=>o.find(ne=>ne.el===he.closest("section")).top),Te.dirty=!0};await document.fonts.ready,d(),qa("layout");let p=i.prepPage(),u;addEventListener("resize",()=>{clearTimeout(u),u=setTimeout(d,60)});let l=()=>{if(!(!Te.tall&&!Te.held)){Te.held=Te.tall;for(let k of o){let N=k.len?Math.min(Math.max(Te.y-k.rtop,0),k.len):0,G=Te.tall?Math.round(Te.y-Te.v-k.off0-N):0;G!==(k.sh_||0)&&(k.sh_=G,k.el.style.transform=G?`translateY(${G}px)`:"")}}};Te.relayout=d,Te.kick=()=>{Te.dirty=!0},await Promise.all(o.slice(0,Kn?99:1).map(k=>k.init())),qa("hero init");for(let k of o.slice(0,Kn?99:1))k.ready=!0,k.layout();qa("settle");let b=k=>{k.p=k.len?Math.min(1,Math.max(0,(Te.y-k.rtop)/k.len)):Math.min(1,Math.max(0,(Te.v+Te.H-k.top)/(Te.H+k.h)))},g=k=>{let N=!1;for(let G of o){let j=!!G.ready&&G.near(Te.v);G.g.visible=j,j&&(b(G),G.gust(t.v),G.update(k)&&(N=!0))}return e.cull(Te.v,Te.H),N};if(Kn){if(window.__go=(k,N=60,G=1/60)=>{let j=Te.y;for(let W=1;W<=N;W++)Te.y=j+(k-j)*Math.min(1,W/Math.max(1,N*.4)),Te.v=h(Te.y),g(G);window.scrollTo(0,k),Te.y=k,Te.v=h(k),l(),g(G);for(let W of o)W.g.visible&&(W.pose(),W.sync(),W.after&&W.after());if(i.render(Te.v),window.__acc)for(let W=0;W<20;W++)i.still(Te.v);return S(),document.documentElement.scrollHeight},window.__step=(k,N=1/60)=>{Te.y=k,Te.v=h(k),g(N)},Te.y=0,Te.v=0,+(hn.get("y")||0)<2e3)for(let k=0;k<130;k++)g(1/60);__go(+(hn.get("y")||0),+(hn.get("n")||60)),document.documentElement.classList.add("ready"),window.__ready=1,document.documentElement.classList.add("painted");return}let f={x:0,y:0,vx:0,vy:0,t:0},m=null,M=null,w=k=>{f.x=k.clientX,f.y=k.clientY},x=()=>{for(let k of o)if(k.g.visible){let N=k.pick(f.x,f.y);if(N)return[k,N]}return null};addEventListener("pointermove",k=>{let N=performance.now(),G=Math.max(8,N-f.t)/1e3,j=(k.clientX-f.x)/G,W=(k.clientY-f.y)/G;if(f.vx+=(j-f.vx)*.5,f.vy+=(W-f.vy)*.5,f.t=N,w(k),m){M.drag(m,f,j);return}if(k.pointerType!=="mouse")return;let te=!1;for(let he of o)he.g.visible&&(he.breeze(f.x,f.y,f.vx,f.vy),he.hover&&he.hover(f.x,f.y));te=!!(!k.target.closest("a,button")&&x()),document.body.classList.toggle("grab",te)},{passive:!0}),addEventListener("pointerdown",k=>{if(k.button||k.target.closest("a,button"))return;w(k);let N=x();N&&([M,m]=N,M.take(m,f),document.body.classList.add("grabbing"),k.pointerType==="mouse"&&k.preventDefault())});let y=()=>{m&&(M.release(m,f),m=null,document.body.classList.remove("grabbing"))};addEventListener("pointerup",y),addEventListener("pointercancel",y),addEventListener("blur",y),document.querySelectorAll('a[href^="#"]').forEach(k=>k.addEventListener("click",N=>{let G=k.getAttribute("href").slice(1);N.preventDefault(),t.to(G==="top"?0:Te.real(G))}));let _=performance.now(),v=0;function S(){let k=Te.y;k<40?(a.className="",n=k):k>n+6?(a.className="hide",n=k):k<n-6&&(a.className="solid",n=k)}Te.hdr=S;let R=!1,T=k=>{requestAnimationFrame(T);let N=performance.now();i.pace(k-_,R);let G=Math.min(.04,(k-_)/1e3);_=k,R=!1;let j=t.step(G)||t.y!==Te.y;(j||Te.dirty)&&(Te.y=t.y,Te.v=h(Te.y),l(),S());let W=g(G);if(j||W||Te.dirty){for(let te of o)te.g.visible&&(te.pose(),te.sync(),te.after&&te.after());i.render(Te.v),R=!0,Te.f1||(Te.f1=1,qa("frame 1")),v=0,Te.dirty=!1,Te.cpu=performance.now()-N}else++v>3&&Te.st.nAcc<20&&i.still(Te.v)},I,D=new Promise(k=>{I=k}),P=new MessageChannel,L=()=>new Promise(k=>{P.port1.onmessage=()=>k(),P.port2.postMessage(0)}),B=()=>Te.open?new Promise(k=>window.requestIdleCallback?requestIdleCallback(()=>k(),{timeout:60}):setTimeout(k,12)):L();for(let k of["wheel","pointerdown","keydown","touchstart","scroll"])addEventListener(k,()=>I(),{once:!0,passive:!0});setTimeout(()=>I(),Math.max(0,2600-performance.now()+(window.__t0||0))),g(1/60);for(let k of o)k.g.visible&&(k.pose(),k.sync(),k.after&&k.after());await i.warm(o[0].g,B),i.render(Te.v),qa("hero frame"),D.then(()=>{qa("open"),Te.open=!0,Te.dirty=!0,_=performance.now(),requestAnimationFrame(T),requestAnimationFrame(()=>{document.documentElement.classList.add("ready"),setTimeout(()=>{document.documentElement.classList.add("painted"),o[0].go=!0},520)})});for(let k of o.slice(1))try{let N=performance.now();await k.init(),window.__lg&&__lg.push(["INIT "+k.id,Math.round(performance.now()-N)]),k.layout(),await i.warm(k.g,B),k.ready=!0,Te.dirty=!0}catch(N){console.error(k.id,N)}await i.warmText(B),qa("all"),I(),window.__loaded=Math.round(performance.now()),hn.has("bench")&&(window.__runBench=async(k=1800)=>{let N={},G=document.documentElement.scrollHeight-innerHeight,j=0,W=performance.now();return window.scrollTo(0,0),t.y=t.t=0,await new Promise(te=>setTimeout(te,600)),W=performance.now(),new Promise(te=>{let ce=he=>{let X=he-W;W=he,j+=k*Math.min(X,50)/1e3;let ne=o.filter(K=>K.rtop<=j+innerHeight/2).at(-1);if((N[ne.id]=N[ne.id]||[]).push([X,Te.cpu||0]),j>=G){let K={};for(let le in N){let $=N[le].map(Ue=>Ue[0]).sort((Ue,Ie)=>Ue-Ie),ue=N[le].map(Ue=>Ue[1]).sort((Ue,Ie)=>Ue-Ie);K[le]={n:$.length,avg:+($.reduce((Ue,Ie)=>Ue+Ie,0)/$.length).toFixed(1),p50:+$[$.length>>1].toFixed(1),p95:+$[Math.floor($.length*.95)].toFixed(1),max:+$.at(-1).toFixed(0),cpu:+ue[ue.length>>1].toFixed(1),cpu95:+ue[Math.floor(ue.length*.95)].toFixed(1)}}window.__bench=K,te(K);return}window.scrollTo(0,j),requestAnimationFrame(ce)};requestAnimationFrame(ce)})})})();})();
