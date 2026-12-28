(()=>{var rd=0,mh=1,od=2;var Rs=1,cd=2,Di=3,Qa=0,na=1,Dt=2,pn=0,Li=1,gh=2,xh=3,vh=4,ia=5;var sa=100,hd=101,ld=102,dd=103,lo=104,Pn=200,Bt=201,fd=202,ud=203,yh=204,zi=205,bd=206,pd=207,md=208,gd=209,xd=210,vd=211,yd=212,Is=213,Cs=214,Er=0,Tr=1,Rr=2,Si=3,Ir=4,Cr=5,kr=6,Pr=7,Mh=0,Md=1,_d=2,Ea=0,_h=1,wh=2,Sh=3,Ah=4,Eh=5,Th=6,Rh=7;var Ih=300,mn=301,Nn=302,$n=303,ks=304,Va=1e3,Ha=1001,Ai=1002,vt=1003,fo=1004;var Ch=1005;var At=1006,wd=1007;var ga=1008;var ca=1009,kh=1010,Ph=1011,Ui=1012,uo=1013,xa=1014,va=1015,ha=1016,bo=1017,po=1018,ei=1020,Nh=35902,Fh=35899,Dh=1021,Lh=1022,la=1023,Wa=1026,$a=1027,mo=1028,go=1029,Fn=1030,xo=1031;var vo=1033,Ps=33776,Ns=33777,Fs=33778,Ds=33779,yo=35840,Mo=35841,_o=35842,wo=35843,So=36196,Ao=37492,Eo=37496,To=37488,Ro=37489,Ls=37490,Io=37491,Co=37808,ko=37809,Po=37810,No=37811,Fo=37812,Do=37813,Lo=37814,zo=37815,Uo=37816,Oo=37817,Bo=37818,jo=37819,Go=37820,Ho=37821,Vo=36492,Wo=36494,qo=36495,Xo=36283,Jo=36284,zs=36285,Ko=36286;var ss=2300,Nr=2301,Sr=2302,sh=2303,rh=2400,oh=2401,ch=2402;var Sd=3200;var Yo=0,Ad=1,Kt="",Xt="srgb",Xn="srgb-linear",rs="linear",bt="srgb";var Ar=7680;var Ed=519,Td=512,Rd=513,Id=514,Us=515,Cd=516,kd=517,zh=518,Uh=519,Pd=35044,ti=35048;var za="300 es",_a=2e3,Ei=2001;function su(i){for(let e=i.length-1;e>=0;--e)if(i[e]>=65535)return!0;return!1}var ru={Int8Array,Uint8Array,Uint8ClampedArray,Int16Array,Uint16Array,Int32Array,Uint32Array,Float32Array,Float64Array};typeof Float16Array<"u"&&(ru.Float16Array=Float16Array);function ou(i){return ArrayBuffer.isView(i)&&!(i instanceof DataView)}function os(i){return document.createElementNS("http://www.w3.org/1999/xhtml",i)}function Nd(){let i=os("canvas");return i.style.display="block",i}var El={},Ti=null;function Oh(...i){let e="THREE."+i.shift();Ti?Ti("log",e,...i):console.log(e,...i)}function Fd(i){let e=i[0];if(typeof e=="string"&&e.startsWith("TSL:")){let t=i[1];t&&t.isStackTrace?i[0]+=" "+t.getLocation():i[1]='Stack trace not available. Enable "THREE.Node.captureStackTrace" to capture stack traces.'}return i}function We(...i){i=Fd(i);let e="THREE."+i.shift();if(Ti)Ti("warn",e,...i);else{let t=i[0];t&&t.isStackTrace?console.warn(t.getError(e)):console.warn(e,...i)}}function He(...i){i=Fd(i);let e="THREE."+i.shift();if(Ti)Ti("error",e,...i);else{let t=i[0];t&&t.isStackTrace?console.error(t.getError(e)):console.error(e,...i)}}function wa(...i){let e=i.join(" ");e in El||(El[e]=!0,We(...i))}function Dd(i,e,t){return new Promise(function(a,n){function s(){switch(i.clientWaitSync(e,i.SYNC_FLUSH_COMMANDS_BIT,0)){case i.WAIT_FAILED:n();break;case i.TIMEOUT_EXPIRED:setTimeout(s,t);break;default:a()}}setTimeout(s,t)})}var Ld={[Er]:Er,[Rr]:kr,[Ir]:Ir,[Si]:Cr,[Tr]:Tr,[kr]:Rr,[Pr]:Pr,[Cr]:Si},qa=class{addEventListener(e,t){this._listeners===void 0&&(this._listeners={});let a=this._listeners;a[e]===void 0&&(a[e]=[]),a[e].indexOf(t)===-1&&a[e].push(t)}hasEventListener(e,t){let a=this._listeners;return a===void 0?!1:a[e]!==void 0&&a[e].indexOf(t)!==-1}removeEventListener(e,t){let a=this._listeners;if(a===void 0)return;let n=a[e];if(n!==void 0){let s=n.indexOf(t);s!==-1&&n.splice(s,1)}}dispatchEvent(e){let t=this._listeners;if(t===void 0)return;let a=t[e.type];if(a!==void 0){e.target=this;let n=a.slice(0);for(let s=0,r=n.length;s<r;s++)n[s].call(this,e);e.target=null}}},Qt=["00","01","02","03","04","05","06","07","08","09","0a","0b","0c","0d","0e","0f","10","11","12","13","14","15","16","17","18","19","1a","1b","1c","1d","1e","1f","20","21","22","23","24","25","26","27","28","29","2a","2b","2c","2d","2e","2f","30","31","32","33","34","35","36","37","38","39","3a","3b","3c","3d","3e","3f","40","41","42","43","44","45","46","47","48","49","4a","4b","4c","4d","4e","4f","50","51","52","53","54","55","56","57","58","59","5a","5b","5c","5d","5e","5f","60","61","62","63","64","65","66","67","68","69","6a","6b","6c","6d","6e","6f","70","71","72","73","74","75","76","77","78","79","7a","7b","7c","7d","7e","7f","80","81","82","83","84","85","86","87","88","89","8a","8b","8c","8d","8e","8f","90","91","92","93","94","95","96","97","98","99","9a","9b","9c","9d","9e","9f","a0","a1","a2","a3","a4","a5","a6","a7","a8","a9","aa","ab","ac","ad","ae","af","b0","b1","b2","b3","b4","b5","b6","b7","b8","b9","ba","bb","bc","bd","be","bf","c0","c1","c2","c3","c4","c5","c6","c7","c8","c9","ca","cb","cc","cd","ce","cf","d0","d1","d2","d3","d4","d5","d6","d7","d8","d9","da","db","dc","dd","de","df","e0","e1","e2","e3","e4","e5","e6","e7","e8","e9","ea","eb","ec","ed","ee","ef","f0","f1","f2","f3","f4","f5","f6","f7","f8","f9","fa","fb","fc","fd","fe","ff"];var Pc=Math.PI/180,Fr=180/Math.PI;function Oi(){let i=Math.random()*4294967295|0,e=Math.random()*4294967295|0,t=Math.random()*4294967295|0,a=Math.random()*4294967295|0;return(Qt[i&255]+Qt[i>>8&255]+Qt[i>>16&255]+Qt[i>>24&255]+"-"+Qt[e&255]+Qt[e>>8&255]+"-"+Qt[e>>16&15|64]+Qt[e>>24&255]+"-"+Qt[t&63|128]+Qt[t>>8&255]+"-"+Qt[t>>16&255]+Qt[t>>24&255]+Qt[a&255]+Qt[a>>8&255]+Qt[a>>16&255]+Qt[a>>24&255]).toLowerCase()}function tt(i,e,t){return Math.max(e,Math.min(t,i))}function cu(i,e){return(i%e+e)%e}function Nc(i,e,t){return(1-t)*i+t*e}function Zo(i){return Math.pow(2,Math.floor(Math.log2(i)))}function Bh(i){switch(i.constructor){case Uint32Array:return 4294967295;case Uint16Array:return 65535;case Uint8Array:case Uint8ClampedArray:return 255;case Int32Array:return 2147483647;case Int16Array:return 32767;case Int8Array:return 127;default:return}}function hu(i,e){if(e.constructor===Float32Array||typeof Float16Array<"u"&&e.constructor===Float16Array)return i;let t=Bh(e);if(t===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.max(i/t,-1)}function lu(i,e){if(e.constructor===Float32Array||typeof Float16Array<"u"&&e.constructor===Float16Array)return i;let t=Bh(e);if(t===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.round(i*t)}var se=class{static{this.prototype.isVector2=!0}constructor(e=0,t=0){this.x=e,this.y=t}get width(){return this.x}set width(e){this.x=e}get height(){return this.y}set height(e){this.y=e}set(e,t){return this.x=e,this.y=t,this}setScalar(e){return this.x=e,this.y=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;default:throw new Error("THREE.Vector2: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;default:throw new Error("THREE.Vector2: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y)}copy(e){return this.x=e.x,this.y=e.y,this}add(e){return this.x+=e.x,this.y+=e.y,this}addScalar(e){return this.x+=e,this.y+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this}subScalar(e){return this.x-=e,this.y-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this}multiply(e){return this.x*=e.x,this.y*=e.y,this}multiplyScalar(e){return this.x*=e,this.y*=e,this}divide(e){return this.x/=e.x,this.y/=e.y,this}divideScalar(e){return this.multiplyScalar(1/e)}applyMatrix3(e){let t=this.x,a=this.y,n=e.elements;return this.x=n[0]*t+n[3]*a+n[6],this.y=n[1]*t+n[4]*a+n[7],this}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this}clamp(e,t){return this.x=tt(this.x,e.x,t.x),this.y=tt(this.y,e.y,t.y),this}clampScalar(e,t){return this.x=tt(this.x,e,t),this.y=tt(this.y,e,t),this}clampLength(e,t){let a=this.length();return this.divideScalar(a||1).multiplyScalar(tt(a,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this}negate(){return this.x=-this.x,this.y=-this.y,this}dot(e){return this.x*e.x+this.y*e.y}cross(e){return this.x*e.y-this.y*e.x}lengthSq(){return this.x*this.x+this.y*this.y}length(){return Math.sqrt(this.x*this.x+this.y*this.y)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)}normalize(){return this.divideScalar(this.length()||1)}angle(){return Math.atan2(-this.y,-this.x)+Math.PI}angleTo(e){let t=Math.sqrt(this.lengthSq()*e.lengthSq());if(t===0)return Math.PI/2;let a=this.dot(e)/t;return Math.acos(tt(a,-1,1))}distanceTo(e){return Math.sqrt(this.distanceToSquared(e))}distanceToSquared(e){let t=this.x-e.x,a=this.y-e.y;return t*t+a*a}manhattanDistanceTo(e){return Math.abs(this.x-e.x)+Math.abs(this.y-e.y)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this}lerpVectors(e,t,a){return this.x=e.x+(t.x-e.x)*a,this.y=e.y+(t.y-e.y)*a,this}equals(e){return e.x===this.x&&e.y===this.y}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this}rotateAround(e,t){let a=Math.cos(t),n=Math.sin(t),s=this.x-e.x,r=this.y-e.y;return this.x=s*a-r*n+e.x,this.y=s*n+r*a+e.y,this}random(){return this.x=Math.random(),this.y=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y}},Wt=class{constructor(e=0,t=0,a=0,n=1){this.isQuaternion=!0,this._x=e,this._y=t,this._z=a,this._w=n}static slerpFlat(e,t,a,n,s,r,c){let o=a[n+0],h=a[n+1],d=a[n+2],b=a[n+3],m=s[r+0],u=s[r+1],p=s[r+2],g=s[r+3];if(b!==g||o!==m||h!==u||d!==p){let f=o*m+h*u+d*p+b*g;f<0&&(m=-m,u=-u,p=-p,g=-g,f=-f);let l=1-c;if(f<.9995){let y=Math.acos(f),_=Math.sin(y);l=Math.sin(l*y)/_,c=Math.sin(c*y)/_,o=o*l+m*c,h=h*l+u*c,d=d*l+p*c,b=b*l+g*c}else{o=o*l+m*c,h=h*l+u*c,d=d*l+p*c,b=b*l+g*c;let y=1/Math.sqrt(o*o+h*h+d*d+b*b);o*=y,h*=y,d*=y,b*=y}}e[t]=o,e[t+1]=h,e[t+2]=d,e[t+3]=b}static multiplyQuaternionsFlat(e,t,a,n,s,r){let c=a[n],o=a[n+1],h=a[n+2],d=a[n+3],b=s[r],m=s[r+1],u=s[r+2],p=s[r+3];return e[t]=c*p+d*b+o*u-h*m,e[t+1]=o*p+d*m+h*b-c*u,e[t+2]=h*p+d*u+c*m-o*b,e[t+3]=d*p-c*b-o*m-h*u,e}get x(){return this._x}set x(e){this._x=e,this._onChangeCallback()}get y(){return this._y}set y(e){this._y=e,this._onChangeCallback()}get z(){return this._z}set z(e){this._z=e,this._onChangeCallback()}get w(){return this._w}set w(e){this._w=e,this._onChangeCallback()}set(e,t,a,n){return this._x=e,this._y=t,this._z=a,this._w=n,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._w)}copy(e){return this._x=e.x,this._y=e.y,this._z=e.z,this._w=e.w,this._onChangeCallback(),this}setFromEuler(e,t=!0){let a=e._x,n=e._y,s=e._z,r=e._order,c=Math.cos,o=Math.sin,h=c(a/2),d=c(n/2),b=c(s/2),m=o(a/2),u=o(n/2),p=o(s/2);switch(r){case"XYZ":this._x=m*d*b+h*u*p,this._y=h*u*b-m*d*p,this._z=h*d*p+m*u*b,this._w=h*d*b-m*u*p;break;case"YXZ":this._x=m*d*b+h*u*p,this._y=h*u*b-m*d*p,this._z=h*d*p-m*u*b,this._w=h*d*b+m*u*p;break;case"ZXY":this._x=m*d*b-h*u*p,this._y=h*u*b+m*d*p,this._z=h*d*p+m*u*b,this._w=h*d*b-m*u*p;break;case"ZYX":this._x=m*d*b-h*u*p,this._y=h*u*b+m*d*p,this._z=h*d*p-m*u*b,this._w=h*d*b+m*u*p;break;case"YZX":this._x=m*d*b+h*u*p,this._y=h*u*b+m*d*p,this._z=h*d*p-m*u*b,this._w=h*d*b-m*u*p;break;case"XZY":this._x=m*d*b-h*u*p,this._y=h*u*b-m*d*p,this._z=h*d*p+m*u*b,this._w=h*d*b+m*u*p;break;default:We("Quaternion: .setFromEuler() encountered an unknown order: "+r)}return t===!0&&this._onChangeCallback(),this}setFromAxisAngle(e,t){let a=t/2,n=Math.sin(a);return this._x=e.x*n,this._y=e.y*n,this._z=e.z*n,this._w=Math.cos(a),this._onChangeCallback(),this}setFromRotationMatrix(e){let t=e.elements,a=t[0],n=t[4],s=t[8],r=t[1],c=t[5],o=t[9],h=t[2],d=t[6],b=t[10],m=a+c+b;if(m>0){let u=.5/Math.sqrt(m+1);this._w=.25/u,this._x=(d-o)*u,this._y=(s-h)*u,this._z=(r-n)*u}else if(a>c&&a>b){let u=2*Math.sqrt(1+a-c-b);this._w=(d-o)/u,this._x=.25*u,this._y=(n+r)/u,this._z=(s+h)/u}else if(c>b){let u=2*Math.sqrt(1+c-a-b);this._w=(s-h)/u,this._x=(n+r)/u,this._y=.25*u,this._z=(o+d)/u}else{let u=2*Math.sqrt(1+b-a-c);this._w=(r-n)/u,this._x=(s+h)/u,this._y=(o+d)/u,this._z=.25*u}return this._onChangeCallback(),this}setFromUnitVectors(e,t){let a=e.dot(t)+1;return a<1e-8?(a=0,Math.abs(e.x)>Math.abs(e.z)?(this._x=-e.y,this._y=e.x,this._z=0,this._w=a):(this._x=0,this._y=-e.z,this._z=e.y,this._w=a)):(this._x=e.y*t.z-e.z*t.y,this._y=e.z*t.x-e.x*t.z,this._z=e.x*t.y-e.y*t.x,this._w=a),this.normalize()}angleTo(e){return 2*Math.acos(Math.abs(tt(this.dot(e),-1,1)))}rotateTowards(e,t){let a=this.angleTo(e);if(a===0)return this;let n=Math.min(1,t/a);return this.slerp(e,n),this}identity(){return this.set(0,0,0,1)}invert(){return this.conjugate()}conjugate(){return this._x*=-1,this._y*=-1,this._z*=-1,this._onChangeCallback(),this}dot(e){return this._x*e._x+this._y*e._y+this._z*e._z+this._w*e._w}lengthSq(){return this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w}length(){return Math.sqrt(this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w)}normalize(){let e=this.length();return e===0?(this._x=0,this._y=0,this._z=0,this._w=1):(e=1/e,this._x=this._x*e,this._y=this._y*e,this._z=this._z*e,this._w=this._w*e),this._onChangeCallback(),this}multiply(e){return this.multiplyQuaternions(this,e)}premultiply(e){return this.multiplyQuaternions(e,this)}multiplyQuaternions(e,t){let a=e._x,n=e._y,s=e._z,r=e._w,c=t._x,o=t._y,h=t._z,d=t._w;return this._x=a*d+r*c+n*h-s*o,this._y=n*d+r*o+s*c-a*h,this._z=s*d+r*h+a*o-n*c,this._w=r*d-a*c-n*o-s*h,this._onChangeCallback(),this}slerp(e,t){let a=e._x,n=e._y,s=e._z,r=e._w,c=this.dot(e);c<0&&(a=-a,n=-n,s=-s,r=-r,c=-c);let o=1-t;if(c<.9995){let h=Math.acos(c),d=Math.sin(h);o=Math.sin(o*h)/d,t=Math.sin(t*h)/d,this._x=this._x*o+a*t,this._y=this._y*o+n*t,this._z=this._z*o+s*t,this._w=this._w*o+r*t,this._onChangeCallback()}else this._x=this._x*o+a*t,this._y=this._y*o+n*t,this._z=this._z*o+s*t,this._w=this._w*o+r*t,this.normalize();return this}slerpQuaternions(e,t,a){return this.copy(e).slerp(t,a)}random(){let e=2*Math.PI*Math.random(),t=2*Math.PI*Math.random(),a=Math.random(),n=Math.sqrt(1-a),s=Math.sqrt(a);return this.set(n*Math.sin(e),n*Math.cos(e),s*Math.sin(t),s*Math.cos(t))}equals(e){return e._x===this._x&&e._y===this._y&&e._z===this._z&&e._w===this._w}fromArray(e,t=0){return this._x=e[t],this._y=e[t+1],this._z=e[t+2],this._w=e[t+3],this._onChangeCallback(),this}toArray(e=[],t=0){return e[t]=this._x,e[t+1]=this._y,e[t+2]=this._z,e[t+3]=this._w,e}fromBufferAttribute(e,t){return this._x=e.getX(t),this._y=e.getY(t),this._z=e.getZ(t),this._w=e.getW(t),this._onChangeCallback(),this}toJSON(){return this.toArray()}_onChange(e){return this._onChangeCallback=e,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._w}},O=class{static{this.prototype.isVector3=!0}constructor(e=0,t=0,a=0){this.x=e,this.y=t,this.z=a}set(e,t,a){return a===void 0&&(a=this.z),this.x=e,this.y=t,this.z=a,this}setScalar(e){return this.x=e,this.y=e,this.z=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setZ(e){return this.z=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;case 2:this.z=t;break;default:throw new Error("THREE.Vector3: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;case 2:return this.z;default:throw new Error("THREE.Vector3: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y,this.z)}copy(e){return this.x=e.x,this.y=e.y,this.z=e.z,this}add(e){return this.x+=e.x,this.y+=e.y,this.z+=e.z,this}addScalar(e){return this.x+=e,this.y+=e,this.z+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this.z=e.z+t.z,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this.z+=e.z*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this.z-=e.z,this}subScalar(e){return this.x-=e,this.y-=e,this.z-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this.z=e.z-t.z,this}multiply(e){return this.x*=e.x,this.y*=e.y,this.z*=e.z,this}multiplyScalar(e){return this.x*=e,this.y*=e,this.z*=e,this}multiplyVectors(e,t){return this.x=e.x*t.x,this.y=e.y*t.y,this.z=e.z*t.z,this}applyEuler(e){return this.applyQuaternion(Tl.setFromEuler(e))}applyAxisAngle(e,t){return this.applyQuaternion(Tl.setFromAxisAngle(e,t))}applyMatrix3(e){let t=this.x,a=this.y,n=this.z,s=e.elements;return this.x=s[0]*t+s[3]*a+s[6]*n,this.y=s[1]*t+s[4]*a+s[7]*n,this.z=s[2]*t+s[5]*a+s[8]*n,this}applyNormalMatrix(e){return this.applyMatrix3(e).normalize()}applyMatrix4(e){let t=this.x,a=this.y,n=this.z,s=e.elements,r=1/(s[3]*t+s[7]*a+s[11]*n+s[15]);return this.x=(s[0]*t+s[4]*a+s[8]*n+s[12])*r,this.y=(s[1]*t+s[5]*a+s[9]*n+s[13])*r,this.z=(s[2]*t+s[6]*a+s[10]*n+s[14])*r,this}applyQuaternion(e){let t=this.x,a=this.y,n=this.z,s=e.x,r=e.y,c=e.z,o=e.w,h=2*(r*n-c*a),d=2*(c*t-s*n),b=2*(s*a-r*t);return this.x=t+o*h+r*b-c*d,this.y=a+o*d+c*h-s*b,this.z=n+o*b+s*d-r*h,this}project(e){return this.applyMatrix4(e.matrixWorldInverse).applyMatrix4(e.projectionMatrix)}unproject(e){return this.applyMatrix4(e.projectionMatrixInverse).applyMatrix4(e.matrixWorld)}transformDirection(e){let t=this.x,a=this.y,n=this.z,s=e.elements;return this.x=s[0]*t+s[4]*a+s[8]*n,this.y=s[1]*t+s[5]*a+s[9]*n,this.z=s[2]*t+s[6]*a+s[10]*n,this.normalize()}divide(e){return this.x/=e.x,this.y/=e.y,this.z/=e.z,this}divideScalar(e){return this.multiplyScalar(1/e)}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this.z=Math.min(this.z,e.z),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this.z=Math.max(this.z,e.z),this}clamp(e,t){return this.x=tt(this.x,e.x,t.x),this.y=tt(this.y,e.y,t.y),this.z=tt(this.z,e.z,t.z),this}clampScalar(e,t){return this.x=tt(this.x,e,t),this.y=tt(this.y,e,t),this.z=tt(this.z,e,t),this}clampLength(e,t){let a=this.length();return this.divideScalar(a||1).multiplyScalar(tt(a,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this}dot(e){return this.x*e.x+this.y*e.y+this.z*e.z}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)}normalize(){return this.divideScalar(this.length()||1)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this.z+=(e.z-this.z)*t,this}lerpVectors(e,t,a){return this.x=e.x+(t.x-e.x)*a,this.y=e.y+(t.y-e.y)*a,this.z=e.z+(t.z-e.z)*a,this}cross(e){return this.crossVectors(this,e)}crossVectors(e,t){let a=e.x,n=e.y,s=e.z,r=t.x,c=t.y,o=t.z;return this.x=n*o-s*c,this.y=s*r-a*o,this.z=a*c-n*r,this}projectOnVector(e){let t=e.lengthSq();if(t===0)return this.set(0,0,0);let a=e.dot(this)/t;return this.copy(e).multiplyScalar(a)}projectOnPlane(e){return Fc.copy(this).projectOnVector(e),this.sub(Fc)}reflect(e){return this.sub(Fc.copy(e).multiplyScalar(2*this.dot(e)))}angleTo(e){let t=Math.sqrt(this.lengthSq()*e.lengthSq());if(t===0)return Math.PI/2;let a=this.dot(e)/t;return Math.acos(tt(a,-1,1))}distanceTo(e){return Math.sqrt(this.distanceToSquared(e))}distanceToSquared(e){let t=this.x-e.x,a=this.y-e.y,n=this.z-e.z;return t*t+a*a+n*n}manhattanDistanceTo(e){return Math.abs(this.x-e.x)+Math.abs(this.y-e.y)+Math.abs(this.z-e.z)}setFromSpherical(e){return this.setFromSphericalCoords(e.radius,e.phi,e.theta)}setFromSphericalCoords(e,t,a){let n=Math.sin(t)*e;return this.x=n*Math.sin(a),this.y=Math.cos(t)*e,this.z=n*Math.cos(a),this}setFromCylindrical(e){return this.setFromCylindricalCoords(e.radius,e.theta,e.y)}setFromCylindricalCoords(e,t,a){return this.x=e*Math.sin(t),this.y=a,this.z=e*Math.cos(t),this}setFromMatrixPosition(e){let t=e.elements;return this.x=t[12],this.y=t[13],this.z=t[14],this}setFromMatrixScale(e){let t=this.setFromMatrixColumn(e,0).length(),a=this.setFromMatrixColumn(e,1).length(),n=this.setFromMatrixColumn(e,2).length();return this.x=t,this.y=a,this.z=n,this}setFromMatrixColumn(e,t){return this.fromArray(e.elements,t*4)}setFromMatrix3Column(e,t){return this.fromArray(e.elements,t*3)}setFromEuler(e){return this.x=e._x,this.y=e._y,this.z=e._z,this}setFromColor(e){return this.x=e.r,this.y=e.g,this.z=e.b,this}equals(e){return e.x===this.x&&e.y===this.y&&e.z===this.z}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this.z=e[t+2],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e[t+2]=this.z,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this.z=e.getZ(t),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this}randomDirection(){let e=Math.random()*Math.PI*2,t=Math.random()*2-1,a=Math.sqrt(1-t*t);return this.x=a*Math.cos(e),this.y=t,this.z=a*Math.sin(e),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z}},Fc=new O,Tl=new Wt,Ye=class{static{this.prototype.isMatrix3=!0}constructor(e,t,a,n,s,r,c,o,h){this.elements=[1,0,0,0,1,0,0,0,1],e!==void 0&&this.set(e,t,a,n,s,r,c,o,h)}set(e,t,a,n,s,r,c,o,h){let d=this.elements;return d[0]=e,d[1]=n,d[2]=c,d[3]=t,d[4]=s,d[5]=o,d[6]=a,d[7]=r,d[8]=h,this}identity(){return this.set(1,0,0,0,1,0,0,0,1),this}copy(e){let t=this.elements,a=e.elements;return t[0]=a[0],t[1]=a[1],t[2]=a[2],t[3]=a[3],t[4]=a[4],t[5]=a[5],t[6]=a[6],t[7]=a[7],t[8]=a[8],this}extractBasis(e,t,a){return e.setFromMatrix3Column(this,0),t.setFromMatrix3Column(this,1),a.setFromMatrix3Column(this,2),this}setFromMatrix4(e){let t=e.elements;return this.set(t[0],t[4],t[8],t[1],t[5],t[9],t[2],t[6],t[10]),this}multiply(e){return this.multiplyMatrices(this,e)}premultiply(e){return this.multiplyMatrices(e,this)}multiplyMatrices(e,t){let a=e.elements,n=t.elements,s=this.elements,r=a[0],c=a[3],o=a[6],h=a[1],d=a[4],b=a[7],m=a[2],u=a[5],p=a[8],g=n[0],f=n[3],l=n[6],y=n[1],_=n[4],x=n[7],M=n[2],w=n[5],v=n[8];return s[0]=r*g+c*y+o*M,s[3]=r*f+c*_+o*w,s[6]=r*l+c*x+o*v,s[1]=h*g+d*y+b*M,s[4]=h*f+d*_+b*w,s[7]=h*l+d*x+b*v,s[2]=m*g+u*y+p*M,s[5]=m*f+u*_+p*w,s[8]=m*l+u*x+p*v,this}multiplyScalar(e){let t=this.elements;return t[0]*=e,t[3]*=e,t[6]*=e,t[1]*=e,t[4]*=e,t[7]*=e,t[2]*=e,t[5]*=e,t[8]*=e,this}determinant(){let e=this.elements,t=e[0],a=e[1],n=e[2],s=e[3],r=e[4],c=e[5],o=e[6],h=e[7],d=e[8];return t*r*d-t*c*h-a*s*d+a*c*o+n*s*h-n*r*o}invert(){let e=this.elements,t=e[0],a=e[1],n=e[2],s=e[3],r=e[4],c=e[5],o=e[6],h=e[7],d=e[8],b=d*r-c*h,m=c*o-d*s,u=h*s-r*o,p=t*b+a*m+n*u;if(p===0)return this.set(0,0,0,0,0,0,0,0,0);let g=1/p;return e[0]=b*g,e[1]=(n*h-d*a)*g,e[2]=(c*a-n*r)*g,e[3]=m*g,e[4]=(d*t-n*o)*g,e[5]=(n*s-c*t)*g,e[6]=u*g,e[7]=(a*o-h*t)*g,e[8]=(r*t-a*s)*g,this}transpose(){let e,t=this.elements;return e=t[1],t[1]=t[3],t[3]=e,e=t[2],t[2]=t[6],t[6]=e,e=t[5],t[5]=t[7],t[7]=e,this}getNormalMatrix(e){return this.setFromMatrix4(e).invert().transpose()}transposeIntoArray(e){let t=this.elements;return e[0]=t[0],e[1]=t[3],e[2]=t[6],e[3]=t[1],e[4]=t[4],e[5]=t[7],e[6]=t[2],e[7]=t[5],e[8]=t[8],this}setUvTransform(e,t,a,n,s,r,c){let o=Math.cos(s),h=Math.sin(s);return this.set(a*o,a*h,-a*(o*r+h*c)+r+e,-n*h,n*o,-n*(-h*r+o*c)+c+t,0,0,1),this}scale(e,t){return wa("Matrix3: .scale() is deprecated. Use .makeScale() instead."),this.premultiply(Dc.makeScale(e,t)),this}rotate(e){return wa("Matrix3: .rotate() is deprecated. Use .makeRotation() instead."),this.premultiply(Dc.makeRotation(-e)),this}translate(e,t){return wa("Matrix3: .translate() is deprecated. Use .makeTranslation() instead."),this.premultiply(Dc.makeTranslation(e,t)),this}makeTranslation(e,t){return e.isVector2?this.set(1,0,e.x,0,1,e.y,0,0,1):this.set(1,0,e,0,1,t,0,0,1),this}makeRotation(e){let t=Math.cos(e),a=Math.sin(e);return this.set(t,-a,0,a,t,0,0,0,1),this}makeScale(e,t){return this.set(e,0,0,0,t,0,0,0,1),this}equals(e){let t=this.elements,a=e.elements;for(let n=0;n<9;n++)if(t[n]!==a[n])return!1;return!0}fromArray(e,t=0){for(let a=0;a<9;a++)this.elements[a]=e[a+t];return this}toArray(e=[],t=0){let a=this.elements;return e[t]=a[0],e[t+1]=a[1],e[t+2]=a[2],e[t+3]=a[3],e[t+4]=a[4],e[t+5]=a[5],e[t+6]=a[6],e[t+7]=a[7],e[t+8]=a[8],e}clone(){return new this.constructor().fromArray(this.elements)}},Dc=new Ye,Rl=new Ye().set(.4123908,.3575843,.1804808,.212639,.7151687,.0721923,.0193308,.1191948,.9505322),Il=new Ye().set(3.2409699,-1.5373832,-.4986108,-.9692436,1.8759675,.0415551,.0556301,-.203977,1.0569715);function du(){let i={enabled:!0,workingColorSpace:Xn,spaces:{},convert:function(n,s,r){return this.enabled===!1||s===r||!s||!r||(this.spaces[s].transfer===bt&&(n.r=dn(n.r),n.g=dn(n.g),n.b=dn(n.b)),this.spaces[s].primaries!==this.spaces[r].primaries&&(n.applyMatrix3(this.spaces[s].toXYZ),n.applyMatrix3(this.spaces[r].fromXYZ)),this.spaces[r].transfer===bt&&(n.r=wi(n.r),n.g=wi(n.g),n.b=wi(n.b))),n},workingToColorSpace:function(n,s){return this.convert(n,this.workingColorSpace,s)},colorSpaceToWorking:function(n,s){return this.convert(n,s,this.workingColorSpace)},getPrimaries:function(n){return this.spaces[n].primaries},getTransfer:function(n){return n===Kt?rs:this.spaces[n].transfer},getToneMappingMode:function(n){return this.spaces[n].outputColorSpaceConfig.toneMappingMode||"standard"},getLuminanceCoefficients:function(n,s=this.workingColorSpace){return n.fromArray(this.spaces[s].luminanceCoefficients)},define:function(n){Object.assign(this.spaces,n)},_getMatrix:function(n,s,r){return n.copy(this.spaces[r].fromXYZ).multiply(this.spaces[s].toXYZ)},_getDrawingBufferColorSpace:function(n){return this.spaces[n].outputColorSpaceConfig.drawingBufferColorSpace},_getUnpackColorSpace:function(n=this.workingColorSpace){return this.spaces[n].workingColorSpaceConfig.unpackColorSpace}},e=[.64,.33,.3,.6,.15,.06],t=[.2126,.7152,.0722],a=[.3127,.329];return i.define({[Xn]:{primaries:e,whitePoint:a,transfer:rs,toXYZ:Rl,fromXYZ:Il,luminanceCoefficients:t,workingColorSpaceConfig:{unpackColorSpace:Xt},outputColorSpaceConfig:{drawingBufferColorSpace:Xt}},[Xt]:{primaries:e,whitePoint:a,transfer:bt,toXYZ:Rl,fromXYZ:Il,luminanceCoefficients:t,outputColorSpaceConfig:{drawingBufferColorSpace:Xt}}}),i}var ct=du();function dn(i){return i<.04045?i*.0773993808:Math.pow(i*.9478672986+.0521327014,2.4)}function wi(i){return i<.0031308?i*12.92:1.055*Math.pow(i,.41666)-.055}var hi,Dr=class{static getDataURL(e,t="image/png"){if(/^data:/i.test(e.src)||typeof HTMLCanvasElement>"u")return e.src;let a;if(e instanceof HTMLCanvasElement)a=e;else{hi===void 0&&(hi=os("canvas")),hi.width=e.width,hi.height=e.height;let n=hi.getContext("2d");e instanceof ImageData?n.putImageData(e,0,0):n.drawImage(e,0,0,e.width,e.height),a=hi}return a.toDataURL(t)}static sRGBToLinear(e){if(typeof HTMLImageElement<"u"&&e instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&e instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&e instanceof ImageBitmap){let t=os("canvas");t.width=e.width,t.height=e.height;let a=t.getContext("2d");a.drawImage(e,0,0,e.width,e.height);let n=a.getImageData(0,0,e.width,e.height),s=n.data;for(let r=0;r<s.length;r++)s[r]=dn(s[r]/255)*255;return a.putImageData(n,0,0),t}else if(e.data){let t=e.data.slice(0);for(let a=0;a<t.length;a++)t instanceof Uint8Array||t instanceof Uint8ClampedArray?t[a]=Math.floor(dn(t[a]/255)*255):t[a]=dn(t[a]);return{data:t,width:e.width,height:e.height}}else return We("ImageUtils.sRGBToLinear(): Unsupported image type. No color space conversion applied."),e}},fu=0,Ri=class{constructor(e=null){this.isTextureSource=!0,Object.defineProperty(this,"id",{value:fu++}),this.uuid=Oi(),this.data=e,this.dataReady=!0,this.version=0}getSize(e){let t=this.data;return typeof HTMLVideoElement<"u"&&t instanceof HTMLVideoElement?e.set(t.videoWidth,t.videoHeight,0):typeof VideoFrame<"u"&&t instanceof VideoFrame?e.set(t.displayWidth,t.displayHeight,0):t!==null?e.set(t.width||0,t.height||0,t.depth||0):e.set(0,0,0),e}set needsUpdate(e){e===!0&&this.version++}toJSON(e){let t=e===void 0||typeof e=="string";if(!t&&e.images[this.uuid]!==void 0)return e.images[this.uuid];let a={uuid:this.uuid,url:""},n=this.data;if(n!==null){let s;if(Array.isArray(n)){s=[];for(let r=0,c=n.length;r<c;r++)n[r].isDataTexture?s.push(Lc(n[r].image)):s.push(Lc(n[r]))}else s=Lc(n);a.url=s}return t||(e.images[this.uuid]=a),a}};function Lc(i){return typeof HTMLImageElement<"u"&&i instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&i instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&i instanceof ImageBitmap?Dr.getDataURL(i):i.data?{data:Array.from(i.data),width:i.width,height:i.height,type:i.data.constructor.name}:(We("Texture: Unable to serialize Texture."),{})}var uu=0,zc=new O,Ut=class i extends qa{constructor(e=i.DEFAULT_IMAGE,t=i.DEFAULT_MAPPING,a=Ha,n=Ha,s=At,r=ga,c=la,o=ca,h=i.DEFAULT_ANISOTROPY,d=Kt){super(),this.isTexture=!0,Object.defineProperty(this,"id",{value:uu++}),this.uuid=Oi(),this.name="",this.source=new Ri(e),this.mipmaps=[],this.mapping=t,this.channel=0,this.wrapS=a,this.wrapT=n,this.magFilter=s,this.minFilter=r,this.anisotropy=h,this.format=c,this.internalFormat=null,this.type=o,this.offset=new se(0,0),this.repeat=new se(1,1),this.center=new se(0,0),this.rotation=0,this.matrixAutoUpdate=!0,this.matrix=new Ye,this.generateMipmaps=!0,this.mipmapsAutoUpdate=!0,this.premultiplyAlpha=!1,this.flipY=!0,this.unpackAlignment=4,this.colorSpace=d,this.userData={},this.updateRanges=[],this.version=0,this.onUpdate=null,this.renderTarget=null,this.isRenderTargetTexture=!1,this.isArrayTexture=!!(e&&e.depth&&e.depth>1),this.pmremVersion=0,this.isPMREMTexture=!1,this.normalized=!1}get width(){return this.source.getSize(zc).x}get height(){return this.source.getSize(zc).y}get depth(){return this.source.getSize(zc).z}get image(){return this.source.data}set image(e){this.source.data=e}updateMatrix(){this.matrix.setUvTransform(this.offset.x,this.offset.y,this.repeat.x,this.repeat.y,this.rotation,this.center.x,this.center.y)}addUpdateRange(e,t){this.updateRanges.push({start:e,count:t})}clearUpdateRanges(){this.updateRanges.length=0}clone(){return new this.constructor().copy(this)}copy(e){return this.name=e.name,this.source=e.source,this.mipmaps=e.mipmaps.slice(0),this.mapping=e.mapping,this.channel=e.channel,this.wrapS=e.wrapS,this.wrapT=e.wrapT,this.magFilter=e.magFilter,this.minFilter=e.minFilter,this.anisotropy=e.anisotropy,this.format=e.format,this.internalFormat=e.internalFormat,this.type=e.type,this.normalized=e.normalized,this.offset.copy(e.offset),this.repeat.copy(e.repeat),this.center.copy(e.center),this.rotation=e.rotation,this.matrixAutoUpdate=e.matrixAutoUpdate,this.matrix.copy(e.matrix),this.generateMipmaps=e.generateMipmaps,this.mipmapsAutoUpdate=e.mipmapsAutoUpdate,this.premultiplyAlpha=e.premultiplyAlpha,this.flipY=e.flipY,this.unpackAlignment=e.unpackAlignment,this.colorSpace=e.colorSpace,this.renderTarget=e.renderTarget,this.isRenderTargetTexture=e.isRenderTargetTexture,this.isPMREMTexture=e.isPMREMTexture,this.isArrayTexture=e.isArrayTexture,this.userData=JSON.parse(JSON.stringify(e.userData)),this.needsUpdate=!0,this}setValues(e){for(let t in e){let a=e[t];if(a===void 0){We(`Texture.setValues(): parameter '${t}' has value of undefined.`);continue}let n=this[t];if(n===void 0){We(`Texture.setValues(): property '${t}' does not exist.`);continue}n&&a&&n.isVector2&&a.isVector2||n&&a&&n.isVector3&&a.isVector3||n&&a&&n.isMatrix3&&a.isMatrix3?n.copy(a):this[t]=a}}toJSON(e){let t=e===void 0||typeof e=="string";if(!t&&e.textures[this.uuid]!==void 0)return e.textures[this.uuid];let a={metadata:{version:4.7,type:"Texture",generator:"Texture.toJSON"},uuid:this.uuid,name:this.name,image:this.source.toJSON(e).uuid,mapping:this.mapping,channel:this.channel,repeat:[this.repeat.x,this.repeat.y],offset:[this.offset.x,this.offset.y],center:[this.center.x,this.center.y],rotation:this.rotation,wrap:[this.wrapS,this.wrapT],format:this.format,internalFormat:this.internalFormat,type:this.type,normalized:this.normalized,colorSpace:this.colorSpace,minFilter:this.minFilter,magFilter:this.magFilter,anisotropy:this.anisotropy,flipY:this.flipY,generateMipmaps:this.generateMipmaps,mipmapsAutoUpdate:this.mipmapsAutoUpdate,premultiplyAlpha:this.premultiplyAlpha,unpackAlignment:this.unpackAlignment};return Object.keys(this.userData).length>0&&(a.userData=this.userData),t||(e.textures[this.uuid]=a),a}dispose(){this.dispatchEvent({type:"dispose"})}transformUv(e){if(this.mapping!==Ih)return e;if(e.applyMatrix3(this.matrix),e.x<0||e.x>1)switch(this.wrapS){case Va:e.x=e.x-Math.floor(e.x);break;case Ha:e.x=e.x<0?0:1;break;case Ai:Math.abs(Math.floor(e.x)%2)===1?e.x=Math.ceil(e.x)-e.x:e.x=e.x-Math.floor(e.x);break}if(e.y<0||e.y>1)switch(this.wrapT){case Va:e.y=e.y-Math.floor(e.y);break;case Ha:e.y=e.y<0?0:1;break;case Ai:Math.abs(Math.floor(e.y)%2)===1?e.y=Math.ceil(e.y)-e.y:e.y=e.y-Math.floor(e.y);break}return this.flipY&&(e.y=1-e.y),e}set needsUpdate(e){e===!0&&(this.version++,this.source.needsUpdate=!0)}set needsPMREMUpdate(e){e===!0&&this.pmremVersion++}};Ut.DEFAULT_IMAGE=null;Ut.DEFAULT_MAPPING=Ih;Ut.DEFAULT_ANISOTROPY=1;var at=class{static{this.prototype.isVector4=!0}constructor(e=0,t=0,a=0,n=1){this.x=e,this.y=t,this.z=a,this.w=n}get width(){return this.z}set width(e){this.z=e}get height(){return this.w}set height(e){this.w=e}set(e,t,a,n){return this.x=e,this.y=t,this.z=a,this.w=n,this}setScalar(e){return this.x=e,this.y=e,this.z=e,this.w=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setZ(e){return this.z=e,this}setW(e){return this.w=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;case 2:this.z=t;break;case 3:this.w=t;break;default:throw new Error("THREE.Vector4: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;case 2:return this.z;case 3:return this.w;default:throw new Error("THREE.Vector4: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y,this.z,this.w)}copy(e){return this.x=e.x,this.y=e.y,this.z=e.z,this.w=e.w!==void 0?e.w:1,this}add(e){return this.x+=e.x,this.y+=e.y,this.z+=e.z,this.w+=e.w,this}addScalar(e){return this.x+=e,this.y+=e,this.z+=e,this.w+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this.z=e.z+t.z,this.w=e.w+t.w,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this.z+=e.z*t,this.w+=e.w*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this.z-=e.z,this.w-=e.w,this}subScalar(e){return this.x-=e,this.y-=e,this.z-=e,this.w-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this.z=e.z-t.z,this.w=e.w-t.w,this}multiply(e){return this.x*=e.x,this.y*=e.y,this.z*=e.z,this.w*=e.w,this}multiplyScalar(e){return this.x*=e,this.y*=e,this.z*=e,this.w*=e,this}applyMatrix4(e){let t=this.x,a=this.y,n=this.z,s=this.w,r=e.elements;return this.x=r[0]*t+r[4]*a+r[8]*n+r[12]*s,this.y=r[1]*t+r[5]*a+r[9]*n+r[13]*s,this.z=r[2]*t+r[6]*a+r[10]*n+r[14]*s,this.w=r[3]*t+r[7]*a+r[11]*n+r[15]*s,this}divide(e){return this.x/=e.x,this.y/=e.y,this.z/=e.z,this.w/=e.w,this}divideScalar(e){return this.multiplyScalar(1/e)}setAxisAngleFromQuaternion(e){let t=tt(e.w,-1,1);this.w=2*Math.acos(t);let a=Math.sqrt(1-t*t);return a<1e-4?(this.x=1,this.y=0,this.z=0):(this.x=e.x/a,this.y=e.y/a,this.z=e.z/a),this}setAxisAngleFromRotationMatrix(e){let t,a,n,s,o=e.elements,h=o[0],d=o[4],b=o[8],m=o[1],u=o[5],p=o[9],g=o[2],f=o[6],l=o[10];if(Math.abs(d-m)<.01&&Math.abs(b-g)<.01&&Math.abs(p-f)<.01){if(Math.abs(d+m)<.1&&Math.abs(b+g)<.1&&Math.abs(p+f)<.1&&Math.abs(h+u+l-3)<.1)return this.set(1,0,0,0),this;t=Math.PI;let _=(h+1)/2,x=(u+1)/2,M=(l+1)/2,w=(d+m)/4,v=(b+g)/4,S=(p+f)/4;return _>x&&_>M?_<.01?(a=0,n=.707106781,s=.707106781):(a=Math.sqrt(_),n=w/a,s=v/a):x>M?x<.01?(a=.707106781,n=0,s=.707106781):(n=Math.sqrt(x),a=w/n,s=S/n):M<.01?(a=.707106781,n=.707106781,s=0):(s=Math.sqrt(M),a=v/s,n=S/s),this.set(a,n,s,t),this}let y=Math.sqrt((f-p)*(f-p)+(b-g)*(b-g)+(m-d)*(m-d));return Math.abs(y)<.001&&(y=1),this.x=(f-p)/y,this.y=(b-g)/y,this.z=(m-d)/y,this.w=Math.acos((h+u+l-1)/2),this}setFromMatrixPosition(e){let t=e.elements;return this.x=t[12],this.y=t[13],this.z=t[14],this.w=t[15],this}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this.z=Math.min(this.z,e.z),this.w=Math.min(this.w,e.w),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this.z=Math.max(this.z,e.z),this.w=Math.max(this.w,e.w),this}clamp(e,t){return this.x=tt(this.x,e.x,t.x),this.y=tt(this.y,e.y,t.y),this.z=tt(this.z,e.z,t.z),this.w=tt(this.w,e.w,t.w),this}clampScalar(e,t){return this.x=tt(this.x,e,t),this.y=tt(this.y,e,t),this.z=tt(this.z,e,t),this.w=tt(this.w,e,t),this}clampLength(e,t){let a=this.length();return this.divideScalar(a||1).multiplyScalar(tt(a,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this.w=Math.floor(this.w),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this.w=Math.ceil(this.w),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this.w=Math.round(this.w),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this.w=Math.trunc(this.w),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this.w=-this.w,this}dot(e){return this.x*e.x+this.y*e.y+this.z*e.z+this.w*e.w}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)+Math.abs(this.w)}normalize(){return this.divideScalar(this.length()||1)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this.z+=(e.z-this.z)*t,this.w+=(e.w-this.w)*t,this}lerpVectors(e,t,a){return this.x=e.x+(t.x-e.x)*a,this.y=e.y+(t.y-e.y)*a,this.z=e.z+(t.z-e.z)*a,this.w=e.w+(t.w-e.w)*a,this}equals(e){return e.x===this.x&&e.y===this.y&&e.z===this.z&&e.w===this.w}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this.z=e[t+2],this.w=e[t+3],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e[t+2]=this.z,e[t+3]=this.w,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this.z=e.getZ(t),this.w=e.getW(t),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this.w=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z,yield this.w}},Lr=class extends qa{constructor(e=1,t=1,a={}){super(),a=Object.assign({generateMipmaps:!1,internalFormat:null,minFilter:At,depthBuffer:!0,stencilBuffer:!1,resolveColorBuffer:!0,resolveDepthBuffer:!0,resolveStencilBuffer:!0,storeMultisampledColorBuffer:!0,storeMultisampledDepthBuffer:!0,storeMultisampledStencilBuffer:!0,depthTexture:null,samples:0,count:1,depth:1,multiview:!1,useArrayDepthTexture:!1},a),this.isRenderTarget=!0,this.width=e,this.height=t,this.depth=a.depth,this.scissor=new at(0,0,e,t),this.scissorTest=!1,this.viewport=new at(0,0,e,t),this.textures=[];let n=a.count;for(let s=0;s<n;s++)this.textures[s]=new Ut({width:e,height:t,depth:a.depth}),this.textures[s].isRenderTargetTexture=!0,this.textures[s].renderTarget=this;this._setTextureOptions(a),this.depthBuffer=a.depthBuffer,this.stencilBuffer=a.stencilBuffer,this.resolveColorBuffer=a.resolveColorBuffer,this.resolveDepthBuffer=a.resolveDepthBuffer,this.resolveStencilBuffer=a.resolveStencilBuffer,this.storeMultisampledColorBuffer=a.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=a.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=a.storeMultisampledStencilBuffer,this._depthTexture=null,this.depthTexture=a.depthTexture,this.samples=a.samples,this.multiview=a.multiview,this.useArrayDepthTexture=a.useArrayDepthTexture}_setTextureOptions(e={}){let t={minFilter:At,generateMipmaps:!1,flipY:!1,internalFormat:null};e.mapping!==void 0&&(t.mapping=e.mapping),e.wrapS!==void 0&&(t.wrapS=e.wrapS),e.wrapT!==void 0&&(t.wrapT=e.wrapT),e.wrapR!==void 0&&(t.wrapR=e.wrapR),e.magFilter!==void 0&&(t.magFilter=e.magFilter),e.minFilter!==void 0&&(t.minFilter=e.minFilter),e.format!==void 0&&(t.format=e.format),e.type!==void 0&&(t.type=e.type),e.anisotropy!==void 0&&(t.anisotropy=e.anisotropy),e.colorSpace!==void 0&&(t.colorSpace=e.colorSpace),e.flipY!==void 0&&(t.flipY=e.flipY),e.generateMipmaps!==void 0&&(t.generateMipmaps=e.generateMipmaps),e.mipmapsAutoUpdate!==void 0&&(t.mipmapsAutoUpdate=e.mipmapsAutoUpdate),e.internalFormat!==void 0&&(t.internalFormat=e.internalFormat);for(let a=0;a<this.textures.length;a++)this.textures[a].setValues(t)}get texture(){return this.textures[0]}set texture(e){this.textures[0]=e}set depthTexture(e){this._depthTexture!==null&&this._depthTexture.renderTarget===this&&(this._depthTexture.renderTarget=null),e!==null&&e.renderTarget===null&&(e.renderTarget=this),this._depthTexture=e}get depthTexture(){return this._depthTexture}setSize(e,t,a=1){if(this.width!==e||this.height!==t||this.depth!==a){this.width=e,this.height=t,this.depth=a;for(let s=0,r=this.textures.length;s<r;s++){let c=this.textures[s],o=c.images?c.images[0]:c.image;o.width=e,o.height=t,o.depth=a,c.isData3DTexture!==!0&&(c.isArrayTexture=o.depth>1)}let n=this._depthTexture;this.textures.length===0&&n!==null&&n.renderTarget===this&&(n.image.width=e,n.image.height=t,n.image.depth=a),this.dispose()}this.viewport.set(0,0,e,t),this.scissor.set(0,0,e,t)}clone(){return new this.constructor().copy(this)}copy(e){this.width=e.width,this.height=e.height,this.depth=e.depth,this.scissor.copy(e.scissor),this.scissorTest=e.scissorTest,this.viewport.copy(e.viewport),this.textures.length=0;for(let t=0,a=e.textures.length;t<a;t++){this.textures[t]=e.textures[t].clone(),this.textures[t].isRenderTargetTexture=!0,this.textures[t].renderTarget=this;let n=Object.assign({},e.textures[t].image);this.textures[t].source=new Ri(n)}if(this.depthBuffer=e.depthBuffer,this.stencilBuffer=e.stencilBuffer,this.resolveColorBuffer=e.resolveColorBuffer,this.resolveDepthBuffer=e.resolveDepthBuffer,this.resolveStencilBuffer=e.resolveStencilBuffer,this.storeMultisampledColorBuffer=e.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=e.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=e.storeMultisampledStencilBuffer,e.depthTexture!==null)if(e.depthTexture.renderTarget===e){let t=e.depthTexture.clone();t.renderTarget=null,this.depthTexture=t}else this.depthTexture=e.depthTexture;else this.depthTexture=null;return this.samples=e.samples,this.multiview=e.multiview,this.useArrayDepthTexture=e.useArrayDepthTexture,this}dispose(){this.dispatchEvent({type:"dispose"})}},Jt=class extends Lr{constructor(e=1,t=1,a={}){super(e,t,a),this.isWebGLRenderTarget=!0}},cs=class extends Ut{constructor(e=null,t=1,a=1,n=1){super(null),this.isDataArrayTexture=!0,this.image={data:e,width:t,height:a,depth:n},this.magFilter=vt,this.minFilter=vt,this.wrapR=Ha,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1,this.layerUpdates=new Set}copy(e){return super.copy(e),this.wrapR=e.wrapR,this}addLayerUpdate(e){this.layerUpdates.add(e)}clearLayerUpdates(){this.layerUpdates.clear()}};var zr=class extends Ut{constructor(e=null,t=1,a=1,n=1){super(null),this.isData3DTexture=!0,this.image={data:e,width:t,height:a,depth:n},this.magFilter=vt,this.minFilter=vt,this.wrapR=Ha,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}copy(e){return super.copy(e),this.wrapR=e.wrapR,this}};var ht=class i{static{this.prototype.isMatrix4=!0}constructor(e,t,a,n,s,r,c,o,h,d,b,m,u,p,g,f){this.elements=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],e!==void 0&&this.set(e,t,a,n,s,r,c,o,h,d,b,m,u,p,g,f)}set(e,t,a,n,s,r,c,o,h,d,b,m,u,p,g,f){let l=this.elements;return l[0]=e,l[4]=t,l[8]=a,l[12]=n,l[1]=s,l[5]=r,l[9]=c,l[13]=o,l[2]=h,l[6]=d,l[10]=b,l[14]=m,l[3]=u,l[7]=p,l[11]=g,l[15]=f,this}identity(){return this.set(1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1),this}clone(){return new i().fromArray(this.elements)}copy(e){let t=this.elements,a=e.elements;return t[0]=a[0],t[1]=a[1],t[2]=a[2],t[3]=a[3],t[4]=a[4],t[5]=a[5],t[6]=a[6],t[7]=a[7],t[8]=a[8],t[9]=a[9],t[10]=a[10],t[11]=a[11],t[12]=a[12],t[13]=a[13],t[14]=a[14],t[15]=a[15],this}copyPosition(e){let t=this.elements,a=e.elements;return t[12]=a[12],t[13]=a[13],t[14]=a[14],this}setFromMatrix3(e){let t=e.elements;return this.set(t[0],t[3],t[6],0,t[1],t[4],t[7],0,t[2],t[5],t[8],0,0,0,0,1),this}extractBasis(e,t,a){return this.determinantAffine()===0?(e.set(1,0,0),t.set(0,1,0),a.set(0,0,1),this):(e.setFromMatrixColumn(this,0),t.setFromMatrixColumn(this,1),a.setFromMatrixColumn(this,2),this)}makeBasis(e,t,a){return this.set(e.x,t.x,a.x,0,e.y,t.y,a.y,0,e.z,t.z,a.z,0,0,0,0,1),this}extractRotation(e){if(e.determinantAffine()===0)return this.identity();let t=this.elements,a=e.elements,n=1/li.setFromMatrixColumn(e,0).length(),s=1/li.setFromMatrixColumn(e,1).length(),r=1/li.setFromMatrixColumn(e,2).length();return t[0]=a[0]*n,t[1]=a[1]*n,t[2]=a[2]*n,t[3]=0,t[4]=a[4]*s,t[5]=a[5]*s,t[6]=a[6]*s,t[7]=0,t[8]=a[8]*r,t[9]=a[9]*r,t[10]=a[10]*r,t[11]=0,t[12]=0,t[13]=0,t[14]=0,t[15]=1,this}makeRotationFromEuler(e){let t=this.elements,a=e.x,n=e.y,s=e.z,r=Math.cos(a),c=Math.sin(a),o=Math.cos(n),h=Math.sin(n),d=Math.cos(s),b=Math.sin(s);if(e.order==="XYZ"){let m=r*d,u=r*b,p=c*d,g=c*b;t[0]=o*d,t[4]=-o*b,t[8]=h,t[1]=u+p*h,t[5]=m-g*h,t[9]=-c*o,t[2]=g-m*h,t[6]=p+u*h,t[10]=r*o}else if(e.order==="YXZ"){let m=o*d,u=o*b,p=h*d,g=h*b;t[0]=m+g*c,t[4]=p*c-u,t[8]=r*h,t[1]=r*b,t[5]=r*d,t[9]=-c,t[2]=u*c-p,t[6]=g+m*c,t[10]=r*o}else if(e.order==="ZXY"){let m=o*d,u=o*b,p=h*d,g=h*b;t[0]=m-g*c,t[4]=-r*b,t[8]=p+u*c,t[1]=u+p*c,t[5]=r*d,t[9]=g-m*c,t[2]=-r*h,t[6]=c,t[10]=r*o}else if(e.order==="ZYX"){let m=r*d,u=r*b,p=c*d,g=c*b;t[0]=o*d,t[4]=p*h-u,t[8]=m*h+g,t[1]=o*b,t[5]=g*h+m,t[9]=u*h-p,t[2]=-h,t[6]=c*o,t[10]=r*o}else if(e.order==="YZX"){let m=r*o,u=r*h,p=c*o,g=c*h;t[0]=o*d,t[4]=g-m*b,t[8]=p*b+u,t[1]=b,t[5]=r*d,t[9]=-c*d,t[2]=-h*d,t[6]=u*b+p,t[10]=m-g*b}else if(e.order==="XZY"){let m=r*o,u=r*h,p=c*o,g=c*h;t[0]=o*d,t[4]=-b,t[8]=h*d,t[1]=m*b+g,t[5]=r*d,t[9]=u*b-p,t[2]=p*b-u,t[6]=c*d,t[10]=g*b+m}return t[3]=0,t[7]=0,t[11]=0,t[12]=0,t[13]=0,t[14]=0,t[15]=1,this}makeRotationFromQuaternion(e){return this.compose(bu,e,pu)}lookAt(e,t,a){let n=this.elements;return fa.subVectors(e,t),fa.lengthSq()===0&&(fa.z=1),fa.normalize(),wn.crossVectors(a,fa),wn.lengthSq()===0&&(Math.abs(a.z)===1?fa.x+=1e-4:fa.z+=1e-4,fa.normalize(),wn.crossVectors(a,fa)),wn.normalize(),Ys.crossVectors(fa,wn),n[0]=wn.x,n[4]=Ys.x,n[8]=fa.x,n[1]=wn.y,n[5]=Ys.y,n[9]=fa.y,n[2]=wn.z,n[6]=Ys.z,n[10]=fa.z,this}multiply(e){return this.multiplyMatrices(this,e)}premultiply(e){return this.multiplyMatrices(e,this)}multiplyMatrices(e,t){let a=e.elements,n=t.elements,s=this.elements,r=a[0],c=a[4],o=a[8],h=a[12],d=a[1],b=a[5],m=a[9],u=a[13],p=a[2],g=a[6],f=a[10],l=a[14],y=a[3],_=a[7],x=a[11],M=a[15],w=n[0],v=n[4],S=n[8],E=n[12],R=n[1],I=n[5],N=n[9],C=n[13],L=n[2],F=n[6],U=n[10],D=n[14],H=n[3],G=n[7],V=n[11],$=n[15];return s[0]=r*w+c*R+o*L+h*H,s[4]=r*v+c*I+o*F+h*G,s[8]=r*S+c*N+o*U+h*V,s[12]=r*E+c*C+o*D+h*$,s[1]=d*w+b*R+m*L+u*H,s[5]=d*v+b*I+m*F+u*G,s[9]=d*S+b*N+m*U+u*V,s[13]=d*E+b*C+m*D+u*$,s[2]=p*w+g*R+f*L+l*H,s[6]=p*v+g*I+f*F+l*G,s[10]=p*S+g*N+f*U+l*V,s[14]=p*E+g*C+f*D+l*$,s[3]=y*w+_*R+x*L+M*H,s[7]=y*v+_*I+x*F+M*G,s[11]=y*S+_*N+x*U+M*V,s[15]=y*E+_*C+x*D+M*$,this}multiplyScalar(e){let t=this.elements;return t[0]*=e,t[4]*=e,t[8]*=e,t[12]*=e,t[1]*=e,t[5]*=e,t[9]*=e,t[13]*=e,t[2]*=e,t[6]*=e,t[10]*=e,t[14]*=e,t[3]*=e,t[7]*=e,t[11]*=e,t[15]*=e,this}determinant(){let e=this.elements,t=e[0],a=e[4],n=e[8],s=e[12],r=e[1],c=e[5],o=e[9],h=e[13],d=e[2],b=e[6],m=e[10],u=e[14],p=e[3],g=e[7],f=e[11],l=e[15],y=o*u-h*m,_=c*u-h*b,x=c*m-o*b,M=r*u-h*d,w=r*m-o*d,v=r*b-c*d;return t*(g*y-f*_+l*x)-a*(p*y-f*M+l*w)+n*(p*_-g*M+l*v)-s*(p*x-g*w+f*v)}determinantAffine(){let e=this.elements,t=e[0],a=e[4],n=e[8],s=e[1],r=e[5],c=e[9],o=e[2],h=e[6],d=e[10];return t*(r*d-c*h)-a*(s*d-c*o)+n*(s*h-r*o)}transpose(){let e=this.elements,t;return t=e[1],e[1]=e[4],e[4]=t,t=e[2],e[2]=e[8],e[8]=t,t=e[6],e[6]=e[9],e[9]=t,t=e[3],e[3]=e[12],e[12]=t,t=e[7],e[7]=e[13],e[13]=t,t=e[11],e[11]=e[14],e[14]=t,this}setPosition(e,t,a){let n=this.elements;return e.isVector3?(n[12]=e.x,n[13]=e.y,n[14]=e.z):(n[12]=e,n[13]=t,n[14]=a),this}invert(){let e=this.elements,t=e[0],a=e[1],n=e[2],s=e[3],r=e[4],c=e[5],o=e[6],h=e[7],d=e[8],b=e[9],m=e[10],u=e[11],p=e[12],g=e[13],f=e[14],l=e[15],y=t*c-a*r,_=t*o-n*r,x=t*h-s*r,M=a*o-n*c,w=a*h-s*c,v=n*h-s*o,S=d*g-b*p,E=d*f-m*p,R=d*l-u*p,I=b*f-m*g,N=b*l-u*g,C=m*l-u*f,L=y*C-_*N+x*I+M*R-w*E+v*S;if(L===0)return this.set(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0);let F=1/L;return e[0]=(c*C-o*N+h*I)*F,e[1]=(n*N-a*C-s*I)*F,e[2]=(g*v-f*w+l*M)*F,e[3]=(m*w-b*v-u*M)*F,e[4]=(o*R-r*C-h*E)*F,e[5]=(t*C-n*R+s*E)*F,e[6]=(f*x-p*v-l*_)*F,e[7]=(d*v-m*x+u*_)*F,e[8]=(r*N-c*R+h*S)*F,e[9]=(a*R-t*N-s*S)*F,e[10]=(p*w-g*x+l*y)*F,e[11]=(b*x-d*w-u*y)*F,e[12]=(c*E-r*I-o*S)*F,e[13]=(t*I-a*E+n*S)*F,e[14]=(g*_-p*M-f*y)*F,e[15]=(d*M-b*_+m*y)*F,this}scale(e){let t=this.elements,a=e.x,n=e.y,s=e.z;return t[0]*=a,t[4]*=n,t[8]*=s,t[1]*=a,t[5]*=n,t[9]*=s,t[2]*=a,t[6]*=n,t[10]*=s,t[3]*=a,t[7]*=n,t[11]*=s,this}getMaxScaleOnAxis(){let e=this.elements,t=e[0]*e[0]+e[1]*e[1]+e[2]*e[2],a=e[4]*e[4]+e[5]*e[5]+e[6]*e[6],n=e[8]*e[8]+e[9]*e[9]+e[10]*e[10];return Math.sqrt(Math.max(t,a,n))}makeTranslation(e,t,a){return e.isVector3?this.set(1,0,0,e.x,0,1,0,e.y,0,0,1,e.z,0,0,0,1):this.set(1,0,0,e,0,1,0,t,0,0,1,a,0,0,0,1),this}makeRotationX(e){let t=Math.cos(e),a=Math.sin(e);return this.set(1,0,0,0,0,t,-a,0,0,a,t,0,0,0,0,1),this}makeRotationY(e){let t=Math.cos(e),a=Math.sin(e);return this.set(t,0,a,0,0,1,0,0,-a,0,t,0,0,0,0,1),this}makeRotationZ(e){let t=Math.cos(e),a=Math.sin(e);return this.set(t,-a,0,0,a,t,0,0,0,0,1,0,0,0,0,1),this}makeRotationAxis(e,t){let a=Math.cos(t),n=Math.sin(t),s=1-a,r=e.x,c=e.y,o=e.z,h=s*r,d=s*c;return this.set(h*r+a,h*c-n*o,h*o+n*c,0,h*c+n*o,d*c+a,d*o-n*r,0,h*o-n*c,d*o+n*r,s*o*o+a,0,0,0,0,1),this}makeScale(e,t,a){return this.set(e,0,0,0,0,t,0,0,0,0,a,0,0,0,0,1),this}makeShear(e,t,a,n,s,r){return this.set(1,a,s,0,e,1,r,0,t,n,1,0,0,0,0,1),this}compose(e,t,a){let n=this.elements,s=t._x,r=t._y,c=t._z,o=t._w,h=s+s,d=r+r,b=c+c,m=s*h,u=s*d,p=s*b,g=r*d,f=r*b,l=c*b,y=o*h,_=o*d,x=o*b,M=a.x,w=a.y,v=a.z;return n[0]=(1-(g+l))*M,n[1]=(u+x)*M,n[2]=(p-_)*M,n[3]=0,n[4]=(u-x)*w,n[5]=(1-(m+l))*w,n[6]=(f+y)*w,n[7]=0,n[8]=(p+_)*v,n[9]=(f-y)*v,n[10]=(1-(m+g))*v,n[11]=0,n[12]=e.x,n[13]=e.y,n[14]=e.z,n[15]=1,this}decompose(e,t,a){let n=this.elements;e.x=n[12],e.y=n[13],e.z=n[14];let s=this.determinantAffine();if(s===0)return a.set(1,1,1),t.identity(),this;let r=li.set(n[0],n[1],n[2]).length(),c=li.set(n[4],n[5],n[6]).length(),o=li.set(n[8],n[9],n[10]).length();s<0&&(r=-r),Ca.copy(this);let h=1/r,d=1/c,b=1/o;return Ca.elements[0]*=h,Ca.elements[1]*=h,Ca.elements[2]*=h,Ca.elements[4]*=d,Ca.elements[5]*=d,Ca.elements[6]*=d,Ca.elements[8]*=b,Ca.elements[9]*=b,Ca.elements[10]*=b,t.setFromRotationMatrix(Ca),a.x=r,a.y=c,a.z=o,this}makePerspective(e,t,a,n,s,r,c=_a,o=!1){let h=this.elements,d=2*s/(t-e),b=2*s/(a-n),m=(t+e)/(t-e),u=(a+n)/(a-n),p,g;if(o)p=s/(r-s),g=r*s/(r-s);else if(c===_a)p=-(r+s)/(r-s),g=-2*r*s/(r-s);else if(c===Ei)p=-r/(r-s),g=-r*s/(r-s);else throw new Error("THREE.Matrix4.makePerspective(): Invalid coordinate system: "+c);return h[0]=d,h[4]=0,h[8]=m,h[12]=0,h[1]=0,h[5]=b,h[9]=u,h[13]=0,h[2]=0,h[6]=0,h[10]=p,h[14]=g,h[3]=0,h[7]=0,h[11]=-1,h[15]=0,this}makeOrthographic(e,t,a,n,s,r,c=_a,o=!1){let h=this.elements,d=2/(t-e),b=2/(a-n),m=-(t+e)/(t-e),u=-(a+n)/(a-n),p,g;if(o)p=1/(r-s),g=r/(r-s);else if(c===_a)p=-2/(r-s),g=-(r+s)/(r-s);else if(c===Ei)p=-1/(r-s),g=-s/(r-s);else throw new Error("THREE.Matrix4.makeOrthographic(): Invalid coordinate system: "+c);return h[0]=d,h[4]=0,h[8]=0,h[12]=m,h[1]=0,h[5]=b,h[9]=0,h[13]=u,h[2]=0,h[6]=0,h[10]=p,h[14]=g,h[3]=0,h[7]=0,h[11]=0,h[15]=1,this}equals(e){let t=this.elements,a=e.elements;for(let n=0;n<16;n++)if(t[n]!==a[n])return!1;return!0}fromArray(e,t=0){for(let a=0;a<16;a++)this.elements[a]=e[a+t];return this}toArray(e=[],t=0){let a=this.elements;return e[t]=a[0],e[t+1]=a[1],e[t+2]=a[2],e[t+3]=a[3],e[t+4]=a[4],e[t+5]=a[5],e[t+6]=a[6],e[t+7]=a[7],e[t+8]=a[8],e[t+9]=a[9],e[t+10]=a[10],e[t+11]=a[11],e[t+12]=a[12],e[t+13]=a[13],e[t+14]=a[14],e[t+15]=a[15],e}},li=new O,Ca=new ht,bu=new O(0,0,0),pu=new O(1,1,1),wn=new O,Ys=new O,fa=new O,Cl=new ht,kl=new Wt,Da=class i{constructor(e=0,t=0,a=0,n=i.DEFAULT_ORDER){this.isEuler=!0,this._x=e,this._y=t,this._z=a,this._order=n}get x(){return this._x}set x(e){this._x=e,this._onChangeCallback()}get y(){return this._y}set y(e){this._y=e,this._onChangeCallback()}get z(){return this._z}set z(e){this._z=e,this._onChangeCallback()}get order(){return this._order}set order(e){this._order=e,this._onChangeCallback()}set(e,t,a,n=this._order){return this._x=e,this._y=t,this._z=a,this._order=n,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._order)}copy(e){return this._x=e._x,this._y=e._y,this._z=e._z,this._order=e._order,this._onChangeCallback(),this}setFromRotationMatrix(e,t=this._order,a=!0){let n=e.elements,s=n[0],r=n[4],c=n[8],o=n[1],h=n[5],d=n[9],b=n[2],m=n[6],u=n[10];switch(t){case"XYZ":this._y=Math.asin(tt(c,-1,1)),Math.abs(c)<.9999999?(this._x=Math.atan2(-d,u),this._z=Math.atan2(-r,s)):(this._x=Math.atan2(m,h),this._z=0);break;case"YXZ":this._x=Math.asin(-tt(d,-1,1)),Math.abs(d)<.9999999?(this._y=Math.atan2(c,u),this._z=Math.atan2(o,h)):(this._y=Math.atan2(-b,s),this._z=0);break;case"ZXY":this._x=Math.asin(tt(m,-1,1)),Math.abs(m)<.9999999?(this._y=Math.atan2(-b,u),this._z=Math.atan2(-r,h)):(this._y=0,this._z=Math.atan2(o,s));break;case"ZYX":this._y=Math.asin(-tt(b,-1,1)),Math.abs(b)<.9999999?(this._x=Math.atan2(m,u),this._z=Math.atan2(o,s)):(this._x=0,this._z=Math.atan2(-r,h));break;case"YZX":this._z=Math.asin(tt(o,-1,1)),Math.abs(o)<.9999999?(this._x=Math.atan2(-d,h),this._y=Math.atan2(-b,s)):(this._x=0,this._y=Math.atan2(c,u));break;case"XZY":this._z=Math.asin(-tt(r,-1,1)),Math.abs(r)<.9999999?(this._x=Math.atan2(m,h),this._y=Math.atan2(c,s)):(this._x=Math.atan2(-d,u),this._y=0);break;default:We("Euler: .setFromRotationMatrix() encountered an unknown order: "+t)}return this._order=t,a===!0&&this._onChangeCallback(),this}setFromQuaternion(e,t,a){return Cl.makeRotationFromQuaternion(e),this.setFromRotationMatrix(Cl,t,a)}setFromVector3(e,t=this._order){return this.set(e.x,e.y,e.z,t)}reorder(e){return kl.setFromEuler(this),this.setFromQuaternion(kl,e)}equals(e){return e._x===this._x&&e._y===this._y&&e._z===this._z&&e._order===this._order}fromArray(e){return this._x=e[0],this._y=e[1],this._z=e[2],e[3]!==void 0&&(this._order=e[3]),this._onChangeCallback(),this}toArray(e=[],t=0){return e[t]=this._x,e[t+1]=this._y,e[t+2]=this._z,e[t+3]=this._order,e}_onChange(e){return this._onChangeCallback=e,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._order}};Da.DEFAULT_ORDER="XYZ";var hs=class{constructor(){this.mask=1}set(e){this.mask=(1<<e|0)>>>0}enable(e){this.mask|=1<<e|0}enableAll(){this.mask=-1}toggle(e){this.mask^=1<<e|0}disable(e){this.mask&=~(1<<e|0)}disableAll(){this.mask=0}test(e){return(this.mask&e.mask)!==0}isEnabled(e){return(this.mask&(1<<e|0))!==0}},mu=0,Pl=new O,di=new Wt,rn=new ht,Zs=new O,Yi=new O,gu=new O,xu=new Wt,Nl=new O(1,0,0),Fl=new O(0,1,0),Dl=new O(0,0,1),Ll={type:"added"},vu={type:"removed"},fi={type:"childadded",child:null},Uc={type:"childremoved",child:null},Oc=!0,Bc=!0,Ot=class i extends qa{constructor(){super(),this.isObject3D=!0,Object.defineProperty(this,"id",{value:mu++}),this.uuid=Oi(),this.name="",this.type="Object3D",this.parent=null,this.children=[],this.up=i.DEFAULT_UP.clone();let e=new O,t=new Da,a=new Wt,n=new O(1,1,1);function s(){a.setFromEuler(t,!1)}function r(){t.setFromQuaternion(a,void 0,!1)}t._onChange(s),a._onChange(r),Object.defineProperties(this,{position:{configurable:!0,enumerable:!0,value:e},rotation:{configurable:!0,enumerable:!0,value:t},quaternion:{configurable:!0,enumerable:!0,value:a},scale:{configurable:!0,enumerable:!0,value:n},modelViewMatrix:{value:new ht},normalMatrix:{value:new Ye}}),this.matrix=new ht,this.matrixWorld=new ht,this.matrixAutoUpdate=Oc,this.matrixWorldAutoUpdate=Bc,this.matrixWorldNeedsUpdate=!1,this.layers=new hs,this.visible=!0,this.castShadow=!1,this.receiveShadow=!1,this.frustumCulled=!0,this.renderOrder=0,this.animations=[],this.customDepthMaterial=void 0,this.customDistanceMaterial=void 0,this.static=!1,this.userData={},this.pivot=null}onBeforeShadow(){}onAfterShadow(){}onBeforeRender(){}onAfterRender(){}applyMatrix4(e){this.matrixAutoUpdate&&this.updateMatrix(),this.matrix.premultiply(e),this.matrix.decompose(this.position,this.quaternion,this.scale),this.pivot!==null&&this.position.copy(this.pivot).applyMatrix4(this.matrix).sub(this.pivot)}applyQuaternion(e){return this.quaternion.premultiply(e),this}setRotationFromAxisAngle(e,t){this.quaternion.setFromAxisAngle(e,t)}setRotationFromEuler(e){this.quaternion.setFromEuler(e,!0)}setRotationFromMatrix(e){this.quaternion.setFromRotationMatrix(e)}setRotationFromQuaternion(e){this.quaternion.copy(e)}rotateOnAxis(e,t){return di.setFromAxisAngle(e,t),this.quaternion.multiply(di),this}rotateOnWorldAxis(e,t){return di.setFromAxisAngle(e,t),this.quaternion.premultiply(di),this}rotateX(e){return this.rotateOnAxis(Nl,e)}rotateY(e){return this.rotateOnAxis(Fl,e)}rotateZ(e){return this.rotateOnAxis(Dl,e)}translateOnAxis(e,t){return Pl.copy(e).applyQuaternion(this.quaternion),this.position.add(Pl.multiplyScalar(t)),this}translateX(e){return this.translateOnAxis(Nl,e)}translateY(e){return this.translateOnAxis(Fl,e)}translateZ(e){return this.translateOnAxis(Dl,e)}localToWorld(e){return this.updateWorldMatrix(!0,!1),e.applyMatrix4(this.matrixWorld)}worldToLocal(e){return this.updateWorldMatrix(!0,!1),e.applyMatrix4(rn.copy(this.matrixWorld).invert())}lookAt(e,t,a){e.isVector3?Zs.copy(e):Zs.set(e,t,a);let n=this.parent;this.updateWorldMatrix(!0,!1),Yi.setFromMatrixPosition(this.matrixWorld),this.isCamera||this.isLight?rn.lookAt(Yi,Zs,this.up):rn.lookAt(Zs,Yi,this.up),this.quaternion.setFromRotationMatrix(rn),n&&(rn.extractRotation(n.matrixWorld),di.setFromRotationMatrix(rn),this.quaternion.premultiply(di.invert()))}add(e){if(arguments.length>1){for(let t=0;t<arguments.length;t++)this.add(arguments[t]);return this}return e===this?(He("Object3D.add: object can't be added as a child of itself.",e),this):(e&&e.isObject3D?(e.removeFromParent(),e.parent=this,this.children.push(e),e.dispatchEvent(Ll),fi.child=e,this.dispatchEvent(fi),fi.child=null):He("Object3D.add: object not an instance of THREE.Object3D.",e),this)}remove(e){if(arguments.length>1){for(let a=0;a<arguments.length;a++)this.remove(arguments[a]);return this}let t=this.children.indexOf(e);return t!==-1&&(e.parent=null,this.children.splice(t,1),e.dispatchEvent(vu),Uc.child=e,this.dispatchEvent(Uc),Uc.child=null),this}removeFromParent(){let e=this.parent;return e!==null&&e.remove(this),this}clear(){return this.remove(...this.children)}attach(e){return this.updateWorldMatrix(!0,!1),rn.copy(this.matrixWorld).invert(),e.parent!==null&&(e.parent.updateWorldMatrix(!0,!1),rn.multiply(e.parent.matrixWorld)),e.applyMatrix4(rn),e.removeFromParent(),e.parent=this,this.children.push(e),e.updateWorldMatrix(!1,!0),e.dispatchEvent(Ll),fi.child=e,this.dispatchEvent(fi),fi.child=null,this}getObjectById(e){return this.getObjectByProperty("id",e)}getObjectByName(e){return this.getObjectByProperty("name",e)}getObjectByProperty(e,t){if(this[e]===t)return this;for(let a=0,n=this.children.length;a<n;a++){let r=this.children[a].getObjectByProperty(e,t);if(r!==void 0)return r}}getObjectsByProperty(e,t,a=[]){this[e]===t&&a.push(this);let n=this.children;for(let s=0,r=n.length;s<r;s++)n[s].getObjectsByProperty(e,t,a);return a}getWorldPosition(e){return this.updateWorldMatrix(!0,!1),e.setFromMatrixPosition(this.matrixWorld)}getWorldQuaternion(e){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Yi,e,gu),e}getWorldScale(e){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Yi,xu,e),e}getWorldDirection(e){this.updateWorldMatrix(!0,!1);let t=this.matrixWorld.elements;return e.set(t[8],t[9],t[10]).normalize()}raycast(){}intersectsFrustum(){return!0}traverse(e){e(this);let t=this.children;for(let a=0,n=t.length;a<n;a++)t[a].traverse(e)}traverseVisible(e){if(this.visible===!1)return;e(this);let t=this.children;for(let a=0,n=t.length;a<n;a++)t[a].traverseVisible(e)}traverseAncestors(e){let t=this.parent;t!==null&&(e(t),t.traverseAncestors(e))}updateMatrix(){this.matrix.compose(this.position,this.quaternion,this.scale);let e=this.pivot;if(e!==null){let t=e.x,a=e.y,n=e.z,s=this.matrix.elements;s[12]+=t-s[0]*t-s[4]*a-s[8]*n,s[13]+=a-s[1]*t-s[5]*a-s[9]*n,s[14]+=n-s[2]*t-s[6]*a-s[10]*n}this.matrixWorldNeedsUpdate=!0}updateMatrixWorld(e){this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||e)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,e=!0);let t=this.children;for(let a=0,n=t.length;a<n;a++)t[a].updateMatrixWorld(e)}updateWorldMatrix(e,t,a=!1){let n=this.parent;if(e===!0&&n!==null&&n.updateWorldMatrix(!0,!1)===!0&&(a=!0),this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||a)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,a=!0),t===!0){let s=this.children;for(let r=0,c=s.length;r<c;r++)s[r].updateWorldMatrix(!1,!0,a)}return a}toJSON(e){let t=e===void 0||typeof e=="string",a={};t&&(e={geometries:{},materials:{},textures:{},images:{},shapes:{},skeletons:{},animations:{},nodes:{}},a.metadata={version:4.7,type:"Object",generator:"Object3D.toJSON"});let n={};n.uuid=this.uuid,n.type=this.type,n.name=this.name,n.castShadow=this.castShadow,n.receiveShadow=this.receiveShadow,n.visible=this.visible,n.frustumCulled=this.frustumCulled,n.renderOrder=this.renderOrder,n.static=this.static,n.matrixAutoUpdate=this.matrixAutoUpdate,n.matrixWorldAutoUpdate=this.matrixWorldAutoUpdate,Object.keys(this.userData).length>0&&(n.userData=this.userData),n.layers=this.layers.mask,n.matrix=this.matrix.toArray(),n.up=this.up.toArray(),this.pivot!==null&&(n.pivot=this.pivot.toArray()),this.morphTargetDictionary!==void 0&&(n.morphTargetDictionary=Object.assign({},this.morphTargetDictionary)),this.morphTargetInfluences!==void 0&&(n.morphTargetInfluences=this.morphTargetInfluences.slice()),this.isMesh&&(n.count=this.count),this.isInstancedMesh&&(n.type="InstancedMesh",n.instanceMatrix=this.instanceMatrix.toJSON(),this.instanceColor!==null&&(n.instanceColor=this.instanceColor.toJSON()),this.morphTexture!==null&&(n.morphTexture=this.morphTexture.toJSON(e))),this.isBatchedMesh&&(n.type="BatchedMesh",n.perObjectFrustumCulled=this.perObjectFrustumCulled,n.sortObjects=this.sortObjects,n.drawRanges=this._drawRanges,n.reservedRanges=this._reservedRanges,n.geometryInfo=this._geometryInfo.map(c=>({...c,boundingBox:c.boundingBox?c.boundingBox.toJSON():void 0,boundingSphere:c.boundingSphere?c.boundingSphere.toJSON():void 0})),n.instanceInfo=this._instanceInfo.map(c=>({...c})),n.availableInstanceIds=this._availableInstanceIds.slice(),n.availableGeometryIds=this._availableGeometryIds.slice(),n.nextIndexStart=this._nextIndexStart,n.nextVertexStart=this._nextVertexStart,n.geometryCount=this._geometryCount,n.maxInstanceCount=this._maxInstanceCount,n.maxVertexCount=this._maxVertexCount,n.maxIndexCount=this._maxIndexCount,n.geometryInitialized=this._geometryInitialized,n.matricesTexture=this._matricesTexture.toJSON(e),n.indirectTexture=this._indirectTexture.toJSON(e),this._colorsTexture!==null&&(n.colorsTexture=this._colorsTexture.toJSON(e)),this.boundingSphere!==null&&(n.boundingSphere=this.boundingSphere.toJSON()),this.boundingBox!==null&&(n.boundingBox=this.boundingBox.toJSON()));function s(c,o){return c[o.uuid]===void 0&&(c[o.uuid]=o.toJSON(e)),o.uuid}if(this.isScene)this.background&&(this.background.isColor?n.background=this.background.toJSON():this.background.isTexture&&(n.background=this.background.toJSON(e).uuid)),this.environment&&this.environment.isTexture&&this.environment.isRenderTargetTexture!==!0&&(n.environment=this.environment.toJSON(e).uuid);else if(this.isMesh||this.isLine||this.isPoints){n.geometry=s(e.geometries,this.geometry);let c=this.geometry.parameters;if(c!==void 0&&c.shapes!==void 0){let o=c.shapes;if(Array.isArray(o))for(let h=0,d=o.length;h<d;h++){let b=o[h];s(e.shapes,b)}else s(e.shapes,o)}}if(this.isSkinnedMesh&&(n.bindMode=this.bindMode,n.bindMatrix=this.bindMatrix.toArray(),this.skeleton!==void 0&&(s(e.skeletons,this.skeleton),n.skeleton=this.skeleton.uuid)),this.material!==void 0)if(Array.isArray(this.material)){let c=[];for(let o=0,h=this.material.length;o<h;o++)c.push(s(e.materials,this.material[o]));n.material=c}else n.material=s(e.materials,this.material);if(this.children.length>0){n.children=[];for(let c=0;c<this.children.length;c++)n.children.push(this.children[c].toJSON(e).object)}if(this.animations.length>0){n.animations=[];for(let c=0;c<this.animations.length;c++){let o=this.animations[c];n.animations.push(s(e.animations,o))}}if(t){let c=r(e.geometries),o=r(e.materials),h=r(e.textures),d=r(e.images),b=r(e.shapes),m=r(e.skeletons),u=r(e.animations),p=r(e.nodes);c.length>0&&(a.geometries=c),o.length>0&&(a.materials=o),h.length>0&&(a.textures=h),d.length>0&&(a.images=d),b.length>0&&(a.shapes=b),m.length>0&&(a.skeletons=m),u.length>0&&(a.animations=u),p.length>0&&(a.nodes=p)}return a.object=n,a;function r(c){let o=[];for(let h in c){let d=c[h];delete d.metadata,o.push(d)}return o}}clone(e){return new this.constructor().copy(this,e)}copy(e,t=!0){if(this.name=e.name,this.up.copy(e.up),this.position.copy(e.position),this.rotation.order=e.rotation.order,this.quaternion.copy(e.quaternion),this.scale.copy(e.scale),this.pivot=e.pivot!==null?e.pivot.clone():null,this.matrix.copy(e.matrix),this.matrixWorld.copy(e.matrixWorld),this.matrixAutoUpdate=e.matrixAutoUpdate,this.matrixWorldAutoUpdate=e.matrixWorldAutoUpdate,this.matrixWorldNeedsUpdate=e.matrixWorldNeedsUpdate,this.layers.mask=e.layers.mask,this.visible=e.visible,this.castShadow=e.castShadow,this.receiveShadow=e.receiveShadow,this.frustumCulled=e.frustumCulled,this.renderOrder=e.renderOrder,this.static=e.static,this.animations=e.animations.slice(),this.userData=JSON.parse(JSON.stringify(e.userData)),t===!0)for(let a=0;a<e.children.length;a++){let n=e.children[a];this.add(n.clone())}return this}dispose(){this.dispatchEvent({type:"dispose"})}static get DEFAULT_MATRIX_AUTO_UPDATE(){return wa('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.'),Oc}static set DEFAULT_MATRIX_AUTO_UPDATE(e){wa('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.'),Oc=e}static get DEFAULT_MATRIX_WORLD_AUTO_UPDATE(){return wa('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.'),Bc}static set DEFAULT_MATRIX_WORLD_AUTO_UPDATE(e){wa('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.'),Bc=e}};Ot.DEFAULT_UP=new O(0,1,0);var ba=class extends Ot{constructor(){super(),this.isGroup=!0,this.type="Group"}},yu={type:"move"},Ii=class{constructor(){this._targetRay=null,this._grip=null,this._hand=null}getHandSpace(){return this._hand===null&&(this._hand=new ba,this._hand.matrixAutoUpdate=!1,this._hand.visible=!1,this._hand.joints={},this._hand.inputState={pinching:!1}),this._hand}getTargetRaySpace(){return this._targetRay===null&&(this._targetRay=new ba,this._targetRay.matrixAutoUpdate=!1,this._targetRay.visible=!1,this._targetRay.hasLinearVelocity=!1,this._targetRay.linearVelocity=new O,this._targetRay.hasAngularVelocity=!1,this._targetRay.angularVelocity=new O),this._targetRay}getGripSpace(){return this._grip===null&&(this._grip=new ba,this._grip.matrixAutoUpdate=!1,this._grip.visible=!1,this._grip.hasLinearVelocity=!1,this._grip.linearVelocity=new O,this._grip.hasAngularVelocity=!1,this._grip.angularVelocity=new O,this._grip.eventsEnabled=!1),this._grip}dispatchEvent(e){return this._targetRay!==null&&this._targetRay.dispatchEvent(e),this._grip!==null&&this._grip.dispatchEvent(e),this._hand!==null&&this._hand.dispatchEvent(e),this}connect(e){if(e&&e.hand){let t=this._hand;if(t)for(let a of e.hand.values())this._getHandJoint(t,a)}return this.dispatchEvent({type:"connected",data:e}),this}disconnect(e){return this.dispatchEvent({type:"disconnected",data:e}),this._targetRay!==null&&(this._targetRay.visible=!1),this._grip!==null&&(this._grip.visible=!1),this._hand!==null&&(this._hand.visible=!1),this}update(e,t,a){let n=null,s=null,r=null,c=this._targetRay,o=this._grip,h=this._hand;if(e&&t.session.visibilityState!=="visible-blurred"){if(h&&e.hand){r=!0;for(let g of e.hand.values()){let f=t.getJointPose(g,a),l=this._getHandJoint(h,g);f!==null&&(l.matrix.fromArray(f.transform.matrix),l.matrix.decompose(l.position,l.quaternion,l.scale),l.matrixWorldNeedsUpdate=!0,l.jointRadius=f.radius),l.visible=f!==null}let d=h.joints["index-finger-tip"],b=h.joints["thumb-tip"],m=d.position.distanceTo(b.position),u=.02,p=.005;h.inputState.pinching&&m>u+p?(h.inputState.pinching=!1,this.dispatchEvent({type:"pinchend",handedness:e.handedness,target:this})):!h.inputState.pinching&&m<=u-p&&(h.inputState.pinching=!0,this.dispatchEvent({type:"pinchstart",handedness:e.handedness,target:this}))}else o!==null&&e.gripSpace&&(s=t.getPose(e.gripSpace,a),s!==null&&(o.matrix.fromArray(s.transform.matrix),o.matrix.decompose(o.position,o.quaternion,o.scale),o.matrixWorldNeedsUpdate=!0,s.linearVelocity?(o.hasLinearVelocity=!0,o.linearVelocity.copy(s.linearVelocity)):o.hasLinearVelocity=!1,s.angularVelocity?(o.hasAngularVelocity=!0,o.angularVelocity.copy(s.angularVelocity)):o.hasAngularVelocity=!1,o.eventsEnabled&&o.dispatchEvent({type:"gripUpdated",data:e,target:this})));c!==null&&(n=t.getPose(e.targetRaySpace,a),n===null&&s!==null&&(n=s),n!==null&&(c.matrix.fromArray(n.transform.matrix),c.matrix.decompose(c.position,c.quaternion,c.scale),c.matrixWorldNeedsUpdate=!0,n.linearVelocity?(c.hasLinearVelocity=!0,c.linearVelocity.copy(n.linearVelocity)):c.hasLinearVelocity=!1,n.angularVelocity?(c.hasAngularVelocity=!0,c.angularVelocity.copy(n.angularVelocity)):c.hasAngularVelocity=!1,this.dispatchEvent(yu)))}return c!==null&&(c.visible=n!==null),o!==null&&(o.visible=s!==null),h!==null&&(h.visible=r!==null),this}_getHandJoint(e,t){if(e.joints[t.jointName]===void 0){let a=new ba;a.matrixAutoUpdate=!1,a.visible=!1,e.joints[t.jointName]=a,e.add(a)}return e.joints[t.jointName]}},zd={aliceblue:15792383,antiquewhite:16444375,aqua:65535,aquamarine:8388564,azure:15794175,beige:16119260,bisque:16770244,black:0,blanchedalmond:16772045,blue:255,blueviolet:9055202,brown:10824234,burlywood:14596231,cadetblue:6266528,chartreuse:8388352,chocolate:13789470,coral:16744272,cornflowerblue:6591981,cornsilk:16775388,crimson:14423100,cyan:65535,darkblue:139,darkcyan:35723,darkgoldenrod:12092939,darkgray:11119017,darkgreen:25600,darkgrey:11119017,darkkhaki:12433259,darkmagenta:9109643,darkolivegreen:5597999,darkorange:16747520,darkorchid:10040012,darkred:9109504,darksalmon:15308410,darkseagreen:9419919,darkslateblue:4734347,darkslategray:3100495,darkslategrey:3100495,darkturquoise:52945,darkviolet:9699539,deeppink:16716947,deepskyblue:49151,dimgray:6908265,dimgrey:6908265,dodgerblue:2003199,firebrick:11674146,floralwhite:16775920,forestgreen:2263842,fuchsia:16711935,gainsboro:14474460,ghostwhite:16316671,gold:16766720,goldenrod:14329120,gray:8421504,green:32768,greenyellow:11403055,grey:8421504,honeydew:15794160,hotpink:16738740,indianred:13458524,indigo:4915330,ivory:16777200,khaki:15787660,lavender:15132410,lavenderblush:16773365,lawngreen:8190976,lemonchiffon:16775885,lightblue:11393254,lightcoral:15761536,lightcyan:14745599,lightgoldenrodyellow:16448210,lightgray:13882323,lightgreen:9498256,lightgrey:13882323,lightpink:16758465,lightsalmon:16752762,lightseagreen:2142890,lightskyblue:8900346,lightslategray:7833753,lightslategrey:7833753,lightsteelblue:11584734,lightyellow:16777184,lime:65280,limegreen:3329330,linen:16445670,magenta:16711935,maroon:8388608,mediumaquamarine:6737322,mediumblue:205,mediumorchid:12211667,mediumpurple:9662683,mediumseagreen:3978097,mediumslateblue:8087790,mediumspringgreen:64154,mediumturquoise:4772300,mediumvioletred:13047173,midnightblue:1644912,mintcream:16121850,mistyrose:16770273,moccasin:16770229,navajowhite:16768685,navy:128,oldlace:16643558,olive:8421376,olivedrab:7048739,orange:16753920,orangered:16729344,orchid:14315734,palegoldenrod:15657130,palegreen:10025880,paleturquoise:11529966,palevioletred:14381203,papayawhip:16773077,peachpuff:16767673,peru:13468991,pink:16761035,plum:14524637,powderblue:11591910,purple:8388736,rebeccapurple:6697881,red:16711680,rosybrown:12357519,royalblue:4286945,saddlebrown:9127187,salmon:16416882,sandybrown:16032864,seagreen:3050327,seashell:16774638,sienna:10506797,silver:12632256,skyblue:8900331,slateblue:6970061,slategray:7372944,slategrey:7372944,snow:16775930,springgreen:65407,steelblue:4620980,tan:13808780,teal:32896,thistle:14204888,tomato:16737095,turquoise:4251856,violet:15631086,wheat:16113331,white:16777215,whitesmoke:16119285,yellow:16776960,yellowgreen:10145074},ka={h:0,s:0,l:0},jn={h:0,s:0,l:0};function jc(i,e,t){return t<0&&(t+=1),t>1&&(t-=1),t<1/6?i+(e-i)*6*t:t<1/2?e:t<2/3?i+(e-i)*6*(2/3-t):i}var Ke=class{constructor(e,t,a){return this.isColor=!0,this.r=1,this.g=1,this.b=1,this.set(e,t,a)}set(e,t,a){if(t===void 0&&a===void 0){let n=e;n&&n.isColor?this.copy(n):typeof n=="number"?this.setHex(n):typeof n=="string"&&this.setStyle(n)}else this.setRGB(e,t,a);return this}setScalar(e){return this.r=e,this.g=e,this.b=e,this}setHex(e,t=Xt){return e=Math.floor(e),this.r=(e>>16&255)/255,this.g=(e>>8&255)/255,this.b=(e&255)/255,ct.colorSpaceToWorking(this,t),this}setRGB(e,t,a,n=ct.workingColorSpace){return this.r=e,this.g=t,this.b=a,ct.colorSpaceToWorking(this,n),this}setHSL(e,t,a,n=ct.workingColorSpace){if(e=cu(e,1),t=tt(t,0,1),a=tt(a,0,1),t===0)this.r=this.g=this.b=a;else{let s=a<=.5?a*(1+t):a+t-a*t,r=2*a-s;this.r=jc(r,s,e+1/3),this.g=jc(r,s,e),this.b=jc(r,s,e-1/3)}return ct.colorSpaceToWorking(this,n),this}setStyle(e,t=Xt){function a(s){s!==void 0&&parseFloat(s)<1&&We("Color: Alpha component of "+e+" will be ignored.")}let n;if(n=/^(\w+)\(([^\)]*)\)/.exec(e)){let s,r=n[1],c=n[2];switch(r){case"rgb":case"rgba":if(s=/^\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(c))return a(s[4]),this.setRGB(Math.min(255,parseInt(s[1],10))/255,Math.min(255,parseInt(s[2],10))/255,Math.min(255,parseInt(s[3],10))/255,t);if(s=/^\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(c))return a(s[4]),this.setRGB(Math.min(100,parseFloat(s[1]))/100,Math.min(100,parseFloat(s[2]))/100,Math.min(100,parseFloat(s[3]))/100,t);break;case"hsl":case"hsla":if(s=/^\s*([+-]?(?:\d+(?:\.\d+)?|\.\d+))\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(c))return a(s[4]),this.setHSL(parseFloat(s[1])/360,parseFloat(s[2])/100,parseFloat(s[3])/100,t);break;default:We("Color: Unknown color model "+e)}}else if(n=/^\#([A-Fa-f\d]+)$/.exec(e)){let s=n[1],r=s.length;if(r===3)return this.setRGB(parseInt(s.charAt(0),16)/15,parseInt(s.charAt(1),16)/15,parseInt(s.charAt(2),16)/15,t);if(r===6)return this.setHex(parseInt(s,16),t);We("Color: Invalid hex color "+e)}else if(e&&e.length>0)return this.setColorName(e,t);return this}setColorName(e,t=Xt){let a=zd[e.toLowerCase()];return a!==void 0?this.setHex(a,t):We("Color: Unknown color "+e),this}clone(){return new this.constructor(this.r,this.g,this.b)}copy(e){return this.r=e.r,this.g=e.g,this.b=e.b,this}copySRGBToLinear(e){return this.r=dn(e.r),this.g=dn(e.g),this.b=dn(e.b),this}copyLinearToSRGB(e){return this.r=wi(e.r),this.g=wi(e.g),this.b=wi(e.b),this}convertSRGBToLinear(){return this.copySRGBToLinear(this),this}convertLinearToSRGB(){return this.copyLinearToSRGB(this),this}getHex(e=Xt){return ct.workingToColorSpace($t.copy(this),e),Math.round(tt($t.r*255,0,255))*65536+Math.round(tt($t.g*255,0,255))*256+Math.round(tt($t.b*255,0,255))}getHexString(e=Xt){return("000000"+this.getHex(e).toString(16)).slice(-6)}getHSL(e,t=ct.workingColorSpace){ct.workingToColorSpace($t.copy(this),t);let a=$t.r,n=$t.g,s=$t.b,r=Math.max(a,n,s),c=Math.min(a,n,s),o,h,d=(c+r)/2;if(c===r)o=0,h=0;else{let b=r-c;switch(h=d<=.5?b/(r+c):b/(2-r-c),r){case a:o=(n-s)/b+(n<s?6:0);break;case n:o=(s-a)/b+2;break;case s:o=(a-n)/b+4;break}o/=6}return e.h=o,e.s=h,e.l=d,e}getRGB(e,t=ct.workingColorSpace){return ct.workingToColorSpace($t.copy(this),t),e.r=$t.r,e.g=$t.g,e.b=$t.b,e}getStyle(e=Xt){ct.workingToColorSpace($t.copy(this),e);let t=$t.r,a=$t.g,n=$t.b;return e!==Xt?`color(${e} ${t.toFixed(3)} ${a.toFixed(3)} ${n.toFixed(3)})`:`rgb(${Math.round(t*255)},${Math.round(a*255)},${Math.round(n*255)})`}offsetHSL(e,t,a){return this.getHSL(ka),this.setHSL(ka.h+e,ka.s+t,ka.l+a)}add(e){return this.r+=e.r,this.g+=e.g,this.b+=e.b,this}addColors(e,t){return this.r=e.r+t.r,this.g=e.g+t.g,this.b=e.b+t.b,this}addScalar(e){return this.r+=e,this.g+=e,this.b+=e,this}sub(e){return this.r=Math.max(0,this.r-e.r),this.g=Math.max(0,this.g-e.g),this.b=Math.max(0,this.b-e.b),this}multiply(e){return this.r*=e.r,this.g*=e.g,this.b*=e.b,this}multiplyScalar(e){return this.r*=e,this.g*=e,this.b*=e,this}lerp(e,t){return this.r+=(e.r-this.r)*t,this.g+=(e.g-this.g)*t,this.b+=(e.b-this.b)*t,this}lerpColors(e,t,a){return this.r=e.r+(t.r-e.r)*a,this.g=e.g+(t.g-e.g)*a,this.b=e.b+(t.b-e.b)*a,this}lerpHSL(e,t){this.getHSL(ka),e.getHSL(jn),ka.s===0&&(ka.h=jn.h),jn.s===0&&(jn.h=ka.h);let a=Nc(ka.h,jn.h,t),n=Nc(ka.s,jn.s,t),s=Nc(ka.l,jn.l,t);return this.setHSL(a,n,s),this}setFromVector3(e){return this.r=e.x,this.g=e.y,this.b=e.z,this}applyMatrix3(e){let t=this.r,a=this.g,n=this.b,s=e.elements;return this.r=s[0]*t+s[3]*a+s[6]*n,this.g=s[1]*t+s[4]*a+s[7]*n,this.b=s[2]*t+s[5]*a+s[8]*n,this}equals(e){return e.r===this.r&&e.g===this.g&&e.b===this.b}fromArray(e,t=0){return this.r=e[t],this.g=e[t+1],this.b=e[t+2],this}toArray(e=[],t=0){return e[t]=this.r,e[t+1]=this.g,e[t+2]=this.b,e}fromBufferAttribute(e,t){return this.r=e.getX(t),this.g=e.getY(t),this.b=e.getZ(t),this}toJSON(){return this.getHex()}*[Symbol.iterator](){yield this.r,yield this.g,yield this.b}},$t=new Ke;Ke.NAMES=zd;var Jn=class extends Ot{constructor(){super(),this.isScene=!0,this.type="Scene",this.background=null,this.environment=null,this.fog=null,this.backgroundBlurriness=0,this.backgroundIntensity=1,this.backgroundRotation=new Da,this.environmentIntensity=1,this.environmentRotation=new Da,this.overrideMaterial=null,typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}copy(e,t){return super.copy(e,t),this.background=e.background!==null?e.background.clone():null,this.environment=e.environment!==null?e.environment.clone():null,this.fog=e.fog!==null?e.fog.clone():null,this.backgroundBlurriness=e.backgroundBlurriness,this.backgroundIntensity=e.backgroundIntensity,this.backgroundRotation.copy(e.backgroundRotation),this.environmentIntensity=e.environmentIntensity,this.environmentRotation.copy(e.environmentRotation),this.overrideMaterial=e.overrideMaterial!==null?e.overrideMaterial.clone():null,this.matrixAutoUpdate=e.matrixAutoUpdate,this}toJSON(e){let t=super.toJSON(e);return this.fog!==null&&(t.object.fog=this.fog.toJSON()),t.object.backgroundBlurriness=this.backgroundBlurriness,t.object.backgroundIntensity=this.backgroundIntensity,t.object.backgroundRotation=this.backgroundRotation.toArray(),t.object.environmentIntensity=this.environmentIntensity,t.object.environmentRotation=this.environmentRotation.toArray(),t}},Pa=new O,on=new O,Gc=new O,cn=new O,ui=new O,bi=new O,zl=new O,Hc=new O,Vc=new O,Wc=new O,qc=new at,Xc=new at,Jc=new at,ls=class i{constructor(e=new O,t=new O,a=new O){this.a=e,this.b=t,this.c=a}static getNormal(e,t,a,n){n.subVectors(a,t),Pa.subVectors(e,t),n.cross(Pa);let s=n.lengthSq();return s>0?n.multiplyScalar(1/Math.sqrt(s)):n.set(0,0,0)}static getBarycoord(e,t,a,n,s){Pa.subVectors(n,t),on.subVectors(a,t),Gc.subVectors(e,t);let r=Pa.dot(Pa),c=Pa.dot(on),o=Pa.dot(Gc),h=on.dot(on),d=on.dot(Gc),b=r*h-c*c;if(b===0)return s.set(0,0,0),null;let m=1/b,u=(h*o-c*d)*m,p=(r*d-c*o)*m;return s.set(1-u-p,p,u)}static containsPoint(e,t,a,n){return this.getBarycoord(e,t,a,n,cn)===null?!1:cn.x>=0&&cn.y>=0&&cn.x+cn.y<=1}static getInterpolation(e,t,a,n,s,r,c,o){return this.getBarycoord(e,t,a,n,cn)===null?(o.x=0,o.y=0,"z"in o&&(o.z=0),"w"in o&&(o.w=0),null):(o.setScalar(0),o.addScaledVector(s,cn.x),o.addScaledVector(r,cn.y),o.addScaledVector(c,cn.z),o)}static getInterpolatedAttribute(e,t,a,n,s,r){return qc.setScalar(0),Xc.setScalar(0),Jc.setScalar(0),qc.fromBufferAttribute(e,t),Xc.fromBufferAttribute(e,a),Jc.fromBufferAttribute(e,n),r.setScalar(0),r.addScaledVector(qc,s.x),r.addScaledVector(Xc,s.y),r.addScaledVector(Jc,s.z),r}static isFrontFacing(e,t,a,n){return Pa.subVectors(a,t),on.subVectors(e,t),Pa.cross(on).dot(n)<0}set(e,t,a){return this.a.copy(e),this.b.copy(t),this.c.copy(a),this}setFromPointsAndIndices(e,t,a,n){return this.a.copy(e[t]),this.b.copy(e[a]),this.c.copy(e[n]),this}setFromAttributeAndIndices(e,t,a,n){return this.a.fromBufferAttribute(e,t),this.b.fromBufferAttribute(e,a),this.c.fromBufferAttribute(e,n),this}clone(){return new this.constructor().copy(this)}copy(e){return this.a.copy(e.a),this.b.copy(e.b),this.c.copy(e.c),this}getArea(){return Pa.subVectors(this.c,this.b),on.subVectors(this.a,this.b),Pa.cross(on).length()*.5}getMidpoint(e){return e.addVectors(this.a,this.b).add(this.c).multiplyScalar(1/3)}getNormal(e){return i.getNormal(this.a,this.b,this.c,e)}getPlane(e){return e.setFromCoplanarPoints(this.a,this.b,this.c)}getBarycoord(e,t){return i.getBarycoord(e,this.a,this.b,this.c,t)}getInterpolation(e,t,a,n,s){return i.getInterpolation(e,this.a,this.b,this.c,t,a,n,s)}containsPoint(e){return i.containsPoint(e,this.a,this.b,this.c)}isFrontFacing(e){return i.isFrontFacing(this.a,this.b,this.c,e)}intersectsBox(e){return e.intersectsTriangle(this)}closestPointToPoint(e,t){let a=this.a,n=this.b,s=this.c,r,c;ui.subVectors(n,a),bi.subVectors(s,a),Hc.subVectors(e,a);let o=ui.dot(Hc),h=bi.dot(Hc);if(o<=0&&h<=0)return t.copy(a);Vc.subVectors(e,n);let d=ui.dot(Vc),b=bi.dot(Vc);if(d>=0&&b<=d)return t.copy(n);let m=o*b-d*h;if(m<=0&&o>=0&&d<=0&&o-d>0)return r=o/(o-d),t.copy(a).addScaledVector(ui,r);Wc.subVectors(e,s);let u=ui.dot(Wc),p=bi.dot(Wc);if(p>=0&&u<=p)return t.copy(s);let g=u*h-o*p;if(g<=0&&h>=0&&p<=0)return c=h/(h-p),t.copy(a).addScaledVector(bi,c);let f=d*p-u*b;if(f<=0&&b-d>=0&&u-p>=0)return zl.subVectors(s,n),c=(b-d)/(b-d+(u-p)),t.copy(n).addScaledVector(zl,c);let l=1/(f+g+m);return r=g*l,c=m*l,t.copy(a).addScaledVector(ui,r).addScaledVector(bi,c)}equals(e){return e.a.equals(this.a)&&e.b.equals(this.b)&&e.c.equals(this.c)}},Xa=class{constructor(e=new O(1/0,1/0,1/0),t=new O(-1/0,-1/0,-1/0)){this.isBox3=!0,this.min=e,this.max=t}set(e,t){return this.min.copy(e),this.max.copy(t),this}setFromArray(e){this.makeEmpty();for(let t=0,a=e.length;t<a;t+=3)this.expandByPoint(Na.fromArray(e,t));return this}setFromBufferAttribute(e){this.makeEmpty();for(let t=0,a=e.count;t<a;t++)this.expandByPoint(Na.fromBufferAttribute(e,t));return this}setFromPoints(e){this.makeEmpty();for(let t=0,a=e.length;t<a;t++)this.expandByPoint(e[t]);return this}setFromCenterAndSize(e,t){let a=Na.copy(t).multiplyScalar(.5);return this.min.copy(e).sub(a),this.max.copy(e).add(a),this}setFromObject(e,t=!1){return this.makeEmpty(),this.expandByObject(e,t)}clone(){return new this.constructor().copy(this)}copy(e){return this.min.copy(e.min),this.max.copy(e.max),this}makeEmpty(){return this.min.x=this.min.y=this.min.z=1/0,this.max.x=this.max.y=this.max.z=-1/0,this}isEmpty(){return this.max.x<this.min.x||this.max.y<this.min.y||this.max.z<this.min.z}getCenter(e){return this.isEmpty()?e.set(0,0,0):e.addVectors(this.min,this.max).multiplyScalar(.5)}getSize(e){return this.isEmpty()?e.set(0,0,0):e.subVectors(this.max,this.min)}expandByPoint(e){return this.min.min(e),this.max.max(e),this}expandByVector(e){return this.min.sub(e),this.max.add(e),this}expandByScalar(e){return this.min.addScalar(-e),this.max.addScalar(e),this}expandByObject(e,t=!1){e.updateWorldMatrix(!1,!1);let a=e.geometry;if(a!==void 0){let s=a.getAttribute("position");if(t===!0&&s!==void 0&&e.isInstancedMesh!==!0&&e.isBatchedMesh!==!0)for(let r=0,c=s.count;r<c;r++)e.isMesh===!0?e.getVertexPosition(r,Na):Na.fromBufferAttribute(s,r),Na.applyMatrix4(e.matrixWorld),this.expandByPoint(Na);else e.boundingBox!==void 0?(e.boundingBox===null&&e.computeBoundingBox(),Qs.copy(e.boundingBox)):(a.boundingBox===null&&a.computeBoundingBox(),Qs.copy(a.boundingBox)),Qs.applyMatrix4(e.matrixWorld),this.union(Qs)}let n=e.children;for(let s=0,r=n.length;s<r;s++)this.expandByObject(n[s],t);return this}containsPoint(e){return e.x>=this.min.x&&e.x<=this.max.x&&e.y>=this.min.y&&e.y<=this.max.y&&e.z>=this.min.z&&e.z<=this.max.z}containsBox(e){return this.min.x<=e.min.x&&e.max.x<=this.max.x&&this.min.y<=e.min.y&&e.max.y<=this.max.y&&this.min.z<=e.min.z&&e.max.z<=this.max.z}getParameter(e,t){return t.set((e.x-this.min.x)/(this.max.x-this.min.x),(e.y-this.min.y)/(this.max.y-this.min.y),(e.z-this.min.z)/(this.max.z-this.min.z))}intersectsBox(e){return e.max.x>=this.min.x&&e.min.x<=this.max.x&&e.max.y>=this.min.y&&e.min.y<=this.max.y&&e.max.z>=this.min.z&&e.min.z<=this.max.z}intersectsSphere(e){return e.isEmpty()?!1:(this.clampPoint(e.center,Na),Na.distanceToSquared(e.center)<=e.radius*e.radius)}intersectsPlane(e){let t,a;return e.normal.x>0?(t=e.normal.x*this.min.x,a=e.normal.x*this.max.x):(t=e.normal.x*this.max.x,a=e.normal.x*this.min.x),e.normal.y>0?(t+=e.normal.y*this.min.y,a+=e.normal.y*this.max.y):(t+=e.normal.y*this.max.y,a+=e.normal.y*this.min.y),e.normal.z>0?(t+=e.normal.z*this.min.z,a+=e.normal.z*this.max.z):(t+=e.normal.z*this.max.z,a+=e.normal.z*this.min.z),t<=-e.constant&&a>=-e.constant}intersectsTriangle(e){if(this.isEmpty()||(this.getCenter(Zi),$s.subVectors(this.max,Zi),pi.subVectors(e.a,Zi),mi.subVectors(e.b,Zi),gi.subVectors(e.c,Zi),!Kc(Mu,pi,mi,gi,$s)))return!1;Sn.subVectors(mi,pi),An.subVectors(gi,mi),Gn.subVectors(pi,gi);let t=[0,-Sn.z,Sn.y,0,-An.z,An.y,0,-Gn.z,Gn.y,Sn.z,0,-Sn.x,An.z,0,-An.x,Gn.z,0,-Gn.x,-Sn.y,Sn.x,0,-An.y,An.x,0,-Gn.y,Gn.x,0];return Kc(t,pi,mi,gi,$s)?(er.crossVectors(Sn,An),t=[er.x,er.y,er.z],Kc(t,pi,mi,gi,$s)):!1}clampPoint(e,t){return t.copy(e).clamp(this.min,this.max)}distanceToPoint(e){return this.clampPoint(e,Na).distanceTo(e)}getBoundingSphere(e){return this.isEmpty()?e.makeEmpty():(this.getCenter(e.center),e.radius=this.getSize(Na).length()*.5),e}intersect(e){return this.min.max(e.min),this.max.min(e.max),this.isEmpty()&&this.makeEmpty(),this}union(e){return this.min.min(e.min),this.max.max(e.max),this}applyMatrix4(e){return this.isEmpty()?this:(hn[0].set(this.min.x,this.min.y,this.min.z).applyMatrix4(e),hn[1].set(this.min.x,this.min.y,this.max.z).applyMatrix4(e),hn[2].set(this.min.x,this.max.y,this.min.z).applyMatrix4(e),hn[3].set(this.min.x,this.max.y,this.max.z).applyMatrix4(e),hn[4].set(this.max.x,this.min.y,this.min.z).applyMatrix4(e),hn[5].set(this.max.x,this.min.y,this.max.z).applyMatrix4(e),hn[6].set(this.max.x,this.max.y,this.min.z).applyMatrix4(e),hn[7].set(this.max.x,this.max.y,this.max.z).applyMatrix4(e),this.setFromPoints(hn),this)}translate(e){return this.min.add(e),this.max.add(e),this}equals(e){return e.min.equals(this.min)&&e.max.equals(this.max)}toJSON(){return{min:this.min.toArray(),max:this.max.toArray()}}fromJSON(e){return this.min.fromArray(e.min),this.max.fromArray(e.max),this}},hn=[new O,new O,new O,new O,new O,new O,new O,new O],Na=new O,Qs=new Xa,pi=new O,mi=new O,gi=new O,Sn=new O,An=new O,Gn=new O,Zi=new O,$s=new O,er=new O,Hn=new O,Mu=[1,0,0,0,1,0,0,0,1];function Kc(i,e,t,a,n){for(let s=0,r=i.length-3;s<=r;s+=3){Hn.fromArray(i,s);let c=n.x*Math.abs(Hn.x)+n.y*Math.abs(Hn.y)+n.z*Math.abs(Hn.z),o=e.dot(Hn),h=t.dot(Hn),d=a.dot(Hn);if(Math.max(-Math.max(o,h,d),Math.min(o,h,d))>c)return!1}return!0}var Pt=new O,tr=new se,_u=0,Nt=class extends qa{constructor(e,t,a=!1){if(super(),Array.isArray(e))throw new TypeError("THREE.BufferAttribute: array should be a Typed Array.");this.isBufferAttribute=!0,Object.defineProperty(this,"id",{value:_u++}),this.name="",this.array=e,this.itemSize=t,this.count=e!==void 0?e.length/t:0,this.normalized=a,this.usage=Pd,this.updateRanges=[],this.gpuType=va,this.version=0,this._normalizationScale=e!==void 0?Bh(e):void 0}onUploadCallback(){}set needsUpdate(e){e===!0&&this.version++}setUsage(e){return this.usage=e,this}addUpdateRange(e,t){this.updateRanges.push({start:e,count:t})}clearUpdateRanges(){this.updateRanges.length=0}copy(e){return this.name=e.name,this.array=new e.array.constructor(e.array),this.itemSize=e.itemSize,this.count=e.count,this.normalized=e.normalized,this.usage=e.usage,this.gpuType=e.gpuType,this._normalizationScale=e._normalizationScale,this}copyAt(e,t,a){e*=this.itemSize,a*=t.itemSize;for(let n=0,s=this.itemSize;n<s;n++)this.array[e+n]=t.array[a+n];return this}copyArray(e){return this.array.set(e),this}applyMatrix3(e){if(this.itemSize===2)for(let t=0,a=this.count;t<a;t++)tr.fromBufferAttribute(this,t),tr.applyMatrix3(e),this.setXY(t,tr.x,tr.y);else if(this.itemSize===3)for(let t=0,a=this.count;t<a;t++)Pt.fromBufferAttribute(this,t),Pt.applyMatrix3(e),this.setXYZ(t,Pt.x,Pt.y,Pt.z);return this}applyMatrix4(e){for(let t=0,a=this.count;t<a;t++)Pt.fromBufferAttribute(this,t),Pt.applyMatrix4(e),this.setXYZ(t,Pt.x,Pt.y,Pt.z);return this}applyNormalMatrix(e){for(let t=0,a=this.count;t<a;t++)Pt.fromBufferAttribute(this,t),Pt.applyNormalMatrix(e),this.setXYZ(t,Pt.x,Pt.y,Pt.z);return this}transformDirection(e){for(let t=0,a=this.count;t<a;t++)Pt.fromBufferAttribute(this,t),Pt.transformDirection(e),this.setXYZ(t,Pt.x,Pt.y,Pt.z);return this}set(e,t=0){return this.array.set(e,t),this}getComponent(e,t){let a=this.array[e*this.itemSize+t];return this.normalized&&(a=this._denormalize(a)),a}setComponent(e,t,a){return this.normalized&&(a=this._normalize(a)),this.array[e*this.itemSize+t]=a,this}getX(e){let t=this.array[e*this.itemSize];return this.normalized&&(t=this._denormalize(t)),t}setX(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize]=t,this}getY(e){let t=this.array[e*this.itemSize+1];return this.normalized&&(t=this._denormalize(t)),t}setY(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+1]=t,this}getZ(e){let t=this.array[e*this.itemSize+2];return this.normalized&&(t=this._denormalize(t)),t}setZ(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+2]=t,this}getW(e){let t=this.array[e*this.itemSize+3];return this.normalized&&(t=this._denormalize(t)),t}setW(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+3]=t,this}setXY(e,t,a){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),a=this._normalize(a)),this.array[e+0]=t,this.array[e+1]=a,this}setXYZ(e,t,a,n){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),a=this._normalize(a),n=this._normalize(n)),this.array[e+0]=t,this.array[e+1]=a,this.array[e+2]=n,this}setXYZW(e,t,a,n,s){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),a=this._normalize(a),n=this._normalize(n),s=this._normalize(s)),this.array[e+0]=t,this.array[e+1]=a,this.array[e+2]=n,this.array[e+3]=s,this}onUpload(e){return this.onUploadCallback=e,this}clone(){return new this.constructor(this.array,this.itemSize).copy(this)}toJSON(){let e={itemSize:this.itemSize,type:this.array.constructor.name,array:Array.from(this.array),normalized:this.normalized};return e.name=this.name,e.usage=this.usage,e.gpuType=this.gpuType,e}dispose(){this.dispatchEvent({type:"dispose"})}_denormalize(e){let t=this._normalizationScale;return t!==void 0?Math.max(e/t,-1):hu(e,this.array)}_normalize(e){let t=this._normalizationScale;return t!==void 0?Math.round(e*t):lu(e,this.array)}};var ds=class extends Nt{constructor(e,t,a){super(new Uint16Array(e),t,a)}};var fs=class extends Nt{constructor(e,t,a){super(new Uint32Array(e),t,a)}};var Ue=class extends Nt{constructor(e,t,a){super(new Float32Array(e),t,a)}},wu=new Xa,Qi=new O,Yc=new O,Ja=class{constructor(e=new O,t=-1){this.isSphere=!0,this.center=e,this.radius=t}set(e,t){return this.center.copy(e),this.radius=t,this}setFromPoints(e,t){let a=this.center;t!==void 0?a.copy(t):wu.setFromPoints(e).getCenter(a);let n=0;for(let s=0,r=e.length;s<r;s++)n=Math.max(n,a.distanceToSquared(e[s]));return this.radius=Math.sqrt(n),this}copy(e){return this.center.copy(e.center),this.radius=e.radius,this}isEmpty(){return this.radius<0}makeEmpty(){return this.center.set(0,0,0),this.radius=-1,this}containsPoint(e){return this.radius>=0&&e.distanceToSquared(this.center)<=this.radius*this.radius}distanceToPoint(e){return e.distanceTo(this.center)-this.radius}intersectsSphere(e){if(this.isEmpty()||e.isEmpty())return!1;let t=this.radius+e.radius;return e.center.distanceToSquared(this.center)<=t*t}intersectsBox(e){return e.intersectsSphere(this)}intersectsPlane(e){return Math.abs(e.distanceToPoint(this.center))<=this.radius}clampPoint(e,t){let a=this.center.distanceToSquared(e);return t.copy(e),a>this.radius*this.radius&&(t.sub(this.center).normalize(),t.multiplyScalar(this.radius).add(this.center)),t}getBoundingBox(e){return this.isEmpty()?(e.makeEmpty(),e):(e.set(this.center,this.center),e.expandByScalar(this.radius),e)}applyMatrix4(e){return this.center.applyMatrix4(e),this.radius=this.radius*e.getMaxScaleOnAxis(),this}translate(e){return this.center.add(e),this}expandByPoint(e){if(this.isEmpty())return this.center.copy(e),this.radius=0,this;Qi.subVectors(e,this.center);let t=Qi.lengthSq();if(t>this.radius*this.radius){let a=Math.sqrt(t),n=(a-this.radius)*.5;this.center.addScaledVector(Qi,n/a),this.radius+=n}return this}union(e){return e.isEmpty()?this:this.isEmpty()?(this.copy(e),this):(this.center.equals(e.center)===!0?this.radius=Math.max(this.radius,e.radius):(Yc.subVectors(e.center,this.center).setLength(e.radius),this.expandByPoint(Qi.copy(e.center).add(Yc)),this.expandByPoint(Qi.copy(e.center).sub(Yc))),this)}equals(e){return e.center.equals(this.center)&&e.radius===this.radius}clone(){return new this.constructor().copy(this)}toJSON(){return{radius:this.radius,center:this.center.toArray()}}fromJSON(e){return this.radius=e.radius,this.center.fromArray(e.center),this}},Su=0,Ma=new ht,Zc=new Ot,xi=new O,ua=new Xa,$i=new Xa,ja=new O,ar=new O,nr=new O,yt=class i extends qa{constructor(){super(),this.isBufferGeometry=!0,Object.defineProperty(this,"id",{value:Su++}),this.uuid=Oi(),this.name="",this.type="BufferGeometry",this.index=null,this.indirect=null,this.indirectOffset=0,this.attributes={},this.morphAttributes={},this.morphTargetsRelative=!1,this.groups=[],this.boundingBox=null,this.boundingSphere=null,this.drawRange={start:0,count:1/0},this.userData={},this._transformed=!1}getIndex(){return this.index}setIndex(e){return Array.isArray(e)?this.index=new(su(e)?fs:ds)(e,1):this.index=e,this}setIndirect(e,t=0){return this.indirect=e,this.indirectOffset=t,this}getIndirect(){return this.indirect}getAttribute(e){return this.attributes[e]}setAttribute(e,t){return this.attributes[e]=t,this}deleteAttribute(e){return delete this.attributes[e],this}hasAttribute(e){return this.attributes[e]!==void 0}addGroup(e,t,a=0){this.groups.push({start:e,count:t,materialIndex:a})}clearGroups(){this.groups=[]}setDrawRange(e,t){this.drawRange.start=e,this.drawRange.count=t}applyMatrix4(e){let t=this.attributes.position;t!==void 0&&(t.applyMatrix4(e),t.needsUpdate=!0);let a=this.attributes.normal;if(a!==void 0){let s=new Ye().getNormalMatrix(e);a.applyNormalMatrix(s),a.needsUpdate=!0}let n=this.attributes.tangent;return n!==void 0&&(n.transformDirection(e),n.needsUpdate=!0),this.boundingBox!==null&&this.computeBoundingBox(),this.boundingSphere!==null&&this.computeBoundingSphere(),this._transformed=!0,this}applyQuaternion(e){return Ma.makeRotationFromQuaternion(e),this.applyMatrix4(Ma),this}rotateX(e){return Ma.makeRotationX(e),this.applyMatrix4(Ma),this}rotateY(e){return Ma.makeRotationY(e),this.applyMatrix4(Ma),this}rotateZ(e){return Ma.makeRotationZ(e),this.applyMatrix4(Ma),this}translate(e,t,a){return Ma.makeTranslation(e,t,a),this.applyMatrix4(Ma),this}scale(e,t,a){return Ma.makeScale(e,t,a),this.applyMatrix4(Ma),this}lookAt(e){return Zc.lookAt(e),Zc.updateMatrix(),this.applyMatrix4(Zc.matrix),this}center(){return this.computeBoundingBox(),this.boundingBox.getCenter(xi).negate(),this.translate(xi.x,xi.y,xi.z),this}setFromPoints(e){let t=this.getAttribute("position");if(t===void 0){let a=[];for(let n=0,s=e.length;n<s;n++){let r=e[n];a.push(r.x,r.y,r.z||0)}this.setAttribute("position",new Ue(a,3))}else{let a=Math.min(e.length,t.count);for(let n=0;n<a;n++){let s=e[n];t.setXYZ(n,s.x,s.y,s.z||0)}e.length>t.count&&We("BufferGeometry: Buffer size too small for points data. Use .dispose() and create a new geometry."),t.needsUpdate=!0}return this}computeBoundingBox(){this.boundingBox===null&&(this.boundingBox=new Xa);let e=this.attributes.position,t=this.morphAttributes.position;if(e&&e.isGLBufferAttribute){He("BufferGeometry.computeBoundingBox(): GLBufferAttribute requires a manual bounding box.",this),this.boundingBox.set(new O(-1/0,-1/0,-1/0),new O(1/0,1/0,1/0));return}if(e!==void 0){if(this.boundingBox.setFromBufferAttribute(e),t)for(let a=0,n=t.length;a<n;a++){let s=t[a];ua.setFromBufferAttribute(s),this.morphTargetsRelative?(ar.addVectors(this.boundingBox.min,ua.min),nr.addVectors(this.boundingBox.max,ua.max),this.boundingBox.expandByPoint(ar),this.boundingBox.expandByPoint(nr)):(this.boundingBox.expandByPoint(ua.min),this.boundingBox.expandByPoint(ua.max))}}else this.boundingBox.makeEmpty();(isNaN(this.boundingBox.min.x)||isNaN(this.boundingBox.min.y)||isNaN(this.boundingBox.min.z))&&He('BufferGeometry.computeBoundingBox(): Computed min/max have NaN values. The "position" attribute is likely to have NaN values.',this)}computeBoundingSphere(){this.boundingSphere===null&&(this.boundingSphere=new Ja);let e=this.attributes.position,t=this.morphAttributes.position;if(e&&e.isGLBufferAttribute){He("BufferGeometry.computeBoundingSphere(): GLBufferAttribute requires a manual bounding sphere.",this),this.boundingSphere.set(new O,1/0);return}if(e){let a=this.boundingSphere.center;if(ua.setFromBufferAttribute(e),t)for(let s=0,r=t.length;s<r;s++){let c=t[s];$i.setFromBufferAttribute(c),this.morphTargetsRelative?(ar.addVectors(ua.min,$i.min),nr.addVectors(ua.max,$i.max),ua.expandByPoint(ar),ua.expandByPoint(nr)):(ua.expandByPoint($i.min),ua.expandByPoint($i.max))}ua.getCenter(a);let n=0;for(let s=0,r=e.count;s<r;s++)ja.fromBufferAttribute(e,s),n=Math.max(n,a.distanceToSquared(ja));if(t)for(let s=0,r=t.length;s<r;s++){let c=t[s],o=this.morphTargetsRelative;for(let h=0,d=c.count;h<d;h++)ja.fromBufferAttribute(c,h),o&&(xi.fromBufferAttribute(e,h),ja.add(xi)),n=Math.max(n,a.distanceToSquared(ja))}this.boundingSphere.radius=Math.sqrt(n),isNaN(this.boundingSphere.radius)&&He('BufferGeometry.computeBoundingSphere(): Computed radius is NaN. The "position" attribute is likely to have NaN values.',this)}}computeTangents(){let e=this.index,t=this.attributes;if(e===null||t.position===void 0||t.normal===void 0||t.uv===void 0){He("BufferGeometry: .computeTangents() failed. Missing required attributes (index, position, normal or uv)");return}let a=t.position,n=t.normal,s=t.uv,r=this.getAttribute("tangent");(r===void 0||r.count!==a.count)&&(r=new Nt(new Float32Array(4*a.count),4),this.setAttribute("tangent",r));let c=[],o=[],h=new Uint8Array(a.count);for(let E=0;E<a.count;E++)c[E]=new O,o[E]=new O;let d=new O,b=new O,m=new O,u=new se,p=new se,g=new se,f=new O,l=new O;function y(E,R,I){h[E]=h[R]=h[I]=1,d.fromBufferAttribute(a,E),b.fromBufferAttribute(a,R),m.fromBufferAttribute(a,I),u.fromBufferAttribute(s,E),p.fromBufferAttribute(s,R),g.fromBufferAttribute(s,I),b.sub(d),m.sub(d),p.sub(u),g.sub(u);let N=1/(p.x*g.y-g.x*p.y);isFinite(N)&&(f.copy(b).multiplyScalar(g.y).addScaledVector(m,-p.y).multiplyScalar(N),l.copy(m).multiplyScalar(p.x).addScaledVector(b,-g.x).multiplyScalar(N),c[E].add(f),c[R].add(f),c[I].add(f),o[E].add(l),o[R].add(l),o[I].add(l))}let _=this.groups;_.length===0&&(_=[{start:0,count:e.count}]);for(let E=0,R=_.length;E<R;++E){let I=_[E],N=I.start,C=I.count;for(let L=N,F=Math.min(e.count,N+C);L<F;L+=3)y(e.getX(L+0),e.getX(L+1),e.getX(L+2))}let x=new O,M=new O,w=new O,v=new O;function S(E){w.fromBufferAttribute(n,E),v.copy(w);let R=c[E];x.copy(R),x.sub(w.multiplyScalar(w.dot(R))).normalize(),x.lengthSq()===0&&(Math.abs(v.x)<.9?x.set(1,0,0):x.set(0,1,0),x.crossVectors(v,x).normalize()),M.crossVectors(v,R);let N=M.dot(o[E])<0?-1:1;r.setXYZW(E,x.x,x.y,x.z,N)}for(let E=0,R=a.count;E<R;++E)h[E]&&S(E);this._transformed=!0}computeVertexNormals(){let e=this.index,t=this.getAttribute("position");if(t!==void 0){let a=this.getAttribute("normal");if(a===void 0||a.count!==t.count)a=new Nt(new Float32Array(t.count*3),3),this.setAttribute("normal",a);else for(let m=0,u=a.count;m<u;m++)a.setXYZ(m,0,0,0);let n=new O,s=new O,r=new O,c=new O,o=new O,h=new O,d=new O,b=new O;if(e)for(let m=0,u=e.count;m<u;m+=3){let p=e.getX(m+0),g=e.getX(m+1),f=e.getX(m+2);n.fromBufferAttribute(t,p),s.fromBufferAttribute(t,g),r.fromBufferAttribute(t,f),d.subVectors(r,s),b.subVectors(n,s),d.cross(b),c.fromBufferAttribute(a,p),o.fromBufferAttribute(a,g),h.fromBufferAttribute(a,f),c.add(d),o.add(d),h.add(d),a.setXYZ(p,c.x,c.y,c.z),a.setXYZ(g,o.x,o.y,o.z),a.setXYZ(f,h.x,h.y,h.z)}else for(let m=0,u=t.count;m<u;m+=3)n.fromBufferAttribute(t,m+0),s.fromBufferAttribute(t,m+1),r.fromBufferAttribute(t,m+2),d.subVectors(r,s),b.subVectors(n,s),d.cross(b),a.setXYZ(m+0,d.x,d.y,d.z),a.setXYZ(m+1,d.x,d.y,d.z),a.setXYZ(m+2,d.x,d.y,d.z);this.normalizeNormals(),a.needsUpdate=!0}}normalizeNormals(){let e=this.attributes.normal;for(let t=0,a=e.count;t<a;t++)ja.fromBufferAttribute(e,t),ja.normalize(),e.setXYZ(t,ja.x,ja.y,ja.z)}toNonIndexed(){function e(c,o){let h=c.array,d=c.itemSize,b=c.normalized,m=new h.constructor(o.length*d),u=0,p=0;for(let g=0,f=o.length;g<f;g++){c.isInterleavedBufferAttribute?u=o[g]*c.data.stride+c.offset:u=o[g]*d;for(let l=0;l<d;l++)m[p++]=h[u++]}return new Nt(m,d,b)}if(this.index===null)return We("BufferGeometry.toNonIndexed(): BufferGeometry is already non-indexed."),this;let t=new i,a=this.index.array,n=this.attributes;for(let c in n){let o=n[c],h=e(o,a);t.setAttribute(c,h)}let s=this.morphAttributes;for(let c in s){let o=[],h=s[c];for(let d=0,b=h.length;d<b;d++){let m=h[d],u=e(m,a);o.push(u)}t.morphAttributes[c]=o}t.morphTargetsRelative=this.morphTargetsRelative;let r=this.groups;for(let c=0,o=r.length;c<o;c++){let h=r[c];t.addGroup(h.start,h.count,h.materialIndex)}return t}toJSON(){let e={metadata:{version:4.7,type:"BufferGeometry",generator:"BufferGeometry.toJSON"}};if(e.uuid=this.uuid,e.type=this.parameters!==void 0&&this._transformed===!0?"BufferGeometry":this.type,e.name=this.name,Object.keys(this.userData).length>0&&(e.userData=this.userData),this.parameters!==void 0&&this._transformed!==!0){let o=this.parameters;for(let h in o)o[h]!==void 0&&(e[h]=o[h]);return e}e.data={attributes:{}};let t=this.index;t!==null&&(e.data.index={type:t.array.constructor.name,array:Array.prototype.slice.call(t.array)});let a=this.attributes;for(let o in a){let h=a[o];e.data.attributes[o]=h.toJSON(e.data)}let n={},s=!1;for(let o in this.morphAttributes){let h=this.morphAttributes[o],d=[];for(let b=0,m=h.length;b<m;b++){let u=h[b];d.push(u.toJSON(e.data))}d.length>0&&(n[o]=d,s=!0)}s&&(e.data.morphAttributes=n,e.data.morphTargetsRelative=this.morphTargetsRelative);let r=this.groups;r.length>0&&(e.data.groups=JSON.parse(JSON.stringify(r)));let c=this.boundingSphere;return c!==null&&(e.data.boundingSphere=c.toJSON()),e}clone(){return new this.constructor().copy(this)}copy(e){this.index=null,this.attributes={},this.morphAttributes={},this.groups=[],this.boundingBox=null,this.boundingSphere=null;let t={};this.name=e.name;let a=e.index;a!==null&&this.setIndex(a.clone());let n=e.attributes;for(let h in n){let d=n[h];this.setAttribute(h,d.clone(t))}let s=e.morphAttributes;for(let h in s){let d=[],b=s[h];for(let m=0,u=b.length;m<u;m++)d.push(b[m].clone(t));this.morphAttributes[h]=d}this.morphTargetsRelative=e.morphTargetsRelative;let r=e.groups;for(let h=0,d=r.length;h<d;h++){let b=r[h];this.addGroup(b.start,b.count,b.materialIndex)}let c=e.boundingBox;c!==null&&(this.boundingBox=c.clone());let o=e.boundingSphere;return o!==null&&(this.boundingSphere=o.clone()),this.drawRange.start=e.drawRange.start,this.drawRange.count=e.drawRange.count,this.userData=e.userData,this._transformed=e._transformed,this}dispose(){this.dispatchEvent({type:"dispose"})}};var Qc=new O,Au=new O,Eu=new Ye,Fa=class{constructor(e=new O(1,0,0),t=0){this.isPlane=!0,this.normal=e,this.constant=t}set(e,t){return this.normal.copy(e),this.constant=t,this}setComponents(e,t,a,n){return this.normal.set(e,t,a),this.constant=n,this}setFromNormalAndCoplanarPoint(e,t){return this.normal.copy(e),this.constant=-t.dot(this.normal),this}setFromCoplanarPoints(e,t,a){let n=Qc.subVectors(a,t).cross(Au.subVectors(e,t)).normalize();return this.setFromNormalAndCoplanarPoint(n,e),this}copy(e){return this.normal.copy(e.normal),this.constant=e.constant,this}normalize(){let e=1/this.normal.length();return this.normal.multiplyScalar(e),this.constant*=e,this}negate(){return this.constant*=-1,this.normal.negate(),this}distanceToPoint(e){return this.normal.dot(e)+this.constant}distanceToSphere(e){return this.distanceToPoint(e.center)-e.radius}projectPoint(e,t){return t.copy(e).addScaledVector(this.normal,-this.distanceToPoint(e))}intersectLine(e,t,a=!0){let n=e.delta(Qc),s=this.normal.dot(n);if(s===0)return this.distanceToPoint(e.start)===0?t.copy(e.start):null;let r=-(e.start.dot(this.normal)+this.constant)/s;return a===!0&&(r<0||r>1)?null:t.copy(e.start).addScaledVector(n,r)}intersectsLine(e){let t=this.distanceToPoint(e.start),a=this.distanceToPoint(e.end);return t<0&&a>0||a<0&&t>0}intersectsBox(e){return e.intersectsPlane(this)}intersectsSphere(e){return e.intersectsPlane(this)}coplanarPoint(e){return e.copy(this.normal).multiplyScalar(-this.constant)}applyMatrix4(e,t){let a=t||Eu.getNormalMatrix(e),n=this.coplanarPoint(Qc).applyMatrix4(e),s=this.normal.applyMatrix3(a).normalize();return this.constant=-n.dot(s),this}translate(e){return this.constant-=e.dot(this.normal),this}equals(e){return e.normal.equals(this.normal)&&e.constant===this.constant}clone(){return new this.constructor().copy(this)}toJSON(){return{normal:this.normal.toArray(),constant:this.constant}}fromJSON(e){return this.normal.fromArray(e.normal),this.constant=e.constant,this}},Tu=0,Tn=class extends qa{constructor(){super(),this.isMaterial=!0,Object.defineProperty(this,"id",{value:Tu++}),this.uuid=Oi(),this.name="",this.type="Material",this.blending=Li,this.side=Qa,this.vertexColors=!1,this.opacity=1,this.transparent=!1,this.alphaHash=!1,this.blendSrc=yh,this.blendDst=zi,this.blendEquation=sa,this.blendSrcAlpha=null,this.blendDstAlpha=null,this.blendEquationAlpha=null,this.blendColor=new Ke(0,0,0),this.blendAlpha=0,this.depthFunc=Si,this.depthTest=!0,this.depthWrite=!0,this.stencilWriteMask=255,this.stencilFunc=Ed,this.stencilRef=0,this.stencilFuncMask=255,this.stencilFail=Ar,this.stencilZFail=Ar,this.stencilZPass=Ar,this.stencilWrite=!1,this.clippingPlanes=null,this.clipIntersection=!1,this.clipShadows=!1,this.shadowSide=null,this.colorWrite=!0,this.precision=null,this.polygonOffset=!1,this.polygonOffsetFactor=0,this.polygonOffsetUnits=0,this.dithering=!1,this.alphaToCoverage=!1,this.premultipliedAlpha=!1,this.forceSinglePass=!1,this.allowOverride=!0,this.visible=!0,this.toneMapped=!0,this.userData={},this.version=0,this._alphaTest=0}get alphaTest(){return this._alphaTest}set alphaTest(e){this._alphaTest>0!=e>0&&this.version++,this._alphaTest=e}onBeforeRender(){}onBeforeCompile(){}customProgramCacheKey(){return this.onBeforeCompile.toString()}setValues(e){if(e!==void 0)for(let t in e){let a=e[t];if(a===void 0){We(`Material: parameter '${t}' has value of undefined.`);continue}let n=this[t];if(n===void 0){We(`Material: '${t}' is not a property of THREE.${this.type}.`);continue}n&&n.isColor?n.set(a):n&&n.isVector2&&a&&a.isVector2||n&&n.isEuler&&a&&a.isEuler||n&&n.isVector3&&a&&a.isVector3?n.copy(a):this[t]=a}}toJSON(e){let t=e===void 0||typeof e=="string";t&&(e={textures:{},images:{}});let a={metadata:{version:4.7,type:"Material",generator:"Material.toJSON"}};a.uuid=this.uuid,a.type=this.type,a.blending=this.blending,a.side=this.side,a.shadowSide=this.shadowSide,a.vertexColors=this.vertexColors,a.opacity=this.opacity,a.transparent=this.transparent,a.blendSrc=this.blendSrc,a.blendDst=this.blendDst,a.blendEquation=this.blendEquation,a.blendSrcAlpha=this.blendSrcAlpha,a.blendDstAlpha=this.blendDstAlpha,a.blendEquationAlpha=this.blendEquationAlpha,a.blendColor=this.blendColor.getHex(),a.blendAlpha=this.blendAlpha,a.depthFunc=this.depthFunc,a.depthTest=this.depthTest,a.depthWrite=this.depthWrite,a.colorWrite=this.colorWrite,a.clipIntersection=this.clipIntersection,a.clipShadows=this.clipShadows,a.stencilWriteMask=this.stencilWriteMask,a.stencilFunc=this.stencilFunc,a.stencilRef=this.stencilRef,a.stencilFuncMask=this.stencilFuncMask,a.stencilFail=this.stencilFail,a.stencilZFail=this.stencilZFail,a.stencilZPass=this.stencilZPass,a.stencilWrite=this.stencilWrite,a.polygonOffset=this.polygonOffset,a.polygonOffsetFactor=this.polygonOffsetFactor,a.polygonOffsetUnits=this.polygonOffsetUnits,a.dithering=this.dithering,a.alphaTest=this.alphaTest,a.alphaHash=this.alphaHash,a.alphaToCoverage=this.alphaToCoverage,a.premultipliedAlpha=this.premultipliedAlpha,a.forceSinglePass=this.forceSinglePass,a.allowOverride=this.allowOverride,a.visible=this.visible,a.toneMapped=this.toneMapped,a.name=this.name,this.color&&this.color.isColor&&(a.color=this.color.getHex()),this.roughness!==void 0&&(a.roughness=this.roughness),this.metalness!==void 0&&(a.metalness=this.metalness),this.sheen!==void 0&&(a.sheen=this.sheen),this.sheenColor&&this.sheenColor.isColor&&(a.sheenColor=this.sheenColor.getHex()),this.sheenRoughness!==void 0&&(a.sheenRoughness=this.sheenRoughness),this.emissive&&this.emissive.isColor&&(a.emissive=this.emissive.getHex()),this.emissiveIntensity!==void 0&&(a.emissiveIntensity=this.emissiveIntensity),this.specular&&this.specular.isColor&&(a.specular=this.specular.getHex()),this.specularIntensity!==void 0&&(a.specularIntensity=this.specularIntensity),this.specularColor&&this.specularColor.isColor&&(a.specularColor=this.specularColor.getHex()),this.shininess!==void 0&&(a.shininess=this.shininess),this.clearcoat!==void 0&&(a.clearcoat=this.clearcoat),this.clearcoatRoughness!==void 0&&(a.clearcoatRoughness=this.clearcoatRoughness),this.diffuseRoughness!==void 0&&(a.diffuseRoughness=this.diffuseRoughness),this.diffuseRoughnessMap&&this.diffuseRoughnessMap.isTexture&&(a.diffuseRoughnessMap=this.diffuseRoughnessMap.toJSON(e).uuid),this.clearcoatMap&&this.clearcoatMap.isTexture&&(a.clearcoatMap=this.clearcoatMap.toJSON(e).uuid),this.clearcoatRoughnessMap&&this.clearcoatRoughnessMap.isTexture&&(a.clearcoatRoughnessMap=this.clearcoatRoughnessMap.toJSON(e).uuid),this.clearcoatNormalMap&&this.clearcoatNormalMap.isTexture&&(a.clearcoatNormalMap=this.clearcoatNormalMap.toJSON(e).uuid,a.clearcoatNormalScale=this.clearcoatNormalScale.toArray()),this.sheenColorMap&&this.sheenColorMap.isTexture&&(a.sheenColorMap=this.sheenColorMap.toJSON(e).uuid),this.sheenRoughnessMap&&this.sheenRoughnessMap.isTexture&&(a.sheenRoughnessMap=this.sheenRoughnessMap.toJSON(e).uuid),this.dispersion!==void 0&&(a.dispersion=this.dispersion),this.retroreflectivity!==void 0&&(a.retroreflectivity=this.retroreflectivity),this.iridescence!==void 0&&(a.iridescence=this.iridescence),this.iridescenceIOR!==void 0&&(a.iridescenceIOR=this.iridescenceIOR),this.iridescenceThicknessMinimum!==void 0&&(a.iridescenceThicknessMinimum=this.iridescenceThicknessMinimum),this.iridescenceThicknessMaximum!==void 0&&(a.iridescenceThicknessMaximum=this.iridescenceThicknessMaximum),this.iridescenceMap&&this.iridescenceMap.isTexture&&(a.iridescenceMap=this.iridescenceMap.toJSON(e).uuid),this.iridescenceThicknessMap&&this.iridescenceThicknessMap.isTexture&&(a.iridescenceThicknessMap=this.iridescenceThicknessMap.toJSON(e).uuid),this.anisotropy!==void 0&&(a.anisotropy=this.anisotropy),this.anisotropyRotation!==void 0&&(a.anisotropyRotation=this.anisotropyRotation),this.anisotropyMap&&this.anisotropyMap.isTexture&&(a.anisotropyMap=this.anisotropyMap.toJSON(e).uuid),this.map&&this.map.isTexture&&(a.map=this.map.toJSON(e).uuid),this.matcap&&this.matcap.isTexture&&(a.matcap=this.matcap.toJSON(e).uuid),this.alphaMap&&this.alphaMap.isTexture&&(a.alphaMap=this.alphaMap.toJSON(e).uuid),this.lightMap&&this.lightMap.isTexture&&(a.lightMap=this.lightMap.toJSON(e).uuid,a.lightMapIntensity=this.lightMapIntensity),this.aoMap&&this.aoMap.isTexture&&(a.aoMap=this.aoMap.toJSON(e).uuid,a.aoMapIntensity=this.aoMapIntensity),this.bumpMap&&this.bumpMap.isTexture&&(a.bumpMap=this.bumpMap.toJSON(e).uuid,a.bumpScale=this.bumpScale),this.normalMap&&this.normalMap.isTexture&&(a.normalMap=this.normalMap.toJSON(e).uuid,a.normalMapType=this.normalMapType,a.normalScale=this.normalScale.toArray()),this.displacementMap&&this.displacementMap.isTexture&&(a.displacementMap=this.displacementMap.toJSON(e).uuid,a.displacementScale=this.displacementScale,a.displacementBias=this.displacementBias),this.roughnessMap&&this.roughnessMap.isTexture&&(a.roughnessMap=this.roughnessMap.toJSON(e).uuid),this.metalnessMap&&this.metalnessMap.isTexture&&(a.metalnessMap=this.metalnessMap.toJSON(e).uuid),this.emissiveMap&&this.emissiveMap.isTexture&&(a.emissiveMap=this.emissiveMap.toJSON(e).uuid),this.specularMap&&this.specularMap.isTexture&&(a.specularMap=this.specularMap.toJSON(e).uuid),this.specularIntensityMap&&this.specularIntensityMap.isTexture&&(a.specularIntensityMap=this.specularIntensityMap.toJSON(e).uuid),this.specularColorMap&&this.specularColorMap.isTexture&&(a.specularColorMap=this.specularColorMap.toJSON(e).uuid),this.envMap&&this.envMap.isTexture&&(a.envMap=this.envMap.toJSON(e).uuid,this.combine!==void 0&&(a.combine=this.combine)),this.envMapRotation!==void 0&&(a.envMapRotation=this.envMapRotation.toArray()),this.envMapIntensity!==void 0&&(a.envMapIntensity=this.envMapIntensity),this.reflectivity!==void 0&&(a.reflectivity=this.reflectivity),this.refractionRatio!==void 0&&(a.refractionRatio=this.refractionRatio),this.gradientMap&&this.gradientMap.isTexture&&(a.gradientMap=this.gradientMap.toJSON(e).uuid),this.transmission!==void 0&&(a.transmission=this.transmission),this.transmissionMap&&this.transmissionMap.isTexture&&(a.transmissionMap=this.transmissionMap.toJSON(e).uuid),this.thickness!==void 0&&(a.thickness=this.thickness),this.thicknessMap&&this.thicknessMap.isTexture&&(a.thicknessMap=this.thicknessMap.toJSON(e).uuid),this.attenuationDistance!==void 0&&(a.attenuationDistance=this.attenuationDistance),this.attenuationColor!==void 0&&(a.attenuationColor=this.attenuationColor.getHex()),this.size!==void 0&&(a.size=this.size),this.sizeAttenuation!==void 0&&(a.sizeAttenuation=this.sizeAttenuation),Array.isArray(this.clippingPlanes)&&this.clippingPlanes.length>0&&(a.clippingPlanes=this.clippingPlanes.map(s=>s.toJSON())),this.rotation!==void 0&&(a.rotation=this.rotation),this.depthPacking!==void 0&&(a.depthPacking=this.depthPacking),this.linewidth!==void 0&&(a.linewidth=this.linewidth),this.linecap!==void 0&&(a.linecap=this.linecap),this.linejoin!==void 0&&(a.linejoin=this.linejoin),this.dashSize!==void 0&&(a.dashSize=this.dashSize),this.gapSize!==void 0&&(a.gapSize=this.gapSize),this.scale!==void 0&&(a.scale=this.scale),this.wireframe!==void 0&&(a.wireframe=this.wireframe),this.wireframeLinewidth!==void 0&&(a.wireframeLinewidth=this.wireframeLinewidth),this.wireframeLinecap!==void 0&&(a.wireframeLinecap=this.wireframeLinecap),this.wireframeLinejoin!==void 0&&(a.wireframeLinejoin=this.wireframeLinejoin),this.flatShading!==void 0&&(a.flatShading=this.flatShading),this.fog!==void 0&&(a.fog=this.fog),Object.keys(this.userData).length>0&&(a.userData=this.userData);function n(s){let r=[];for(let c in s){let o=s[c];delete o.metadata,r.push(o)}return r}if(t){let s=n(e.textures),r=n(e.images);s.length>0&&(a.textures=s),r.length>0&&(a.images=r)}return a}fromJSON(e,t){if(e.uuid!==void 0&&(this.uuid=e.uuid),e.name!==void 0&&(this.name=e.name),e.color!==void 0&&this.color!==void 0&&this.color.setHex(e.color),e.roughness!==void 0&&(this.roughness=e.roughness),e.metalness!==void 0&&(this.metalness=e.metalness),e.sheen!==void 0&&(this.sheen=e.sheen),e.sheenColor!==void 0&&(this.sheenColor=new Ke().setHex(e.sheenColor)),e.sheenRoughness!==void 0&&(this.sheenRoughness=e.sheenRoughness),e.emissive!==void 0&&this.emissive!==void 0&&this.emissive.setHex(e.emissive),e.specular!==void 0&&this.specular!==void 0&&this.specular.setHex(e.specular),e.specularIntensity!==void 0&&(this.specularIntensity=e.specularIntensity),e.specularColor!==void 0&&this.specularColor!==void 0&&this.specularColor.setHex(e.specularColor),e.shininess!==void 0&&(this.shininess=e.shininess),e.clearcoat!==void 0&&(this.clearcoat=e.clearcoat),e.clearcoatRoughness!==void 0&&(this.clearcoatRoughness=e.clearcoatRoughness),e.diffuseRoughness!==void 0&&(this.diffuseRoughness=e.diffuseRoughness),e.dispersion!==void 0&&(this.dispersion=e.dispersion),e.retroreflectivity!==void 0&&(this.retroreflectivity=e.retroreflectivity),e.iridescence!==void 0&&(this.iridescence=e.iridescence),e.iridescenceIOR!==void 0&&(this.iridescenceIOR=e.iridescenceIOR),e.iridescenceThicknessMinimum!==void 0&&(this.iridescenceThicknessMinimum=e.iridescenceThicknessMinimum),e.iridescenceThicknessMaximum!==void 0&&(this.iridescenceThicknessMaximum=e.iridescenceThicknessMaximum),e.iridescenceThicknessRange!==void 0&&(this.iridescenceThicknessMinimum=e.iridescenceThicknessRange[0],this.iridescenceThicknessMaximum=e.iridescenceThicknessRange[1]),e.transmission!==void 0&&(this.transmission=e.transmission),e.thickness!==void 0&&(this.thickness=e.thickness),e.attenuationDistance!==void 0&&(this.attenuationDistance=e.attenuationDistance===null?1/0:e.attenuationDistance),e.attenuationColor!==void 0&&this.attenuationColor!==void 0&&this.attenuationColor.setHex(e.attenuationColor),e.anisotropy!==void 0&&(this.anisotropy=e.anisotropy),e.anisotropyRotation!==void 0&&(this.anisotropyRotation=e.anisotropyRotation),e.fog!==void 0&&(this.fog=e.fog),e.flatShading!==void 0&&(this.flatShading=e.flatShading),e.blending!==void 0&&(this.blending=e.blending),e.combine!==void 0&&(this.combine=e.combine),e.side!==void 0&&(this.side=e.side),e.shadowSide!==void 0&&(this.shadowSide=e.shadowSide),e.opacity!==void 0&&(this.opacity=e.opacity),e.transparent!==void 0&&(this.transparent=e.transparent),e.alphaTest!==void 0&&(this.alphaTest=e.alphaTest),e.alphaHash!==void 0&&(this.alphaHash=e.alphaHash),e.depthFunc!==void 0&&(this.depthFunc=e.depthFunc),e.depthTest!==void 0&&(this.depthTest=e.depthTest),e.depthWrite!==void 0&&(this.depthWrite=e.depthWrite),e.colorWrite!==void 0&&(this.colorWrite=e.colorWrite),e.clippingPlanes!==void 0&&(this.clippingPlanes=e.clippingPlanes.map(a=>new Fa().fromJSON(a))),e.clipIntersection!==void 0&&(this.clipIntersection=e.clipIntersection),e.clipShadows!==void 0&&(this.clipShadows=e.clipShadows),e.depthPacking!==void 0&&(this.depthPacking=e.depthPacking),e.blendSrc!==void 0&&(this.blendSrc=e.blendSrc),e.blendDst!==void 0&&(this.blendDst=e.blendDst),e.blendEquation!==void 0&&(this.blendEquation=e.blendEquation),e.blendSrcAlpha!==void 0&&(this.blendSrcAlpha=e.blendSrcAlpha),e.blendDstAlpha!==void 0&&(this.blendDstAlpha=e.blendDstAlpha),e.blendEquationAlpha!==void 0&&(this.blendEquationAlpha=e.blendEquationAlpha),e.blendColor!==void 0&&this.blendColor!==void 0&&this.blendColor.setHex(e.blendColor),e.blendAlpha!==void 0&&(this.blendAlpha=e.blendAlpha),e.stencilWriteMask!==void 0&&(this.stencilWriteMask=e.stencilWriteMask),e.stencilFunc!==void 0&&(this.stencilFunc=e.stencilFunc),e.stencilRef!==void 0&&(this.stencilRef=e.stencilRef),e.stencilFuncMask!==void 0&&(this.stencilFuncMask=e.stencilFuncMask),e.stencilFail!==void 0&&(this.stencilFail=e.stencilFail),e.stencilZFail!==void 0&&(this.stencilZFail=e.stencilZFail),e.stencilZPass!==void 0&&(this.stencilZPass=e.stencilZPass),e.stencilWrite!==void 0&&(this.stencilWrite=e.stencilWrite),e.wireframe!==void 0&&(this.wireframe=e.wireframe),e.wireframeLinewidth!==void 0&&(this.wireframeLinewidth=e.wireframeLinewidth),e.wireframeLinecap!==void 0&&(this.wireframeLinecap=e.wireframeLinecap),e.wireframeLinejoin!==void 0&&(this.wireframeLinejoin=e.wireframeLinejoin),e.rotation!==void 0&&(this.rotation=e.rotation),e.linewidth!==void 0&&(this.linewidth=e.linewidth),e.linecap!==void 0&&(this.linecap=e.linecap),e.linejoin!==void 0&&(this.linejoin=e.linejoin),e.dashSize!==void 0&&(this.dashSize=e.dashSize),e.gapSize!==void 0&&(this.gapSize=e.gapSize),e.scale!==void 0&&(this.scale=e.scale),e.polygonOffset!==void 0&&(this.polygonOffset=e.polygonOffset),e.polygonOffsetFactor!==void 0&&(this.polygonOffsetFactor=e.polygonOffsetFactor),e.polygonOffsetUnits!==void 0&&(this.polygonOffsetUnits=e.polygonOffsetUnits),e.dithering!==void 0&&(this.dithering=e.dithering),e.alphaToCoverage!==void 0&&(this.alphaToCoverage=e.alphaToCoverage),e.premultipliedAlpha!==void 0&&(this.premultipliedAlpha=e.premultipliedAlpha),e.forceSinglePass!==void 0&&(this.forceSinglePass=e.forceSinglePass),e.allowOverride!==void 0&&(this.allowOverride=e.allowOverride),e.visible!==void 0&&(this.visible=e.visible),e.toneMapped!==void 0&&(this.toneMapped=e.toneMapped),e.userData!==void 0&&(this.userData=e.userData),e.vertexColors!==void 0&&(typeof e.vertexColors=="number"?this.vertexColors=e.vertexColors>0:this.vertexColors=e.vertexColors),e.size!==void 0&&(this.size=e.size),e.sizeAttenuation!==void 0&&(this.sizeAttenuation=e.sizeAttenuation),e.map!==void 0&&(this.map=t[e.map]||null),e.matcap!==void 0&&(this.matcap=t[e.matcap]||null),e.alphaMap!==void 0&&(this.alphaMap=t[e.alphaMap]||null),e.bumpMap!==void 0&&(this.bumpMap=t[e.bumpMap]||null),e.bumpScale!==void 0&&(this.bumpScale=e.bumpScale),e.normalMap!==void 0&&(this.normalMap=t[e.normalMap]||null),e.normalMapType!==void 0&&(this.normalMapType=e.normalMapType),e.normalScale!==void 0){let a=e.normalScale;Array.isArray(a)===!1&&(a=[a,a]),this.normalScale=new se().fromArray(a)}return e.displacementMap!==void 0&&(this.displacementMap=t[e.displacementMap]||null),e.displacementScale!==void 0&&(this.displacementScale=e.displacementScale),e.displacementBias!==void 0&&(this.displacementBias=e.displacementBias),e.roughnessMap!==void 0&&(this.roughnessMap=t[e.roughnessMap]||null),e.metalnessMap!==void 0&&(this.metalnessMap=t[e.metalnessMap]||null),e.emissiveMap!==void 0&&(this.emissiveMap=t[e.emissiveMap]||null),e.emissiveIntensity!==void 0&&(this.emissiveIntensity=e.emissiveIntensity),e.specularMap!==void 0&&(this.specularMap=t[e.specularMap]||null),e.specularIntensityMap!==void 0&&(this.specularIntensityMap=t[e.specularIntensityMap]||null),e.specularColorMap!==void 0&&(this.specularColorMap=t[e.specularColorMap]||null),e.envMap!==void 0&&(this.envMap=t[e.envMap]||null),e.envMapRotation!==void 0&&this.envMapRotation.fromArray(e.envMapRotation),e.envMapIntensity!==void 0&&(this.envMapIntensity=e.envMapIntensity),e.reflectivity!==void 0&&(this.reflectivity=e.reflectivity),e.refractionRatio!==void 0&&(this.refractionRatio=e.refractionRatio),e.lightMap!==void 0&&(this.lightMap=t[e.lightMap]||null),e.lightMapIntensity!==void 0&&(this.lightMapIntensity=e.lightMapIntensity),e.aoMap!==void 0&&(this.aoMap=t[e.aoMap]||null),e.aoMapIntensity!==void 0&&(this.aoMapIntensity=e.aoMapIntensity),e.gradientMap!==void 0&&(this.gradientMap=t[e.gradientMap]||null),e.clearcoatMap!==void 0&&(this.clearcoatMap=t[e.clearcoatMap]||null),e.clearcoatRoughnessMap!==void 0&&(this.clearcoatRoughnessMap=t[e.clearcoatRoughnessMap]||null),e.clearcoatNormalMap!==void 0&&(this.clearcoatNormalMap=t[e.clearcoatNormalMap]||null),e.clearcoatNormalScale!==void 0&&(this.clearcoatNormalScale=new se().fromArray(e.clearcoatNormalScale)),e.diffuseRoughnessMap!==void 0&&(this.diffuseRoughnessMap=t[e.diffuseRoughnessMap]||null),e.iridescenceMap!==void 0&&(this.iridescenceMap=t[e.iridescenceMap]||null),e.iridescenceThicknessMap!==void 0&&(this.iridescenceThicknessMap=t[e.iridescenceThicknessMap]||null),e.transmissionMap!==void 0&&(this.transmissionMap=t[e.transmissionMap]||null),e.thicknessMap!==void 0&&(this.thicknessMap=t[e.thicknessMap]||null),e.anisotropyMap!==void 0&&(this.anisotropyMap=t[e.anisotropyMap]||null),e.sheenColorMap!==void 0&&(this.sheenColorMap=t[e.sheenColorMap]||null),e.sheenRoughnessMap!==void 0&&(this.sheenRoughnessMap=t[e.sheenRoughnessMap]||null),this}clone(){return new this.constructor().copy(this)}copy(e){this.name=e.name,this.blending=e.blending,this.side=e.side,this.vertexColors=e.vertexColors,this.opacity=e.opacity,this.transparent=e.transparent,this.blendSrc=e.blendSrc,this.blendDst=e.blendDst,this.blendEquation=e.blendEquation,this.blendSrcAlpha=e.blendSrcAlpha,this.blendDstAlpha=e.blendDstAlpha,this.blendEquationAlpha=e.blendEquationAlpha,this.blendColor.copy(e.blendColor),this.blendAlpha=e.blendAlpha,this.depthFunc=e.depthFunc,this.depthTest=e.depthTest,this.depthWrite=e.depthWrite,this.stencilWriteMask=e.stencilWriteMask,this.stencilFunc=e.stencilFunc,this.stencilRef=e.stencilRef,this.stencilFuncMask=e.stencilFuncMask,this.stencilFail=e.stencilFail,this.stencilZFail=e.stencilZFail,this.stencilZPass=e.stencilZPass,this.stencilWrite=e.stencilWrite;let t=e.clippingPlanes,a=null;if(t!==null){let n=t.length;a=new Array(n);for(let s=0;s!==n;++s)a[s]=t[s].clone()}return this.clippingPlanes=a,this.clipIntersection=e.clipIntersection,this.clipShadows=e.clipShadows,this.shadowSide=e.shadowSide,this.colorWrite=e.colorWrite,this.precision=e.precision,this.polygonOffset=e.polygonOffset,this.polygonOffsetFactor=e.polygonOffsetFactor,this.polygonOffsetUnits=e.polygonOffsetUnits,this.dithering=e.dithering,this.alphaTest=e.alphaTest,this.alphaHash=e.alphaHash,this.alphaToCoverage=e.alphaToCoverage,this.premultipliedAlpha=e.premultipliedAlpha,this.forceSinglePass=e.forceSinglePass,this.allowOverride=e.allowOverride,this.visible=e.visible,this.toneMapped=e.toneMapped,this.userData=JSON.parse(JSON.stringify(e.userData)),this}dispose(){this.dispatchEvent({type:"dispose"})}set needsUpdate(e){e===!0&&this.version++}};var ln=new O,$c=new O,ir=new O,sr=new O,Ur=class{constructor(e=new O,t=new O(0,0,-1)){this.origin=e,this.direction=t}set(e,t){return this.origin.copy(e),this.direction.copy(t),this}copy(e){return this.origin.copy(e.origin),this.direction.copy(e.direction),this}at(e,t){return t.copy(this.origin).addScaledVector(this.direction,e)}lookAt(e){return this.direction.copy(e).sub(this.origin).normalize(),this}recast(e){return this.origin.copy(this.at(e,ln)),this}closestPointToPoint(e,t){t.subVectors(e,this.origin);let a=t.dot(this.direction);return a<0?t.copy(this.origin):t.copy(this.origin).addScaledVector(this.direction,a)}distanceToPoint(e){return Math.sqrt(this.distanceSqToPoint(e))}distanceSqToPoint(e){let t=ln.subVectors(e,this.origin).dot(this.direction);return t<0?this.origin.distanceToSquared(e):(ln.copy(this.origin).addScaledVector(this.direction,t),ln.distanceToSquared(e))}distanceSqToSegment(e,t,a,n){$c.copy(e).add(t).multiplyScalar(.5),ir.copy(t).sub(e).normalize(),sr.copy(this.origin).sub($c);let s=e.distanceTo(t)*.5,r=-this.direction.dot(ir),c=sr.dot(this.direction),o=-sr.dot(ir),h=sr.lengthSq(),d=Math.abs(1-r*r),b,m,u,p;if(d>0)if(b=r*o-c,m=r*c-o,p=s*d,b>=0)if(m>=-p)if(m<=p){let g=1/d;b*=g,m*=g,u=b*(b+r*m+2*c)+m*(r*b+m+2*o)+h}else m=s,b=Math.max(0,-(r*m+c)),u=-b*b+m*(m+2*o)+h;else m=-s,b=Math.max(0,-(r*m+c)),u=-b*b+m*(m+2*o)+h;else m<=-p?(b=Math.max(0,-(-r*s+c)),m=b>0?-s:Math.min(Math.max(-s,-o),s),u=-b*b+m*(m+2*o)+h):m<=p?(b=0,m=Math.min(Math.max(-s,-o),s),u=m*(m+2*o)+h):(b=Math.max(0,-(r*s+c)),m=b>0?s:Math.min(Math.max(-s,-o),s),u=-b*b+m*(m+2*o)+h);else m=r>0?-s:s,b=Math.max(0,-(r*m+c)),u=-b*b+m*(m+2*o)+h;return a&&a.copy(this.origin).addScaledVector(this.direction,b),n&&n.copy($c).addScaledVector(ir,m),u}intersectSphere(e,t){if(e.radius<0)return null;ln.subVectors(e.center,this.origin);let a=ln.dot(this.direction),n=ln.dot(ln)-a*a,s=e.radius*e.radius;if(n>s)return null;let r=Math.sqrt(s-n),c=a-r,o=a+r;return o<0?null:c<0?this.at(o,t):this.at(c,t)}intersectsSphere(e){return e.radius<0?!1:this.distanceSqToPoint(e.center)<=e.radius*e.radius}distanceToPlane(e){let t=e.normal.dot(this.direction);if(t===0)return e.distanceToPoint(this.origin)===0?0:null;let a=-(this.origin.dot(e.normal)+e.constant)/t;return a>=0?a:null}intersectPlane(e,t){let a=this.distanceToPlane(e);return a===null?null:this.at(a,t)}intersectsPlane(e){let t=e.distanceToPoint(this.origin);return t===0||e.normal.dot(this.direction)*t<0}intersectBox(e,t){let a,n,s,r,c,o,h=1/this.direction.x,d=1/this.direction.y,b=1/this.direction.z,m=this.origin;return h>=0?(a=(e.min.x-m.x)*h,n=(e.max.x-m.x)*h):(a=(e.max.x-m.x)*h,n=(e.min.x-m.x)*h),d>=0?(s=(e.min.y-m.y)*d,r=(e.max.y-m.y)*d):(s=(e.max.y-m.y)*d,r=(e.min.y-m.y)*d),a>r||s>n||((s>a||isNaN(a))&&(a=s),(r<n||isNaN(n))&&(n=r),b>=0?(c=(e.min.z-m.z)*b,o=(e.max.z-m.z)*b):(c=(e.max.z-m.z)*b,o=(e.min.z-m.z)*b),a>o||c>n)||((c>a||a!==a)&&(a=c),(o<n||n!==n)&&(n=o),n<0)?null:this.at(a>=0?a:n,t)}intersectsBox(e){return this.intersectBox(e,ln)!==null}intersectTriangle(e,t,a,n,s){let r=this.origin,c=this.direction,o=c.x,h=c.y,d=c.z,b=e.x-r.x,m=e.y-r.y,u=e.z-r.z,p=t.x-r.x,g=t.y-r.y,f=t.z-r.z,l=a.x-r.x,y=a.y-r.y,_=a.z-r.z,x=Math.abs(o),M=Math.abs(h),w=Math.abs(d),v,S,E,R,I,N,C,L,F,U,D,H;if(x>=M&&x>=w?(E=o,N=b,F=p,H=l,o>=0?(v=h,S=d,R=m,I=u,C=g,L=f,U=y,D=_):(v=d,S=h,R=u,I=m,C=f,L=g,U=_,D=y)):M>=w?(E=h,N=m,F=g,H=y,h>=0?(v=d,S=o,R=u,I=b,C=f,L=p,U=_,D=l):(v=o,S=d,R=b,I=u,C=p,L=f,U=l,D=_)):(E=d,N=u,F=f,H=_,d>=0?(v=o,S=h,R=b,I=m,C=p,L=g,U=l,D=y):(v=h,S=o,R=m,I=b,C=g,L=p,U=y,D=l)),E===0)return null;let G=v/E,V=S/E,$=1/E,ne=R-G*N,Ie=I-V*N,P=C-G*F,X=L-V*F,ae=U-G*H,be=D-V*H,ie=ae*X-be*P,Ee=ne*be-Ie*ae,Je=P*Ie-X*ne;if(n){if(ie<0||Ee<0||Je<0)return null}else if((ie<0||Ee<0||Je<0)&&(ie>0||Ee>0||Je>0))return null;let de=ie+Ee+Je;if(de===0)return null;let Be=$*(ie*N+Ee*F+Je*H);return(de>0?Be<0:Be>0)?null:this.at(Be/de,s)}applyMatrix4(e){return this.origin.applyMatrix4(e),this.direction.transformDirection(e),this}equals(e){return e.origin.equals(this.origin)&&e.direction.equals(this.direction)}clone(){return new this.constructor().copy(this)}},Or=class extends Tn{constructor(e){super(),this.isMeshBasicMaterial=!0,this.type="MeshBasicMaterial",this.color=new Ke(16777215),this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.specularMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new Da,this.combine=Mh,this.reflectivity=1,this.refractionRatio=.98,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.map=e.map,this.lightMap=e.lightMap,this.lightMapIntensity=e.lightMapIntensity,this.aoMap=e.aoMap,this.aoMapIntensity=e.aoMapIntensity,this.specularMap=e.specularMap,this.alphaMap=e.alphaMap,this.envMap=e.envMap,this.envMapRotation.copy(e.envMapRotation),this.combine=e.combine,this.reflectivity=e.reflectivity,this.refractionRatio=e.refractionRatio,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.wireframeLinecap=e.wireframeLinecap,this.wireframeLinejoin=e.wireframeLinejoin,this.fog=e.fog,this}},Ul=new ht,Vn=new Ur,rr=new Ja,Ol=new O,or=new O,cr=new O,hr=new O,Bl=new O,jl=new O,Gl=new O,lr=new se,dr=new se,fr=new se,eh=new at,ur=new at,Hl=new O,br=new O,lt=class extends Ot{constructor(e=new yt,t=new Or){super(),this.isMesh=!0,this.type="Mesh",this.geometry=e,this.material=t,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.count=1,this.updateMorphTargets()}copy(e,t){return super.copy(e,t),e.morphTargetInfluences!==void 0?this.morphTargetInfluences=e.morphTargetInfluences.slice():this.morphTargetInfluences=void 0,e.morphTargetDictionary!==void 0?this.morphTargetDictionary=Object.assign({},e.morphTargetDictionary):this.morphTargetDictionary=void 0,this.material=Array.isArray(e.material)?e.material.slice():e.material,this.geometry=e.geometry,this.count=e.count,this}updateMorphTargets(){let t=this.geometry.morphAttributes,a=Object.keys(t);if(a.length>0){let n=t[a[0]];if(n!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let s=0,r=n.length;s<r;s++){let c=n[s].name||String(s);this.morphTargetInfluences.push(0),this.morphTargetDictionary[c]=s}}}}getVertexPosition(e,t){return this.getVertexAttribute("position",e,t)}getVertexAttribute(e,t,a){let n=this.geometry,s=n.attributes[e],r=n.morphAttributes[e],c=n.morphTargetsRelative;a.fromBufferAttribute(s,t);let o=this.morphTargetInfluences;if(r&&o){ur.setScalar(0);for(let h=0,d=r.length;h<d;h++){let b=o[h];b!==0&&(eh.fromBufferAttribute(r[h],t),c?ur.addScaledVector(eh,b):ur.addScaledVector(eh.sub(a),b))}a.add(ur)}return a}intersectsFrustum(e){return e.intersectsObject(this)}raycast(e,t){let a=this.geometry,n=this.material,s=this.matrixWorld;n!==void 0&&(a.boundingSphere===null&&a.computeBoundingSphere(),rr.copy(a.boundingSphere),rr.applyMatrix4(s),Vn.copy(e.ray).recast(e.near),!(rr.containsPoint(Vn.origin)===!1&&(Vn.intersectSphere(rr,Ol)===null||Vn.origin.distanceToSquared(Ol)>(e.far-e.near)**2))&&(Ul.copy(s).invert(),Vn.copy(e.ray).applyMatrix4(Ul),!(a.boundingBox!==null&&Vn.intersectsBox(a.boundingBox)===!1)&&this._computeIntersections(e,t,Vn)))}_computeIntersections(e,t,a){let n,s=this.geometry,r=this.material,c=s.index,o=s.attributes.position,h=s.attributes.uv,d=s.attributes.uv1,b=s.attributes.normal,m=s.groups,u=s.drawRange;if(c!==null)if(Array.isArray(r))for(let p=0,g=m.length;p<g;p++){let f=m[p],l=r[f.materialIndex],y=Math.max(f.start,u.start),_=Math.min(c.count,Math.min(f.start+f.count,u.start+u.count));for(let x=y,M=_;x<M;x+=3){let w=c.getX(x),v=c.getX(x+1),S=c.getX(x+2);n=pr(this,l,e,a,h,d,b,w,v,S),n&&(n.faceIndex=Math.floor(x/3),n.face.materialIndex=f.materialIndex,t.push(n))}}else{let p=Math.max(0,u.start),g=Math.min(c.count,u.start+u.count);for(let f=p,l=g;f<l;f+=3){let y=c.getX(f),_=c.getX(f+1),x=c.getX(f+2);n=pr(this,r,e,a,h,d,b,y,_,x),n&&(n.faceIndex=Math.floor(f/3),t.push(n))}}else if(o!==void 0)if(Array.isArray(r))for(let p=0,g=m.length;p<g;p++){let f=m[p],l=r[f.materialIndex],y=Math.max(f.start,u.start),_=Math.min(o.count,Math.min(f.start+f.count,u.start+u.count));for(let x=y,M=_;x<M;x+=3){let w=x,v=x+1,S=x+2;n=pr(this,l,e,a,h,d,b,w,v,S),n&&(n.faceIndex=Math.floor(x/3),n.face.materialIndex=f.materialIndex,t.push(n))}}else{let p=Math.max(0,u.start),g=Math.min(o.count,u.start+u.count);for(let f=p,l=g;f<l;f+=3){let y=f,_=f+1,x=f+2;n=pr(this,r,e,a,h,d,b,y,_,x),n&&(n.faceIndex=Math.floor(f/3),t.push(n))}}}};function Ru(i,e,t,a,n,s,r,c){let o;if(e.side===na?o=a.intersectTriangle(r,s,n,!0,c):o=a.intersectTriangle(n,s,r,e.side===Qa,c),o===null)return null;br.copy(c),br.applyMatrix4(i.matrixWorld);let h=t.ray.origin.distanceTo(br);return h<t.near||h>t.far?null:{distance:h,point:br.clone(),object:i}}function pr(i,e,t,a,n,s,r,c,o,h){i.getVertexAttribute("position",c,or),i.getVertexAttribute("position",o,cr),i.getVertexAttribute("position",h,hr);let d=Ru(i,e,t,a,or,cr,hr,Hl);if(d){let b=new O;ls.getBarycoord(Hl,or,cr,hr,b),n&&(i.getVertexAttribute("uv",c,lr),i.getVertexAttribute("uv",o,dr),i.getVertexAttribute("uv",h,fr),d.uv=new se().addScaledVector(lr,b.x).addScaledVector(dr,b.y).addScaledVector(fr,b.z)),s&&(i.getVertexAttribute("uv1",c,lr),i.getVertexAttribute("uv1",o,dr),i.getVertexAttribute("uv1",h,fr),d.uv1=new se().addScaledVector(lr,b.x).addScaledVector(dr,b.y).addScaledVector(fr,b.z)),r&&(i.getVertexAttribute("normal",c,Bl),i.getVertexAttribute("normal",o,jl),i.getVertexAttribute("normal",h,Gl),d.normal=new O().addScaledVector(Bl,b.x).addScaledVector(jl,b.y).addScaledVector(Gl,b.z),d.normal.dot(a.direction)>0&&d.normal.multiplyScalar(-1));let m={a:c,b:o,c:h,normal:new O,materialIndex:0};ls.getNormal(or,cr,hr,m.normal),d.face=m,d.barycoord=b}return d}var us=class extends Ut{constructor(e=null,t=1,a=1,n,s,r,c,o,h=vt,d=vt,b,m){super(null,r,c,o,h,d,n,s,b,m),this.isDataTexture=!0,this.image={data:e,width:t,height:a},this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}};var oa=class extends Nt{constructor(e,t,a,n=1){super(e,t,a),this.isInstancedBufferAttribute=!0,this.meshPerAttribute=n}copy(e){return super.copy(e),this.meshPerAttribute=e.meshPerAttribute,this}toJSON(){let e=super.toJSON();return e.meshPerAttribute=this.meshPerAttribute,e.isInstancedBufferAttribute=!0,e}},vi=new ht,Vl=new ht,mr=[],Wl=new Xa,Iu=new ht,es=new lt,ts=new Ja,Kn=class extends lt{constructor(e,t,a){super(e,t),this.isInstancedMesh=!0,this.instanceMatrix=new oa(new Float32Array(a*16),16),this.instanceColor=null,this.morphTexture=null,this.previousMorphTexture=null,this.count=a,this.boundingBox=null,this.boundingSphere=null;for(let n=0;n<a;n++)this.setMatrixAt(n,Iu)}computeBoundingBox(){let e=this.geometry,t=this.count;this.boundingBox===null&&(this.boundingBox=new Xa),e.boundingBox===null&&e.computeBoundingBox(),this.boundingBox.makeEmpty();for(let a=0;a<t;a++)this.getMatrixAt(a,vi),Wl.copy(e.boundingBox).applyMatrix4(vi),this.boundingBox.union(Wl)}computeBoundingSphere(){let e=this.geometry,t=this.count;this.boundingSphere===null&&(this.boundingSphere=new Ja),e.boundingSphere===null&&e.computeBoundingSphere(),this.boundingSphere.makeEmpty();for(let a=0;a<t;a++)this.getMatrixAt(a,vi),ts.copy(e.boundingSphere).applyMatrix4(vi),this.boundingSphere.union(ts)}copy(e,t){return super.copy(e,t),this.instanceMatrix.copy(e.instanceMatrix),this.morphTexture=e.morphTexture!==null?e.morphTexture.clone():null,this.instanceColor=e.instanceColor!==null?e.instanceColor.clone():null,this.count=e.count,this.boundingBox=e.boundingBox!==null?e.boundingBox.clone():null,this.boundingSphere=e.boundingSphere!==null?e.boundingSphere.clone():null,this}getColorAt(e,t){return this.instanceColor===null?t.setRGB(1,1,1):t.fromArray(this.instanceColor.array,e*3)}getMatrixAt(e,t){return t.fromArray(this.instanceMatrix.array,e*16)}getMorphAt(e,t){let a=t.morphTargetInfluences,n=this.morphTexture.source.data.data,s=a.length+1,r=e*s+1;for(let c=0;c<a.length;c++)a[c]=n[r+c]}raycast(e,t){let a=this.matrixWorld,n=this.count;if(es.geometry=this.geometry,es.material=this.material,es.material!==void 0&&(this.boundingSphere===null&&this.computeBoundingSphere(),ts.copy(this.boundingSphere),ts.applyMatrix4(a),e.ray.intersectsSphere(ts)!==!1))for(let s=0;s<n;s++){this.getMatrixAt(s,vi),Vl.multiplyMatrices(a,vi),es.matrixWorld=Vl,es.raycast(e,mr);for(let r=0,c=mr.length;r<c;r++){let o=mr[r];o.instanceId=s,o.object=this,t.push(o)}mr.length=0}}setColorAt(e,t){return this.instanceColor===null&&(this.instanceColor=new oa(new Float32Array(this.instanceMatrix.count*3).fill(1),3)),t.toArray(this.instanceColor.array,e*3),this}setMatrixAt(e,t){return t.toArray(this.instanceMatrix.array,e*16),this}setMorphAt(e,t){let a=t.morphTargetInfluences,n=a.length+1;this.morphTexture===null&&(this.morphTexture=new us(new Float32Array(n*this.count),n,this.count,mo,va));let s=this.morphTexture.source.data.data,r=0;for(let h=0;h<a.length;h++)r+=a[h];let c=this.geometry.morphTargetsRelative?1:1-r,o=n*e;return s[o]=c,s.set(a,o+1),this}updateMorphTargets(){}dispose(){super.dispose(),this.instanceMatrix.dispose(),this.instanceColor!==null&&this.instanceColor.dispose(),this.morphTexture!==null&&(this.morphTexture.dispose(),this.morphTexture=null),this.previousMorphTexture!==null&&(this.previousMorphTexture.dispose(),this.previousMorphTexture=null)}},Wn=new Ja,Cu=new se(.5,.5),gr=new O,Rn=class{constructor(e=new Fa,t=new Fa,a=new Fa,n=new Fa,s=new Fa,r=new Fa){this.planes=[e,t,a,n,s,r]}set(e,t,a,n,s,r){let c=this.planes;return c[0].copy(e),c[1].copy(t),c[2].copy(a),c[3].copy(n),c[4].copy(s),c[5].copy(r),this}copy(e){let t=this.planes;for(let a=0;a<6;a++)t[a].copy(e.planes[a]);return this}setFromProjectionMatrix(e,t=_a,a=!1){let n=this.planes,s=e.elements,r=s[0],c=s[1],o=s[2],h=s[3],d=s[4],b=s[5],m=s[6],u=s[7],p=s[8],g=s[9],f=s[10],l=s[11],y=s[12],_=s[13],x=s[14],M=s[15];if(n[0].setComponents(h-r,u-d,l-p,M-y).normalize(),n[1].setComponents(h+r,u+d,l+p,M+y).normalize(),n[2].setComponents(h+c,u+b,l+g,M+_).normalize(),n[3].setComponents(h-c,u-b,l-g,M-_).normalize(),a)n[4].setComponents(o,m,f,x).normalize(),n[5].setComponents(h-o,u-m,l-f,M-x).normalize();else if(n[4].setComponents(h-o,u-m,l-f,M-x).normalize(),t===_a)n[5].setComponents(h+o,u+m,l+f,M+x).normalize();else if(t===Ei)n[5].setComponents(o,m,f,x).normalize();else throw new Error("THREE.Frustum.setFromProjectionMatrix(): Invalid coordinate system: "+t);return this}intersectsObject(e){if(e.boundingSphere!==void 0)e.boundingSphere===null&&e.computeBoundingSphere(),Wn.copy(e.boundingSphere).applyMatrix4(e.matrixWorld);else{let t=e.geometry;t.boundingSphere===null&&t.computeBoundingSphere(),Wn.copy(t.boundingSphere).applyMatrix4(e.matrixWorld)}return this.intersectsSphere(Wn)}intersectsSprite(e){Wn.center.set(0,0,0);let t=Cu.distanceTo(e.center);return Wn.radius=.7071067811865476+t,Wn.applyMatrix4(e.matrixWorld),this.intersectsSphere(Wn)}intersectsSphere(e){let t=this.planes,a=e.center,n=-e.radius;for(let s=0;s<6;s++)if(t[s].distanceToPoint(a)<n)return!1;return!0}intersectsBox(e){let t=this.planes;for(let a=0;a<6;a++){let n=t[a];if(gr.x=n.normal.x>0?e.max.x:e.min.x,gr.y=n.normal.y>0?e.max.y:e.min.y,gr.z=n.normal.z>0?e.max.z:e.min.z,n.distanceToPoint(gr)<0)return!1}return!0}containsPoint(e){let t=this.planes;for(let a=0;a<6;a++)if(t[a].distanceToPoint(e)<0)return!1;return!0}clone(){return new this.constructor().copy(this)}},ql=new ht,Br=class i{constructor(){this.coordinateSystem=_a,this._frustums=[],this._count=0}setFromArrayCamera(e){let t=e.cameras,a=this._frustums;for(let n=0;n<t.length;n++){let s=t[n];ql.multiplyMatrices(s.projectionMatrix,s.matrixWorldInverse),a[n]===void 0&&(a[n]=new Rn),a[n].setFromProjectionMatrix(ql,s.coordinateSystem,s.reversedDepth)}return this._count=t.length,this}getFrustum(e){return this._frustums[e]}intersectsObject(e){let t=this._frustums;for(let a=0;a<this._count;a++)if(t[a].intersectsObject(e))return!0;return!1}intersectsSprite(e){let t=this._frustums;for(let a=0;a<this._count;a++)if(t[a].intersectsSprite(e))return!0;return!1}intersectsSphere(e){let t=this._frustums;for(let a=0;a<this._count;a++)if(t[a].intersectsSphere(e))return!0;return!1}intersectsBox(e){let t=this._frustums;for(let a=0;a<this._count;a++)if(t[a].intersectsBox(e))return!0;return!1}containsPoint(e){let t=this._frustums;for(let a=0;a<this._count;a++)if(t[a].containsPoint(e))return!0;return!1}copy(e){this.coordinateSystem=e.coordinateSystem;let t=this._frustums,a=e._frustums;for(let n=0;n<e._count;n++)t[n]===void 0&&(t[n]=new Rn),t[n].copy(a[n]);return this._count=e._count,this}clone(){return new i().copy(this)}};var bs=class extends Ut{constructor(e=[],t=mn,a,n,s,r,c,o,h,d){super(e,t,a,n,s,r,c,o,h,d),this.isCubeTexture=!0,this.flipY=!1}get images(){return this.image}set images(e){this.image=e}},fn=class extends Ut{constructor(e,t,a,n,s,r,c,o,h){super(e,t,a,n,s,r,c,o,h),this.isCanvasTexture=!0,this.needsUpdate=!0}};var La=class extends Ut{constructor(e,t,a=xa,n,s,r,c=vt,o=vt,h,d=Wa,b=1){if(d!==Wa&&d!==$a)throw new Error("THREE.DepthTexture: format must be either THREE.DepthFormat or THREE.DepthStencilFormat");let m={width:e,height:t,depth:b};super(m,n,s,r,c,o,d,a,h),this.isDepthTexture=!0,this.flipY=!1,this.generateMipmaps=!1,this.compareFunction=null}copy(e){return super.copy(e),this.source=new Ri(Object.assign({},e.image)),this.compareFunction=e.compareFunction,this}toJSON(e){let t=super.toJSON(e);return t.compareFunction=this.compareFunction,t}},ps=class extends La{constructor(e,t=xa,a=mn,n,s,r=vt,c=vt,o,h=Wa){let d={width:e,height:e,depth:1},b=[d,d,d,d,d,d];super(e,e,t,a,n,s,r,c,o,h),this.image=b,this.isCubeDepthTexture=!0,this.isCubeTexture=!0}get images(){return this.image}set images(e){this.image=e}},ms=class extends Ut{constructor(e=null){super(),this.sourceTexture=e,this.isExternalTexture=!0}copy(e){return super.copy(e),this.sourceTexture=e.sourceTexture,this}},Ka=class i extends yt{constructor(e=1,t=1,a=1,n=1,s=1,r=1){super(),this.type="BoxGeometry",this.parameters={width:e,height:t,depth:a,widthSegments:n,heightSegments:s,depthSegments:r};let c=this;n=Math.floor(n),s=Math.floor(s),r=Math.floor(r);let o=[],h=[],d=[],b=[],m=0,u=0;p("z","y","x",-1,-1,a,t,e,r,s,0),p("z","y","x",1,-1,a,t,-e,r,s,1),p("x","z","y",1,1,e,a,t,n,r,2),p("x","z","y",1,-1,e,a,-t,n,r,3),p("x","y","z",1,-1,e,t,a,n,s,4),p("x","y","z",-1,-1,e,t,-a,n,s,5),this.setIndex(o),this.setAttribute("position",new Ue(h,3)),this.setAttribute("normal",new Ue(d,3)),this.setAttribute("uv",new Ue(b,2));function p(g,f,l,y,_,x,M,w,v,S,E){let R=x/v,I=M/S,N=x/2,C=M/2,L=w/2,F=v+1,U=S+1,D=0,H=0,G=new O;for(let V=0;V<U;V++){let $=V*I-C;for(let ne=0;ne<F;ne++){let Ie=ne*R-N;G[g]=Ie*y,G[f]=$*_,G[l]=L,h.push(G.x,G.y,G.z),G[g]=0,G[f]=0,G[l]=w>0?1:-1,d.push(G.x,G.y,G.z),b.push(ne/v),b.push(1-V/S),D+=1}}for(let V=0;V<S;V++)for(let $=0;$<v;$++){let ne=m+$+F*V,Ie=m+$+F*(V+1),P=m+($+1)+F*(V+1),X=m+($+1)+F*V;o.push(ne,Ie,X),o.push(Ie,P,X),H+=6}c.addGroup(u,H,E),u+=H,m+=D}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.width,e.height,e.depth,e.widthSegments,e.heightSegments,e.depthSegments)}};var Ci=class i extends yt{constructor(e=1,t=32,a=0,n=Math.PI*2){super(),this.type="CircleGeometry",this.parameters={radius:e,segments:t,thetaStart:a,thetaLength:n},t=Math.max(3,t);let s=[],r=[],c=[],o=[],h=new O,d=new se;r.push(0,0,0),c.push(0,0,1),o.push(.5,.5);for(let b=0,m=3;b<=t;b++,m+=3){let u=a+b/t*n;h.x=e*Math.cos(u),h.y=e*Math.sin(u),r.push(h.x,h.y,h.z),c.push(0,0,1),d.x=(r[m]/e+1)/2,d.y=(r[m+1]/e+1)/2,o.push(d.x,d.y)}for(let b=1;b<=t;b++)s.push(b,b+1,0);this.setIndex(s),this.setAttribute("position",new Ue(r,3)),this.setAttribute("normal",new Ue(c,3)),this.setAttribute("uv",new Ue(o,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radius,e.segments,e.thetaStart,e.thetaLength)}},Sa=class i extends yt{constructor(e=1,t=1,a=1,n=32,s=1,r=!1,c=0,o=Math.PI*2){super(),this.type="CylinderGeometry",this.parameters={radiusTop:e,radiusBottom:t,height:a,radialSegments:n,heightSegments:s,openEnded:r,thetaStart:c,thetaLength:o};let h=this;n=Math.floor(n),s=Math.floor(s);let d=[],b=[],m=[],u=[],p=0,g=[],f=a/2,l=0;y(),r===!1&&(e>0&&_(!0),t>0&&_(!1)),this.setIndex(d),this.setAttribute("position",new Ue(b,3)),this.setAttribute("normal",new Ue(m,3)),this.setAttribute("uv",new Ue(u,2));function y(){let x=new O,M=new O,w=0,v=(t-e)/a;for(let S=0;S<=s;S++){let E=[],R=S/s,I=R*(t-e)+e;for(let N=0;N<=n;N++){let C=N/n,L=C*o+c,F=Math.sin(L),U=Math.cos(L);M.x=I*F,M.y=-R*a+f,M.z=I*U,b.push(M.x,M.y,M.z),x.set(F,v,U).normalize(),m.push(x.x,x.y,x.z),u.push(C,1-R),E.push(p++)}g.push(E)}for(let S=0;S<n;S++)for(let E=0;E<s;E++){let R=g[E][S],I=g[E+1][S],N=g[E+1][S+1],C=g[E][S+1];(e>0||E!==0)&&(d.push(R,I,C),w+=3),(t>0||E!==s-1)&&(d.push(I,N,C),w+=3)}h.addGroup(l,w,0),l+=w}function _(x){let M=p,w=new se,v=new O,S=0,E=x===!0?e:t,R=x===!0?1:-1;for(let N=1;N<=n;N++)b.push(0,f*R,0),m.push(0,R,0),u.push(.5,.5),p++;let I=p;for(let N=0;N<=n;N++){let L=N/n*o+c,F=Math.cos(L),U=Math.sin(L);v.x=E*U,v.y=f*R,v.z=E*F,b.push(v.x,v.y,v.z),m.push(0,R,0),w.x=F*.5+.5,w.y=U*.5*R+.5,u.push(w.x,w.y),p++}for(let N=0;N<n;N++){let C=M+N,L=I+N;x===!0?d.push(L,L+1,C):d.push(L+1,L,C),S+=3}h.addGroup(l,S,x===!0?1:2),l+=S}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radiusTop,e.radiusBottom,e.height,e.radialSegments,e.heightSegments,e.openEnded,e.thetaStart,e.thetaLength)}};var pa=class{constructor(){this.type="Curve",this.arcLengthDivisions=200,this.needsUpdate=!1,this.cacheArcLengths=null}getPoint(){We("Curve: .getPoint() not implemented.")}getPointAt(e,t){let a=this.getUtoTmapping(e);return this.getPoint(a,t)}getPoints(e=5){let t=[];for(let a=0;a<=e;a++)t.push(this.getPoint(a/e));return t}getSpacedPoints(e=5){let t=[];for(let a=0;a<=e;a++)t.push(this.getPointAt(a/e));return t}getLength(){let e=this.getLengths();return e[e.length-1]}getLengths(e=this.arcLengthDivisions){if(this.cacheArcLengths&&this.cacheArcLengths.length===e+1&&!this.needsUpdate)return this.cacheArcLengths;this.needsUpdate=!1;let t=[],a,n=this.getPoint(0),s=0;t.push(0);for(let r=1;r<=e;r++)a=this.getPoint(r/e),s+=a.distanceTo(n),t.push(s),n=a;return this.cacheArcLengths=t,t}updateArcLengths(){this.needsUpdate=!0,this.getLengths()}getUtoTmapping(e,t=null){let a=this.getLengths(),n=0,s=a.length,r;t?r=t:r=e*a[s-1];let c=0,o=s-1,h;for(;c<=o;)if(n=Math.floor(c+(o-c)/2),h=a[n]-r,h<0)c=n+1;else if(h>0)o=n-1;else{o=n;break}if(n=o,a[n]===r)return n/(s-1);let d=a[n],m=a[n+1]-d,u=(r-d)/m;return(n+u)/(s-1)}getTangent(e,t){let n=e-1e-4,s=e+1e-4;n<0&&(n=0),s>1&&(s=1);let r=this.getPoint(n),c=this.getPoint(s),o=t||(r.isVector2?new se:new O);return o.copy(c).sub(r).normalize(),o}getTangentAt(e,t){let a=this.getUtoTmapping(e);return this.getTangent(a,t)}computeFrenetFrames(e,t=!1){let a=new O,n=[],s=[],r=[],c=new O,o=new ht;for(let u=0;u<=e;u++){let p=u/e;n[u]=this.getTangentAt(p,new O)}s[0]=new O,r[0]=new O;let h=Number.MAX_VALUE,d=Math.abs(n[0].x),b=Math.abs(n[0].y),m=Math.abs(n[0].z);d<=h&&(h=d,a.set(1,0,0)),b<=h&&(h=b,a.set(0,1,0)),m<=h&&a.set(0,0,1),c.crossVectors(n[0],a).normalize(),s[0].crossVectors(n[0],c),r[0].crossVectors(n[0],s[0]);for(let u=1;u<=e;u++){if(s[u]=s[u-1].clone(),r[u]=r[u-1].clone(),c.crossVectors(n[u-1],n[u]),c.length()>Number.EPSILON){c.normalize();let p=Math.acos(tt(n[u-1].dot(n[u]),-1,1));s[u].applyMatrix4(o.makeRotationAxis(c,p))}r[u].crossVectors(n[u],s[u])}if(t===!0){let u=Math.acos(tt(s[0].dot(s[e]),-1,1));u/=e,n[0].dot(c.crossVectors(s[0],s[e]))>0&&(u=-u);for(let p=1;p<=e;p++)s[p].applyMatrix4(o.makeRotationAxis(n[p],u*p)),r[p].crossVectors(n[p],s[p])}return{tangents:n,normals:s,binormals:r}}clone(){return new this.constructor().copy(this)}copy(e){return this.arcLengthDivisions=e.arcLengthDivisions,this.cacheArcLengths=null,this}toJSON(){let e={metadata:{version:4.7,type:"Curve",generator:"Curve.toJSON"}};return e.arcLengthDivisions=this.arcLengthDivisions,e.type=this.type,e}fromJSON(e){return this.arcLengthDivisions=e.arcLengthDivisions,this.cacheArcLengths=null,this}},ki=class extends pa{constructor(e=0,t=0,a=1,n=1,s=0,r=Math.PI*2,c=!1,o=0){super(),this.isEllipseCurve=!0,this.type="EllipseCurve",this.aX=e,this.aY=t,this.xRadius=a,this.yRadius=n,this.aStartAngle=s,this.aEndAngle=r,this.aClockwise=c,this.aRotation=o}getPoint(e,t=new se){let a=t,n=Math.PI*2,s=this.aEndAngle-this.aStartAngle,r=Math.abs(s)<Number.EPSILON;for(;s<0;)s+=n;for(;s>n;)s-=n;s<Number.EPSILON&&(r?s=0:s=n),this.aClockwise===!0&&!r&&(s===n?s=-n:s=s-n);let c=this.aStartAngle+e*s,o=this.aX+this.xRadius*Math.cos(c),h=this.aY+this.yRadius*Math.sin(c);if(this.aRotation!==0){let d=Math.cos(this.aRotation),b=Math.sin(this.aRotation),m=o-this.aX,u=h-this.aY;o=m*d-u*b+this.aX,h=m*b+u*d+this.aY}return a.set(o,h)}copy(e){return super.copy(e),this.aX=e.aX,this.aY=e.aY,this.xRadius=e.xRadius,this.yRadius=e.yRadius,this.aStartAngle=e.aStartAngle,this.aEndAngle=e.aEndAngle,this.aClockwise=e.aClockwise,this.aRotation=e.aRotation,this}toJSON(){let e=super.toJSON();return e.aX=this.aX,e.aY=this.aY,e.xRadius=this.xRadius,e.yRadius=this.yRadius,e.aStartAngle=this.aStartAngle,e.aEndAngle=this.aEndAngle,e.aClockwise=this.aClockwise,e.aRotation=this.aRotation,e}fromJSON(e){return super.fromJSON(e),this.aX=e.aX,this.aY=e.aY,this.xRadius=e.xRadius,this.yRadius=e.yRadius,this.aStartAngle=e.aStartAngle,this.aEndAngle=e.aEndAngle,this.aClockwise=e.aClockwise,this.aRotation=e.aRotation,this}},jr=class extends ki{constructor(e,t,a,n,s,r){super(e,t,a,a,n,s,r),this.isArcCurve=!0,this.type="ArcCurve"}};function jh(){let i=0,e=0,t=0,a=0;function n(s,r,c,o){i=s,e=c,t=-3*s+3*r-2*c-o,a=2*s-2*r+c+o}return{initCatmullRom:function(s,r,c,o,h){n(r,c,h*(c-s),h*(o-r))},initNonuniformCatmullRom:function(s,r,c,o,h,d,b){let m=(r-s)/h-(c-s)/(h+d)+(c-r)/d,u=(c-r)/d-(o-r)/(d+b)+(o-c)/b;m*=d,u*=d,n(r,c,m,u)},calc:function(s){let r=s*s,c=r*s;return i+e*s+t*r+a*c}}}var Xl=new O,Jl=new O,th=new jh,ah=new jh,nh=new jh,Gr=class extends pa{constructor(e=[],t=!1,a="centripetal",n=.5){super(),this.isCatmullRomCurve3=!0,this.type="CatmullRomCurve3",this.points=e,this.closed=t,this.curveType=a,this.tension=n}getPoint(e,t=new O){let a=t,n=this.points,s=n.length,r=(s-(this.closed?0:1))*e,c=Math.floor(r),o=r-c;this.closed?c+=c>0?0:(Math.floor(Math.abs(c)/s)+1)*s:o===0&&c===s-1&&(c=s-2,o=1);let h,d;this.closed||c>0?h=n[(c-1)%s]:(Jl.subVectors(n[0],n[1]).add(n[0]),h=Jl);let b=n[c%s],m=n[(c+1)%s];if(this.closed||c+2<s?d=n[(c+2)%s]:(Xl.subVectors(n[s-1],n[s-2]).add(n[s-1]),d=Xl),this.curveType==="centripetal"||this.curveType==="chordal"){let u=this.curveType==="chordal"?.5:.25,p=Math.pow(h.distanceToSquared(b),u),g=Math.pow(b.distanceToSquared(m),u),f=Math.pow(m.distanceToSquared(d),u);g<1e-4&&(g=1),p<1e-4&&(p=g),f<1e-4&&(f=g),th.initNonuniformCatmullRom(h.x,b.x,m.x,d.x,p,g,f),ah.initNonuniformCatmullRom(h.y,b.y,m.y,d.y,p,g,f),nh.initNonuniformCatmullRom(h.z,b.z,m.z,d.z,p,g,f)}else this.curveType==="catmullrom"&&(th.initCatmullRom(h.x,b.x,m.x,d.x,this.tension),ah.initCatmullRom(h.y,b.y,m.y,d.y,this.tension),nh.initCatmullRom(h.z,b.z,m.z,d.z,this.tension));return a.set(th.calc(o),ah.calc(o),nh.calc(o)),a}copy(e){super.copy(e),this.points=[];for(let t=0,a=e.points.length;t<a;t++){let n=e.points[t];this.points.push(n.clone())}return this.closed=e.closed,this.curveType=e.curveType,this.tension=e.tension,this}toJSON(){let e=super.toJSON();e.points=[];for(let t=0,a=this.points.length;t<a;t++){let n=this.points[t];e.points.push(n.toArray())}return e.closed=this.closed,e.curveType=this.curveType,e.tension=this.tension,e}fromJSON(e){super.fromJSON(e),this.points=[];for(let t=0,a=e.points.length;t<a;t++){let n=e.points[t];this.points.push(new O().fromArray(n))}return this.closed=e.closed,this.curveType=e.curveType,this.tension=e.tension,this}};function Kl(i,e,t,a,n){let s=(a-e)*.5,r=(n-t)*.5,c=i*i,o=i*c;return(2*t-2*a+s+r)*o+(-3*t+3*a-2*s-r)*c+s*i+t}function ku(i,e){let t=1-i;return t*t*e}function Pu(i,e){return 2*(1-i)*i*e}function Nu(i,e){return i*i*e}function ns(i,e,t,a){return ku(i,e)+Pu(i,t)+Nu(i,a)}function Fu(i,e){let t=1-i;return t*t*t*e}function Du(i,e){let t=1-i;return 3*t*t*i*e}function Lu(i,e){return 3*(1-i)*i*i*e}function zu(i,e){return i*i*i*e}function is(i,e,t,a,n){return Fu(i,e)+Du(i,t)+Lu(i,a)+zu(i,n)}var gs=class extends pa{constructor(e=new se,t=new se,a=new se,n=new se){super(),this.isCubicBezierCurve=!0,this.type="CubicBezierCurve",this.v0=e,this.v1=t,this.v2=a,this.v3=n}getPoint(e,t=new se){let a=t,n=this.v0,s=this.v1,r=this.v2,c=this.v3;return a.set(is(e,n.x,s.x,r.x,c.x),is(e,n.y,s.y,r.y,c.y)),a}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this.v3.copy(e.v3),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e.v3=this.v3.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this.v3.fromArray(e.v3),this}},Hr=class extends pa{constructor(e=new O,t=new O,a=new O,n=new O){super(),this.isCubicBezierCurve3=!0,this.type="CubicBezierCurve3",this.v0=e,this.v1=t,this.v2=a,this.v3=n}getPoint(e,t=new O){let a=t,n=this.v0,s=this.v1,r=this.v2,c=this.v3;return a.set(is(e,n.x,s.x,r.x,c.x),is(e,n.y,s.y,r.y,c.y),is(e,n.z,s.z,r.z,c.z)),a}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this.v3.copy(e.v3),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e.v3=this.v3.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this.v3.fromArray(e.v3),this}},xs=class extends pa{constructor(e=new se,t=new se){super(),this.isLineCurve=!0,this.type="LineCurve",this.v1=e,this.v2=t}getPoint(e,t=new se){let a=t;return e===1?a.copy(this.v2):(a.copy(this.v2).sub(this.v1),a.multiplyScalar(e).add(this.v1)),a}getPointAt(e,t){return this.getPoint(e,t)}getTangent(e,t=new se){return t.subVectors(this.v2,this.v1).normalize()}getTangentAt(e,t){return this.getTangent(e,t)}copy(e){return super.copy(e),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},Vr=class extends pa{constructor(e=new O,t=new O){super(),this.isLineCurve3=!0,this.type="LineCurve3",this.v1=e,this.v2=t}getPoint(e,t=new O){let a=t;return e===1?a.copy(this.v2):(a.copy(this.v2).sub(this.v1),a.multiplyScalar(e).add(this.v1)),a}getPointAt(e,t){return this.getPoint(e,t)}getTangent(e,t=new O){return t.subVectors(this.v2,this.v1).normalize()}getTangentAt(e,t){return this.getTangent(e,t)}copy(e){return super.copy(e),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},vs=class extends pa{constructor(e=new se,t=new se,a=new se){super(),this.isQuadraticBezierCurve=!0,this.type="QuadraticBezierCurve",this.v0=e,this.v1=t,this.v2=a}getPoint(e,t=new se){let a=t,n=this.v0,s=this.v1,r=this.v2;return a.set(ns(e,n.x,s.x,r.x),ns(e,n.y,s.y,r.y)),a}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},Wr=class extends pa{constructor(e=new O,t=new O,a=new O){super(),this.isQuadraticBezierCurve3=!0,this.type="QuadraticBezierCurve3",this.v0=e,this.v1=t,this.v2=a}getPoint(e,t=new O){let a=t,n=this.v0,s=this.v1,r=this.v2;return a.set(ns(e,n.x,s.x,r.x),ns(e,n.y,s.y,r.y),ns(e,n.z,s.z,r.z)),a}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},ys=class extends pa{constructor(e=[]){super(),this.isSplineCurve=!0,this.type="SplineCurve",this.points=e}getPoint(e,t=new se){let a=t,n=this.points,s=(n.length-1)*e,r=Math.floor(s),c=s-r,o=n[r===0?r:r-1],h=n[r],d=n[r>n.length-2?n.length-1:r+1],b=n[r>n.length-3?n.length-1:r+2];return a.set(Kl(c,o.x,h.x,d.x,b.x),Kl(c,o.y,h.y,d.y,b.y)),a}copy(e){super.copy(e),this.points=[];for(let t=0,a=e.points.length;t<a;t++){let n=e.points[t];this.points.push(n.clone())}return this}toJSON(){let e=super.toJSON();e.points=[];for(let t=0,a=this.points.length;t<a;t++){let n=this.points[t];e.points.push(n.toArray())}return e}fromJSON(e){super.fromJSON(e),this.points=[];for(let t=0,a=e.points.length;t<a;t++){let n=e.points[t];this.points.push(new se().fromArray(n))}return this}},hh=Object.freeze({__proto__:null,ArcCurve:jr,CatmullRomCurve3:Gr,CubicBezierCurve:gs,CubicBezierCurve3:Hr,EllipseCurve:ki,LineCurve:xs,LineCurve3:Vr,QuadraticBezierCurve:vs,QuadraticBezierCurve3:Wr,SplineCurve:ys}),qr=class extends pa{constructor(){super(),this.type="CurvePath",this.curves=[],this.autoClose=!1,this.cacheLengths=null}add(e){this.curves.push(e)}closePath(){let e=this.curves[0].getPoint(0),t=this.curves[this.curves.length-1].getPoint(1);if(!e.equals(t)){let a=e.isVector2===!0?"LineCurve":"LineCurve3";this.curves.push(new hh[a](t,e))}return this}getPoint(e,t){let a=e*this.getLength(),n=this.getCurveLengths(),s=0;for(;s<n.length;){if(n[s]>=a){let r=n[s]-a,c=this.curves[s],o=c.getLength(),h=o===0?0:1-r/o;return c.getPointAt(h,t)}s++}return null}getLength(){let e=this.getCurveLengths();return e[e.length-1]}updateArcLengths(){this.needsUpdate=!0,this.cacheLengths=null,this.getCurveLengths()}getCurveLengths(){if(this.cacheLengths&&this.cacheLengths.length===this.curves.length)return this.cacheLengths;let e=[],t=0;for(let a=0,n=this.curves.length;a<n;a++)t+=this.curves[a].getLength(),e.push(t);return this.cacheLengths=e,e}getSpacedPoints(e=40){let t=[];for(let a=0;a<=e;a++)t.push(this.getPoint(a/e));return this.autoClose&&t.push(t[0]),t}getPoints(e=12){let t=[],a;for(let n=0,s=this.curves;n<s.length;n++){let r=s[n],c=r.isEllipseCurve?e*2:r.isLineCurve||r.isLineCurve3?1:r.isSplineCurve?e*r.points.length:e,o=r.getPoints(c);for(let h=0;h<o.length;h++){let d=o[h];a&&a.equals(d)||(t.push(d),a=d)}}return this.autoClose&&t.length>1&&!t[t.length-1].equals(t[0])&&t.push(t[0]),t}copy(e){super.copy(e),this.curves=[];for(let t=0,a=e.curves.length;t<a;t++){let n=e.curves[t];this.curves.push(n.clone())}return this.autoClose=e.autoClose,this.cacheLengths=null,this}toJSON(){let e=super.toJSON();e.autoClose=this.autoClose,e.curves=[];for(let t=0,a=this.curves.length;t<a;t++){let n=this.curves[t];e.curves.push(n.toJSON())}return e}fromJSON(e){super.fromJSON(e),this.autoClose=e.autoClose,this.curves=[];for(let t=0,a=e.curves.length;t<a;t++){let n=e.curves[t];this.curves.push(new hh[n.type]().fromJSON(n))}return this.cacheLengths=null,this}},un=class extends qr{constructor(e){super(),this.type="Path",this.currentPoint=new se,e&&this.setFromPoints(e)}setFromPoints(e){this.moveTo(e[0].x,e[0].y);for(let t=1,a=e.length;t<a;t++)this.lineTo(e[t].x,e[t].y);return this}moveTo(e,t){return this.currentPoint.set(e,t),this}lineTo(e,t){let a=new xs(this.currentPoint.clone(),new se(e,t));return this.curves.push(a),this.currentPoint.set(e,t),this}quadraticCurveTo(e,t,a,n){let s=new vs(this.currentPoint.clone(),new se(e,t),new se(a,n));return this.curves.push(s),this.currentPoint.set(a,n),this}bezierCurveTo(e,t,a,n,s,r){let c=new gs(this.currentPoint.clone(),new se(e,t),new se(a,n),new se(s,r));return this.curves.push(c),this.currentPoint.set(s,r),this}splineThru(e){let t=[this.currentPoint.clone()].concat(e),a=new ys(t);return this.curves.push(a),this.currentPoint.copy(e[e.length-1]),this}arc(e,t,a,n,s,r){let c=this.currentPoint.x,o=this.currentPoint.y;return this.absarc(e+c,t+o,a,n,s,r),this}absarc(e,t,a,n,s,r){return this.absellipse(e,t,a,a,n,s,r),this}ellipse(e,t,a,n,s,r,c,o){let h=this.currentPoint.x,d=this.currentPoint.y;return this.absellipse(e+h,t+d,a,n,s,r,c,o),this}absellipse(e,t,a,n,s,r,c,o){let h=new ki(e,t,a,n,s,r,c,o);if(this.curves.length>0){let b=h.getPoint(0);b.equals(this.currentPoint)||this.lineTo(b.x,b.y)}this.curves.push(h);let d=h.getPoint(1);return this.currentPoint.copy(d),this}copy(e){return super.copy(e),this.currentPoint.copy(e.currentPoint),this}toJSON(){let e=super.toJSON();return e.currentPoint=this.currentPoint.toArray(),e}fromJSON(e){return super.fromJSON(e),this.currentPoint.fromArray(e.currentPoint),this}},Ya=class extends un{constructor(e){super(e),this.uuid=Oi(),this.type="Shape",this.holes=[]}getPointsHoles(e){let t=[];for(let a=0,n=this.holes.length;a<n;a++)t[a]=this.holes[a].getPoints(e);return t}extractPoints(e){return{shape:this.getPoints(e),holes:this.getPointsHoles(e)}}copy(e){super.copy(e),this.holes=[];for(let t=0,a=e.holes.length;t<a;t++){let n=e.holes[t];this.holes.push(n.clone())}return this}toJSON(){let e=super.toJSON();e.uuid=this.uuid,e.holes=[];for(let t=0,a=this.holes.length;t<a;t++){let n=this.holes[t];e.holes.push(n.toJSON())}return e}fromJSON(e){super.fromJSON(e),this.uuid=e.uuid,this.holes=[];for(let t=0,a=e.holes.length;t<a;t++){let n=e.holes[t];this.holes.push(new un().fromJSON(n))}return this}};function Uu(i,e,t=2){let a=e&&e.length,n=a?e[0]*t:i.length,s=Ud(i,0,n,t,!0),r=[];if(!s||s.next===s.prev)return r;let c,o,h;if(a&&(s=Hu(i,e,s,t)),i.length>80*t){c=i[0],o=i[1];let d=c,b=o;for(let m=t;m<n;m+=t){let u=i[m],p=i[m+1];u<c&&(c=u),p<o&&(o=p),u>d&&(d=u),p>b&&(b=p)}h=Math.max(d-c,b-o),h=h!==0?32767/h:0}return Ms(s,r,t,c,o,h,0),r}function Ud(i,e,t,a,n){let s;if(n===eb(i,e,t,a)>0)for(let r=e;r<t;r+=a)s=Yl(r/a|0,i[r],i[r+1],s);else for(let r=t-a;r>=e;r-=a)s=Yl(r/a|0,i[r],i[r+1],s);return s&&Pi(s,s.next)&&(ws(s),s=s.next),s}function Yn(i,e){if(!i)return i;e||(e=i);let t=i,a;do if(a=!1,!t.steiner&&(Pi(t,t.next)||Et(t.prev,t,t.next)===0)){if(ws(t),t=e=t.prev,t===t.next)break;a=!0}else t=t.next;while(a||t!==e);return e}function Ms(i,e,t,a,n,s,r){if(!i)return;!r&&s&&Ju(i,a,n,s);let c=i;for(;i.prev!==i.next;){let o=i.prev,h=i.next;if(s?Bu(i,a,n,s):Ou(i)){e.push(o.i,i.i,h.i),ws(i),i=h.next,c=h.next;continue}if(i=h,i===c){r?r===1?(i=ju(Yn(i),e),Ms(i,e,t,a,n,s,2)):r===2&&Gu(i,e,t,a,n,s):Ms(Yn(i),e,t,a,n,s,1);break}}}function Ou(i){let e=i.prev,t=i,a=i.next;if(Et(e,t,a)>=0)return!1;let n=e.x,s=t.x,r=a.x,c=e.y,o=t.y,h=a.y,d=Math.min(n,s,r),b=Math.min(c,o,h),m=Math.max(n,s,r),u=Math.max(c,o,h),p=a.next;for(;p!==e;){if(p.x>=d&&p.x<=m&&p.y>=b&&p.y<=u&&as(n,c,s,o,r,h,p.x,p.y)&&Et(p.prev,p,p.next)>=0)return!1;p=p.next}return!0}function Bu(i,e,t,a){let n=i.prev,s=i,r=i.next;if(Et(n,s,r)>=0)return!1;let c=n.x,o=s.x,h=r.x,d=n.y,b=s.y,m=r.y,u=Math.min(c,o,h),p=Math.min(d,b,m),g=Math.max(c,o,h),f=Math.max(d,b,m),l=lh(u,p,e,t,a),y=lh(g,f,e,t,a),_=i.prevZ,x=i.nextZ;for(;_&&_.z>=l&&x&&x.z<=y;){if(_.x>=u&&_.x<=g&&_.y>=p&&_.y<=f&&_!==n&&_!==r&&as(c,d,o,b,h,m,_.x,_.y)&&Et(_.prev,_,_.next)>=0||(_=_.prevZ,x.x>=u&&x.x<=g&&x.y>=p&&x.y<=f&&x!==n&&x!==r&&as(c,d,o,b,h,m,x.x,x.y)&&Et(x.prev,x,x.next)>=0))return!1;x=x.nextZ}for(;_&&_.z>=l;){if(_.x>=u&&_.x<=g&&_.y>=p&&_.y<=f&&_!==n&&_!==r&&as(c,d,o,b,h,m,_.x,_.y)&&Et(_.prev,_,_.next)>=0)return!1;_=_.prevZ}for(;x&&x.z<=y;){if(x.x>=u&&x.x<=g&&x.y>=p&&x.y<=f&&x!==n&&x!==r&&as(c,d,o,b,h,m,x.x,x.y)&&Et(x.prev,x,x.next)>=0)return!1;x=x.nextZ}return!0}function ju(i,e){let t=i;do{let a=t.prev,n=t.next.next;!Pi(a,n)&&Bd(a,t,t.next,n)&&_s(a,n)&&_s(n,a)&&(e.push(a.i,t.i,n.i),ws(t),ws(t.next),t=i=n),t=t.next}while(t!==i);return Yn(t)}function Gu(i,e,t,a,n,s){let r=i;do{let c=r.next.next;for(;c!==r.prev;){if(r.i!==c.i&&Zu(r,c)){let o=jd(r,c);r=Yn(r,r.next),o=Yn(o,o.next),Ms(r,e,t,a,n,s,0),Ms(o,e,t,a,n,s,0);return}c=c.next}r=r.next}while(r!==i)}function Hu(i,e,t,a){let n=[];for(let s=0,r=e.length;s<r;s++){let c=e[s]*a,o=s<r-1?e[s+1]*a:i.length,h=Ud(i,c,o,a,!1);h===h.next&&(h.steiner=!0),n.push(Yu(h))}n.sort(Vu);for(let s=0;s<n.length;s++)t=Wu(n[s],t);return t}function Vu(i,e){let t=i.x-e.x;if(t===0&&(t=i.y-e.y,t===0)){let a=(i.next.y-i.y)/(i.next.x-i.x),n=(e.next.y-e.y)/(e.next.x-e.x);t=a-n}return t}function Wu(i,e){let t=qu(i,e);if(!t)return e;let a=jd(t,i);return Yn(a,a.next),Yn(t,t.next)}function qu(i,e){let t=e,a=i.x,n=i.y,s=-1/0,r;if(Pi(i,t))return t;do{if(Pi(i,t.next))return t.next;if(n<=t.y&&n>=t.next.y&&t.next.y!==t.y){let b=t.x+(n-t.y)*(t.next.x-t.x)/(t.next.y-t.y);if(b<=a&&b>s&&(s=b,r=t.x<t.next.x?t:t.next,b===a))return r}t=t.next}while(t!==e);if(!r)return null;let c=r,o=r.x,h=r.y,d=1/0;t=r;do{if(a>=t.x&&t.x>=o&&a!==t.x&&Od(n<h?a:s,n,o,h,n<h?s:a,n,t.x,t.y)){let b=Math.abs(n-t.y)/(a-t.x);_s(t,i)&&(b<d||b===d&&(t.x>r.x||t.x===r.x&&Xu(r,t)))&&(r=t,d=b)}t=t.next}while(t!==c);return r}function Xu(i,e){return Et(i.prev,i,e.prev)<0&&Et(e.next,i,i.next)<0}function Ju(i,e,t,a){let n=i;do n.z===0&&(n.z=lh(n.x,n.y,e,t,a)),n.prevZ=n.prev,n.nextZ=n.next,n=n.next;while(n!==i);n.prevZ.nextZ=null,n.prevZ=null,Ku(n)}function Ku(i){let e,t=1;do{let a=i,n;i=null;let s=null;for(e=0;a;){e++;let r=a,c=0;for(let h=0;h<t&&(c++,r=r.nextZ,!!r);h++);let o=t;for(;c>0||o>0&&r;)c!==0&&(o===0||!r||a.z<=r.z)?(n=a,a=a.nextZ,c--):(n=r,r=r.nextZ,o--),s?s.nextZ=n:i=n,n.prevZ=s,s=n;a=r}s.nextZ=null,t*=2}while(e>1);return i}function lh(i,e,t,a,n){return i=(i-t)*n|0,e=(e-a)*n|0,i=(i|i<<8)&16711935,i=(i|i<<4)&252645135,i=(i|i<<2)&858993459,i=(i|i<<1)&1431655765,e=(e|e<<8)&16711935,e=(e|e<<4)&252645135,e=(e|e<<2)&858993459,e=(e|e<<1)&1431655765,i|e<<1}function Yu(i){let e=i,t=i;do(e.x<t.x||e.x===t.x&&e.y<t.y)&&(t=e),e=e.next;while(e!==i);return t}function Od(i,e,t,a,n,s,r,c){return(n-r)*(e-c)>=(i-r)*(s-c)&&(i-r)*(a-c)>=(t-r)*(e-c)&&(t-r)*(s-c)>=(n-r)*(a-c)}function as(i,e,t,a,n,s,r,c){return!(i===r&&e===c)&&Od(i,e,t,a,n,s,r,c)}function Zu(i,e){return i.next.i!==e.i&&i.prev.i!==e.i&&!Qu(i,e)&&(_s(i,e)&&_s(e,i)&&$u(i,e)&&(Et(i.prev,i,e.prev)||Et(i,e.prev,e))||Pi(i,e)&&Et(i.prev,i,i.next)>0&&Et(e.prev,e,e.next)>0)}function Et(i,e,t){return(e.y-i.y)*(t.x-e.x)-(e.x-i.x)*(t.y-e.y)}function Pi(i,e){return i.x===e.x&&i.y===e.y}function Bd(i,e,t,a){let n=vr(Et(i,e,t)),s=vr(Et(i,e,a)),r=vr(Et(t,a,i)),c=vr(Et(t,a,e));return!!(n!==s&&r!==c||n===0&&xr(i,t,e)||s===0&&xr(i,a,e)||r===0&&xr(t,i,a)||c===0&&xr(t,e,a))}function xr(i,e,t){return e.x<=Math.max(i.x,t.x)&&e.x>=Math.min(i.x,t.x)&&e.y<=Math.max(i.y,t.y)&&e.y>=Math.min(i.y,t.y)}function vr(i){return i>0?1:i<0?-1:0}function Qu(i,e){let t=i;do{if(t.i!==i.i&&t.next.i!==i.i&&t.i!==e.i&&t.next.i!==e.i&&Bd(t,t.next,i,e))return!0;t=t.next}while(t!==i);return!1}function _s(i,e){return Et(i.prev,i,i.next)<0?Et(i,e,i.next)>=0&&Et(i,i.prev,e)>=0:Et(i,e,i.prev)<0||Et(i,i.next,e)<0}function $u(i,e){let t=i,a=!1,n=(i.x+e.x)/2,s=(i.y+e.y)/2;do t.y>s!=t.next.y>s&&t.next.y!==t.y&&n<(t.next.x-t.x)*(s-t.y)/(t.next.y-t.y)+t.x&&(a=!a),t=t.next;while(t!==i);return a}function jd(i,e){let t=dh(i.i,i.x,i.y),a=dh(e.i,e.x,e.y),n=i.next,s=e.prev;return i.next=e,e.prev=i,t.next=n,n.prev=t,a.next=t,t.prev=a,s.next=a,a.prev=s,a}function Yl(i,e,t,a){let n=dh(i,e,t);return a?(n.next=a.next,n.prev=a,a.next.prev=n,a.next=n):(n.prev=n,n.next=n),n}function ws(i){i.next.prev=i.prev,i.prev.next=i.next,i.prevZ&&(i.prevZ.nextZ=i.nextZ),i.nextZ&&(i.nextZ.prevZ=i.prevZ)}function dh(i,e,t){return{i,x:e,y:t,prev:null,next:null,z:0,prevZ:null,nextZ:null,steiner:!1}}function eb(i,e,t,a){let n=0;for(let s=e,r=t-a;s<t;s+=a)n+=(i[r]-i[s])*(i[s+1]+i[r+1]),r=s;return n}var fh=class{static triangulate(e,t,a=2){return Uu(e,t,a)}},qn=class i{static area(e){let t=e.length,a=0;for(let n=t-1,s=0;s<t;n=s++)a+=e[n].x*e[s].y-e[s].x*e[n].y;return a*.5}static isClockWise(e){return i.area(e)<0}static triangulateShape(e,t){let a=[],n=[],s=[];Zl(e),Ql(a,e);let r=e.length;t.forEach(Zl);for(let o=0;o<t.length;o++)n.push(r),r+=t[o].length,Ql(a,t[o]);let c=fh.triangulate(a,n);for(let o=0;o<c.length;o+=3)s.push(c.slice(o,o+3));return s}};function Zl(i){let e=i.length;e>2&&i[e-1].equals(i[0])&&i.pop()}function Ql(i,e){for(let t=0;t<e.length;t++)i.push(e[t].x),i.push(e[t].y)}var bn=class i extends yt{constructor(e=new Ya([new se(.5,.5),new se(-.5,.5),new se(-.5,-.5),new se(.5,-.5)]),t={}){super(),this.type="ExtrudeGeometry",this.parameters={shapes:e,options:t},e=Array.isArray(e)?e:[e];let a=this,n=[],s=[];for(let c=0,o=e.length;c<o;c++){let h=e[c];r(h)}this.setAttribute("position",new Ue(n,3)),this.setAttribute("uv",new Ue(s,2)),this.computeVertexNormals();function r(c){let o=[],h=t.curveSegments!==void 0?t.curveSegments:12,d=t.steps!==void 0?t.steps:1,b=t.depth!==void 0?t.depth:1,m=t.bevelEnabled!==void 0?t.bevelEnabled:!0,u=t.bevelThickness!==void 0?t.bevelThickness:.2,p=t.bevelSize!==void 0?t.bevelSize:u-.1,g=t.bevelOffset!==void 0?t.bevelOffset:0,f=t.bevelSegments!==void 0?t.bevelSegments:3,l=t.extrudePath,y=t.UVGenerator!==void 0?t.UVGenerator:tb,_,x=!1,M,w,v,S;if(l){_=l.getSpacedPoints(d),x=!0,m=!1;let ee=l.isCatmullRomCurve3?l.closed:!1;M=l.computeFrenetFrames(d,ee),w=new O,v=new O,S=new O}m||(f=0,u=0,p=0,g=0);let E=c.extractPoints(h),R=E.shape,I=E.holes;!qn.isClockWise(R)&&(R=R.reverse());for(let ee=0,fe=I.length;ee<fe;ee++){let he=I[ee];qn.isClockWise(he)&&(I[ee]=he.reverse())}function C(ee){let he=10000000000000001e-36,Te=ee[0];for(let le=1;le<=ee.length;le++){let Ge=le%ee.length,De=ee[Ge],nt=De.x-Te.x,rt=De.y-Te.y,ft=nt*nt+rt*rt,j=Math.max(Math.abs(De.x),Math.abs(De.y),Math.abs(Te.x),Math.abs(Te.y)),Ct=he*j*j;if(ft<=Ct){ee.splice(Ge,1),le--;continue}Te=De}}C(R),I.forEach(C);let L=I.length,F=R;for(let ee=0;ee<L;ee++){let fe=I[ee];R=R.concat(fe)}function U(ee,fe,he){return fe||He("ExtrudeGeometry: vec does not exist"),ee.clone().addScaledVector(fe,he)}let D=R.length;function H(ee,fe,he){let Te,le,Ge,De=ee.x-fe.x,nt=ee.y-fe.y,rt=he.x-ee.x,ft=he.y-ee.y,j=De*De+nt*nt,Ct=De*ft-nt*rt;if(Math.abs(Ct)>Number.EPSILON){let it=Math.sqrt(j),mt=Math.sqrt(rt*rt+ft*ft),me=fe.x-nt/it,Rt=fe.y+De/it,je=he.x-ft/mt,Xe=he.y+rt/mt,k=((je-me)*ft-(Xe-Rt)*rt)/(De*ft-nt*rt);Te=me+De*k-ee.x,le=Rt+nt*k-ee.y;let A=Te*Te+le*le;if(A<=2)return new se(Te,le);Ge=Math.sqrt(A/2)}else{let it=!1;De>Number.EPSILON?rt>Number.EPSILON&&(it=!0):De<-Number.EPSILON?rt<-Number.EPSILON&&(it=!0):Math.sign(nt)===Math.sign(ft)&&(it=!0),it?(Te=-nt,le=De,Ge=Math.sqrt(j)):(Te=De,le=nt,Ge=Math.sqrt(j/2))}return new se(Te/Ge,le/Ge)}let G=[];for(let ee=0,fe=F.length,he=fe-1,Te=ee+1;ee<fe;ee++,he++,Te++)he===fe&&(he=0),Te===fe&&(Te=0),G[ee]=H(F[ee],F[he],F[Te]);let V=[],$,ne=G.concat();for(let ee=0,fe=L;ee<fe;ee++){let he=I[ee];$=[];for(let Te=0,le=he.length,Ge=le-1,De=Te+1;Te<le;Te++,Ge++,De++)Ge===le&&(Ge=0),De===le&&(De=0),$[Te]=H(he[Te],he[Ge],he[De]);V.push($),ne=ne.concat($)}let Ie;if(f===0)Ie=qn.triangulateShape(F,I);else{let ee=[],fe=[];for(let he=0;he<f;he++){let Te=he/f,le=u*Math.cos(Te*Math.PI/2),Ge=p*Math.sin(Te*Math.PI/2)+g;for(let De=0,nt=F.length;De<nt;De++){let rt=U(F[De],G[De],Ge);Ee(rt.x,rt.y,-le),Te===0&&ee.push(rt)}for(let De=0,nt=L;De<nt;De++){let rt=I[De];$=V[De];let ft=[];for(let j=0,Ct=rt.length;j<Ct;j++){let it=U(rt[j],$[j],Ge);Ee(it.x,it.y,-le),Te===0&&ft.push(it)}Te===0&&fe.push(ft)}}Ie=qn.triangulateShape(ee,fe)}let P=Ie.length,X=p+g;for(let ee=0;ee<D;ee++){let fe=m?U(R[ee],ne[ee],X):R[ee];x?(v.copy(M.normals[0]).multiplyScalar(fe.x),w.copy(M.binormals[0]).multiplyScalar(fe.y),S.copy(_[0]).add(v).add(w),Ee(S.x,S.y,S.z)):Ee(fe.x,fe.y,0)}for(let ee=1;ee<=d;ee++)for(let fe=0;fe<D;fe++){let he=m?U(R[fe],ne[fe],X):R[fe];x?(v.copy(M.normals[ee]).multiplyScalar(he.x),w.copy(M.binormals[ee]).multiplyScalar(he.y),S.copy(_[ee]).add(v).add(w),Ee(S.x,S.y,S.z)):Ee(he.x,he.y,b/d*ee)}for(let ee=f-1;ee>=0;ee--){let fe=ee/f,he=u*Math.cos(fe*Math.PI/2),Te=p*Math.sin(fe*Math.PI/2)+g;for(let le=0,Ge=F.length;le<Ge;le++){let De=U(F[le],G[le],Te);Ee(De.x,De.y,b+he)}for(let le=0,Ge=I.length;le<Ge;le++){let De=I[le];$=V[le];for(let nt=0,rt=De.length;nt<rt;nt++){let ft=U(De[nt],$[nt],Te);x?Ee(ft.x,ft.y+_[d-1].y,_[d-1].x+he):Ee(ft.x,ft.y,b+he)}}}ae(),be();function ae(){let ee=n.length/3;if(m){let fe=0,he=D*fe;for(let Te=0;Te<P;Te++){let le=Ie[Te];Je(le[2]+he,le[1]+he,le[0]+he)}fe=d+f*2,he=D*fe;for(let Te=0;Te<P;Te++){let le=Ie[Te];Je(le[0]+he,le[1]+he,le[2]+he)}}else{for(let fe=0;fe<P;fe++){let he=Ie[fe];Je(he[2],he[1],he[0])}for(let fe=0;fe<P;fe++){let he=Ie[fe];Je(he[0]+D*d,he[1]+D*d,he[2]+D*d)}}a.addGroup(ee,n.length/3-ee,0)}function be(){let ee=n.length/3,fe=0;ie(F,fe),fe+=F.length;for(let he=0,Te=I.length;he<Te;he++){let le=I[he];ie(le,fe),fe+=le.length}a.addGroup(ee,n.length/3-ee,1)}function ie(ee,fe){let he=ee.length;for(;--he>=0;){let Te=he,le=he-1;le<0&&(le=ee.length-1);for(let Ge=0,De=d+f*2;Ge<De;Ge++){let nt=D*Ge,rt=D*(Ge+1),ft=fe+Te+nt,j=fe+le+nt,Ct=fe+le+rt,it=fe+Te+rt;de(ft,j,Ct,it)}}}function Ee(ee,fe,he){o.push(ee),o.push(fe),o.push(he)}function Je(ee,fe,he){Be(ee),Be(fe),Be(he);let Te=n.length/3,le=y.generateTopUV(a,n,Te-3,Te-2,Te-1);Ze(le[0]),Ze(le[1]),Ze(le[2])}function de(ee,fe,he,Te){Be(ee),Be(fe),Be(Te),Be(fe),Be(he),Be(Te);let le=n.length/3,Ge=y.generateSideWallUV(a,n,le-6,le-3,le-2,le-1);Ze(Ge[0]),Ze(Ge[1]),Ze(Ge[3]),Ze(Ge[1]),Ze(Ge[2]),Ze(Ge[3])}function Be(ee){n.push(o[ee*3+0]),n.push(o[ee*3+1]),n.push(o[ee*3+2])}function Ze(ee){s.push(ee.x),s.push(ee.y)}}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}toJSON(){let e=super.toJSON(),t=this.parameters.shapes,a=this.parameters.options;return ab(t,a,e)}static fromJSON(e,t){let a=[];for(let s=0,r=e.shapes.length;s<r;s++){let c=t[e.shapes[s]];a.push(c)}let n=e.options.extrudePath;return n!==void 0&&(e.options.extrudePath=new hh[n.type]().fromJSON(n)),new i(a,e.options)}},tb={generateTopUV:function(i,e,t,a,n){let s=e[t*3],r=e[t*3+1],c=e[a*3],o=e[a*3+1],h=e[n*3],d=e[n*3+1];return[new se(s,r),new se(c,o),new se(h,d)]},generateSideWallUV:function(i,e,t,a,n,s){let r=e[t*3],c=e[t*3+1],o=e[t*3+2],h=e[a*3],d=e[a*3+1],b=e[a*3+2],m=e[n*3],u=e[n*3+1],p=e[n*3+2],g=e[s*3],f=e[s*3+1],l=e[s*3+2];return Math.abs(c-d)<Math.abs(r-h)?[new se(r,1-o),new se(h,1-b),new se(m,1-p),new se(g,1-l)]:[new se(c,1-o),new se(d,1-b),new se(u,1-p),new se(f,1-l)]}};function ab(i,e,t){if(t.shapes=[],Array.isArray(i))for(let a=0,n=i.length;a<n;a++){let s=i[a];t.shapes.push(s.uuid)}else t.shapes.push(i.uuid);return t.options=Object.assign({},e),e.extrudePath!==void 0&&(t.options.extrudePath=e.extrudePath.toJSON()),t}var Ss=class i extends yt{constructor(e=[new se(0,-.5),new se(.5,0),new se(0,.5)],t=12,a=0,n=Math.PI*2){super(),this.type="LatheGeometry",this.parameters={points:e,segments:t,phiStart:a,phiLength:n},t=Math.floor(t),n=tt(n,0,Math.PI*2);let s=[],r=[],c=[],o=[],h=[],d=1/t,b=new O,m=new se,u=new O,p=new O,g=new O,f=0,l=0;for(let y=0;y<=e.length-1;y++)switch(y){case 0:f=e[y+1].x-e[y].x,l=e[y+1].y-e[y].y,u.x=l*1,u.y=-f,u.z=l*0,g.copy(u),u.normalize(),o.push(u.x,u.y,u.z);break;case e.length-1:g.normalize(),o.push(g.x,g.y,g.z);break;default:f=e[y+1].x-e[y].x,l=e[y+1].y-e[y].y,u.x=l*1,u.y=-f,u.z=l*0,p.copy(u),u.x+=g.x,u.y+=g.y,u.z+=g.z,u.normalize(),o.push(u.x,u.y,u.z),g.copy(p)}for(let y=0;y<=t;y++){let _=a+y*d*n,x=Math.sin(_),M=Math.cos(_);for(let w=0;w<=e.length-1;w++){b.x=e[w].x*x,b.y=e[w].y,b.z=e[w].x*M,r.push(b.x,b.y,b.z),m.x=y/t,m.y=w/(e.length-1),c.push(m.x,m.y);let v=o[3*w+0]*x,S=o[3*w+1],E=o[3*w+0]*M;h.push(v,S,E)}}for(let y=0;y<t;y++)for(let _=0;_<e.length-1;_++){let x=_+y*e.length,M=x,w=x+e.length,v=x+e.length+1,S=x+1;s.push(M,w,S),s.push(v,S,w)}this.setIndex(s),this.setAttribute("position",new Ue(r,3)),this.setAttribute("uv",new Ue(c,2)),this.setAttribute("normal",new Ue(h,3))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.points,e.segments,e.phiStart,e.phiLength)}};var Aa=class i extends yt{constructor(e=1,t=1,a=1,n=1){super(),this.type="PlaneGeometry",this.parameters={width:e,height:t,widthSegments:a,heightSegments:n};let s=e/2,r=t/2,c=Math.floor(a),o=Math.floor(n),h=c+1,d=o+1,b=e/c,m=t/o,u=[],p=[],g=[],f=[];for(let l=0;l<d;l++){let y=l*m-r;for(let _=0;_<h;_++){let x=_*b-s;p.push(x,-y,0),g.push(0,0,1),f.push(_/c),f.push(1-l/o)}}for(let l=0;l<o;l++)for(let y=0;y<c;y++){let _=y+h*l,x=y+h*(l+1),M=y+1+h*(l+1),w=y+1+h*l;u.push(_,x,w),u.push(x,M,w)}this.setIndex(u),this.setAttribute("position",new Ue(p,3)),this.setAttribute("normal",new Ue(g,3)),this.setAttribute("uv",new Ue(f,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.width,e.height,e.widthSegments,e.heightSegments)}};var As=class i extends yt{constructor(e=1,t=32,a=16,n=0,s=Math.PI*2,r=0,c=Math.PI){super(),this.type="SphereGeometry",this.parameters={radius:e,widthSegments:t,heightSegments:a,phiStart:n,phiLength:s,thetaStart:r,thetaLength:c},t=Math.max(3,Math.floor(t)),a=Math.max(2,Math.floor(a));let o=Math.min(r+c,Math.PI),h=0,d=[],b=new O,m=new O,u=[],p=[],g=[],f=[];for(let l=0;l<=a;l++){let y=[],_=l/a,x=r+_*c,M=e*Math.cos(x),w=Math.sqrt(e*e-M*M),v=0;l===0&&r===0?v=.5/t:l===a&&o===Math.PI&&(v=-.5/t);for(let S=0;S<=t;S++){let E=S/t,R=n+E*s;b.x=-w*Math.cos(R),b.y=M,b.z=w*Math.sin(R),p.push(b.x,b.y,b.z),m.copy(b).normalize(),g.push(m.x,m.y,m.z),f.push(E+v,1-_),y.push(h++)}d.push(y)}for(let l=0;l<a;l++)for(let y=0;y<t;y++){let _=d[l][y+1],x=d[l][y],M=d[l+1][y],w=d[l+1][y+1];(l!==0||r>0)&&u.push(_,x,w),(l!==a-1||o<Math.PI)&&u.push(x,M,w)}this.setIndex(u),this.setAttribute("position",new Ue(p,3)),this.setAttribute("normal",new Ue(g,3)),this.setAttribute("uv",new Ue(f,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radius,e.widthSegments,e.heightSegments,e.phiStart,e.phiLength,e.thetaStart,e.thetaLength)}};var Za=class i extends yt{constructor(e=1,t=.4,a=12,n=48,s=Math.PI*2,r=0,c=Math.PI*2){super(),this.type="TorusGeometry",this.parameters={radius:e,tube:t,radialSegments:a,tubularSegments:n,arc:s,thetaStart:r,thetaLength:c},a=Math.floor(a),n=Math.floor(n);let o=[],h=[],d=[],b=[],m=new O,u=new O,p=new O;for(let g=0;g<=a;g++){let f=r+g/a*c;for(let l=0;l<=n;l++){let y=l/n*s;u.x=(e+t*Math.cos(f))*Math.cos(y),u.y=(e+t*Math.cos(f))*Math.sin(y),u.z=t*Math.sin(f),h.push(u.x,u.y,u.z),m.x=e*Math.cos(y),m.y=e*Math.sin(y),p.subVectors(u,m).normalize(),d.push(p.x,p.y,p.z),b.push(l/n),b.push(g/a)}}for(let g=1;g<=a;g++)for(let f=1;f<=n;f++){let l=(n+1)*g+f-1,y=(n+1)*(g-1)+f-1,_=(n+1)*(g-1)+f,x=(n+1)*g+f;o.push(l,y,x),o.push(y,_,x)}this.setIndex(o),this.setAttribute("position",new Ue(h,3)),this.setAttribute("normal",new Ue(d,3)),this.setAttribute("uv",new Ue(b,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radius,e.tube,e.radialSegments,e.tubularSegments,e.arc,e.thetaStart,e.thetaLength)}};function ai(i){let e={};for(let t in i){e[t]={};for(let a in i[t]){let n=i[t][a];if($l(n))n.isRenderTargetTexture?(We("UniformsUtils: Textures of render targets cannot be cloned via cloneUniforms() or mergeUniforms()."),e[t][a]=null):e[t][a]=n.clone();else if(Array.isArray(n))if($l(n[0])){let s=[];for(let r=0,c=n.length;r<c;r++)s[r]=n[r].clone();e[t][a]=s}else e[t][a]=n.slice();else e[t][a]=n}}return e}function ea(i){let e={};for(let t=0;t<i.length;t++){let a=ai(i[t]);for(let n in a)e[n]=a[n]}return e}function $l(i){return i&&(i.isColor||i.isMatrix3||i.isMatrix4||i.isVector2||i.isVector3||i.isVector4||i.isTexture||i.isQuaternion)}function nb(i){let e=[];for(let t=0;t<i.length;t++)e.push(i[t].clone());return e}function Gh(i){let e=i.getRenderTarget();return e===null?i.outputColorSpace:e.isXRRenderTarget===!0?e.texture.colorSpace:ct.workingColorSpace}var Gd={clone:ai,merge:ea},ib=`void main() {
	gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
}`,sb=`void main() {
	gl_FragColor = vec4( 1.0, 0.0, 0.0, 1.0 );
}`,Ft=class extends Tn{constructor(e){super(),this.isShaderMaterial=!0,this.type="ShaderMaterial",this.defines={},this.uniforms={},this.uniformsGroups=[],this.vertexShader=ib,this.fragmentShader=sb,this.linewidth=1,this.wireframe=!1,this.wireframeLinewidth=1,this.fog=!1,this.lights=!1,this.clipping=!1,this.forceSinglePass=!0,this.extensions={clipCullDistance:!1,multiDraw:!1},this.defaultAttributeValues={color:[1,1,1],uv:[0,0],uv1:[0,0]},this.index0AttributeName=void 0,this.uniformsNeedUpdate=!1,this.glslVersion=null,e!==void 0&&this.setValues(e)}copy(e){return super.copy(e),this.fragmentShader=e.fragmentShader,this.vertexShader=e.vertexShader,this.uniforms=ai(e.uniforms),this.uniformsGroups=nb(e.uniformsGroups),this.defines=Object.assign({},e.defines),this.linewidth=e.linewidth,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.fog=e.fog,this.lights=e.lights,this.clipping=e.clipping,this.extensions=Object.assign({},e.extensions),this.glslVersion=e.glslVersion,this.defaultAttributeValues=Object.assign({},e.defaultAttributeValues),this.index0AttributeName=e.index0AttributeName,this.uniformsNeedUpdate=e.uniformsNeedUpdate,this}toJSON(e){let t=super.toJSON(e);t.glslVersion=this.glslVersion,t.uniforms={};for(let n in this.uniforms){let r=this.uniforms[n].value;r&&r.isTexture?t.uniforms[n]={type:"t",value:r.toJSON(e).uuid}:r&&r.isColor?t.uniforms[n]={type:"c",value:r.getHex()}:r&&r.isVector2?t.uniforms[n]={type:"v2",value:r.toArray()}:r&&r.isVector3?t.uniforms[n]={type:"v3",value:r.toArray()}:r&&r.isVector4?t.uniforms[n]={type:"v4",value:r.toArray()}:r&&r.isMatrix3?t.uniforms[n]={type:"m3",value:r.toArray()}:r&&r.isMatrix4?t.uniforms[n]={type:"m4",value:r.toArray()}:t.uniforms[n]={value:r}}Object.keys(this.defines).length>0&&(t.defines=this.defines),t.vertexShader=this.vertexShader,t.fragmentShader=this.fragmentShader,t.lights=this.lights,t.clipping=this.clipping;let a={};for(let n in this.extensions)this.extensions[n]===!0&&(a[n]=!0);return Object.keys(a).length>0&&(t.extensions=a),t}fromJSON(e,t){if(super.fromJSON(e,t),e.uniforms!==void 0)for(let a in e.uniforms){let n=e.uniforms[a];switch(this.uniforms[a]={},n.type){case"t":this.uniforms[a].value=t[n.value]||null;break;case"c":this.uniforms[a].value=new Ke().setHex(n.value);break;case"v2":this.uniforms[a].value=new se().fromArray(n.value);break;case"v3":this.uniforms[a].value=new O().fromArray(n.value);break;case"v4":this.uniforms[a].value=new at().fromArray(n.value);break;case"m3":this.uniforms[a].value=new Ye().fromArray(n.value);break;case"m4":this.uniforms[a].value=new ht().fromArray(n.value);break;default:this.uniforms[a].value=n.value}}if(e.defines!==void 0&&(this.defines=e.defines),e.vertexShader!==void 0&&(this.vertexShader=e.vertexShader),e.fragmentShader!==void 0&&(this.fragmentShader=e.fragmentShader),e.glslVersion!==void 0&&(this.glslVersion=e.glslVersion),e.extensions!==void 0)for(let a in e.extensions)this.extensions[a]=e.extensions[a];return e.lights!==void 0&&(this.lights=e.lights),e.clipping!==void 0&&(this.clipping=e.clipping),this}},Xr=class extends Ft{constructor(e){super(e),this.isRawShaderMaterial=!0,this.type="RawShaderMaterial"}},Jr=class extends Tn{constructor(e){super(),this.isMeshStandardMaterial=!0,this.type="MeshStandardMaterial",this.defines={STANDARD:""},this.color=new Ke(16777215),this.roughness=1,this.metalness=0,this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.emissive=new Ke(0),this.emissiveIntensity=1,this.emissiveMap=null,this.bumpMap=null,this.bumpScale=1,this.normalMap=null,this.normalMapType=Yo,this.normalScale=new se(1,1),this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.roughnessMap=null,this.metalnessMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new Da,this.envMapIntensity=1,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.flatShading=!1,this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.defines={STANDARD:""},this.color.copy(e.color),this.roughness=e.roughness,this.metalness=e.metalness,this.map=e.map,this.lightMap=e.lightMap,this.lightMapIntensity=e.lightMapIntensity,this.aoMap=e.aoMap,this.aoMapIntensity=e.aoMapIntensity,this.emissive.copy(e.emissive),this.emissiveMap=e.emissiveMap,this.emissiveIntensity=e.emissiveIntensity,this.bumpMap=e.bumpMap,this.bumpScale=e.bumpScale,this.normalMap=e.normalMap,this.normalMapType=e.normalMapType,this.normalScale.copy(e.normalScale),this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this.roughnessMap=e.roughnessMap,this.metalnessMap=e.metalnessMap,this.alphaMap=e.alphaMap,this.envMap=e.envMap,this.envMapRotation.copy(e.envMapRotation),this.envMapIntensity=e.envMapIntensity,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.wireframeLinecap=e.wireframeLinecap,this.wireframeLinejoin=e.wireframeLinejoin,this.flatShading=e.flatShading,this.fog=e.fog,this}},pt=class extends Jr{constructor(e){super(),this.isMeshPhysicalMaterial=!0,this.defines={STANDARD:"",PHYSICAL:""},this.type="MeshPhysicalMaterial",this.anisotropyRotation=0,this.anisotropyMap=null,this.clearcoatMap=null,this.clearcoatRoughness=0,this.clearcoatRoughnessMap=null,this.clearcoatNormalScale=new se(1,1),this.clearcoatNormalMap=null,this.diffuseRoughnessMap=null,this.ior=1.5,this.iridescenceMap=null,this.iridescenceIOR=1.3,this.iridescenceThicknessMinimum=100,this.iridescenceThicknessMaximum=400,this.iridescenceThicknessMap=null,this.sheenColor=new Ke(0),this.sheenColorMap=null,this.sheenRoughness=1,this.sheenRoughnessMap=null,this.transmissionMap=null,this.thickness=0,this.thicknessMap=null,this.attenuationDistance=1/0,this.attenuationColor=new Ke(1,1,1),this.specularIntensity=1,this.specularIntensityMap=null,this.specularColor=new Ke(1,1,1),this.specularColorMap=null,this._anisotropy=0,this._clearcoat=0,this._diffuseRoughness=0,this._dispersion=0,this._iridescence=0,this._retroreflectivity=0,this._sheen=0,this._transmission=0,this.setValues(e)}get anisotropy(){return this._anisotropy}set anisotropy(e){this._anisotropy>0!=e>0&&this.version++,this._anisotropy=e}get clearcoat(){return this._clearcoat}set clearcoat(e){this._clearcoat>0!=e>0&&this.version++,this._clearcoat=e}get diffuseRoughness(){return this._diffuseRoughness}set diffuseRoughness(e){this._diffuseRoughness>0!=e>0&&this.version++,this._diffuseRoughness=e}get iridescence(){return this._iridescence}set iridescence(e){this._iridescence>0!=e>0&&this.version++,this._iridescence=e}get dispersion(){return this._dispersion}set dispersion(e){this._dispersion>0!=e>0&&this.version++,this._dispersion=e}get reflectivity(){return tt(2.5*(this.ior-1)/(this.ior+1),0,1)}set reflectivity(e){this.ior=(1+.4*e)/(1-.4*e)}get retroreflectivity(){return this._retroreflectivity}set retroreflectivity(e){this._retroreflectivity>0!=e>0&&this.version++,this._retroreflectivity=e}get sheen(){return this._sheen}set sheen(e){this._sheen>0!=e>0&&this.version++,this._sheen=e}get transmission(){return this._transmission}set transmission(e){this._transmission>0!=e>0&&this.version++,this._transmission=e}get iridescenceThicknessRange(){return wa('MeshPhysicalMaterial: The "iridescenceThicknessRange" property has been replaced by "iridescenceThicknessMinimum" and "iridescenceThicknessMaximum".'),[this.iridescenceThicknessMinimum,this.iridescenceThicknessMaximum]}set iridescenceThicknessRange(e){wa('MeshPhysicalMaterial: The "iridescenceThicknessRange" property has been replaced by "iridescenceThicknessMinimum" and "iridescenceThicknessMaximum".'),this.iridescenceThicknessMinimum=e[0],this.iridescenceThicknessMaximum=e[1]}copy(e){return super.copy(e),this.defines={STANDARD:"",PHYSICAL:""},this.anisotropy=e.anisotropy,this.anisotropyRotation=e.anisotropyRotation,this.anisotropyMap=e.anisotropyMap,this.clearcoat=e.clearcoat,this.clearcoatMap=e.clearcoatMap,this.clearcoatRoughness=e.clearcoatRoughness,this.clearcoatRoughnessMap=e.clearcoatRoughnessMap,this.clearcoatNormalMap=e.clearcoatNormalMap,this.clearcoatNormalScale.copy(e.clearcoatNormalScale),this.diffuseRoughness=e.diffuseRoughness,this.diffuseRoughnessMap=e.diffuseRoughnessMap,this.dispersion=e.dispersion,this.ior=e.ior,this.iridescence=e.iridescence,this.iridescenceMap=e.iridescenceMap,this.iridescenceIOR=e.iridescenceIOR,this.iridescenceThicknessMinimum=e.iridescenceThicknessMinimum,this.iridescenceThicknessMaximum=e.iridescenceThicknessMaximum,this.iridescenceThicknessMap=e.iridescenceThicknessMap,this.retroreflectivity=e.retroreflectivity,this.sheen=e.sheen,this.sheenColor.copy(e.sheenColor),this.sheenColorMap=e.sheenColorMap,this.sheenRoughness=e.sheenRoughness,this.sheenRoughnessMap=e.sheenRoughnessMap,this.transmission=e.transmission,this.transmissionMap=e.transmissionMap,this.thickness=e.thickness,this.thicknessMap=e.thicknessMap,this.attenuationDistance=e.attenuationDistance,this.attenuationColor.copy(e.attenuationColor),this.specularIntensity=e.specularIntensity,this.specularIntensityMap=e.specularIntensityMap,this.specularColor.copy(e.specularColor),this.specularColorMap=e.specularColorMap,this}};var Kr=class extends Tn{constructor(e){super(),this.isMeshDepthMaterial=!0,this.type="MeshDepthMaterial",this.depthPacking=Sd,this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.wireframe=!1,this.wireframeLinewidth=1,this.setValues(e)}copy(e){return super.copy(e),this.depthPacking=e.depthPacking,this.map=e.map,this.alphaMap=e.alphaMap,this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this}},Yr=class extends Tn{constructor(e){super(),this.isMeshDistanceMaterial=!0,this.type="MeshDistanceMaterial",this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.setValues(e)}copy(e){return super.copy(e),this.map=e.map,this.alphaMap=e.alphaMap,this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this}};function yi(i,e){return!i||i.constructor===e?i:typeof e.BYTES_PER_ELEMENT=="number"?new e(i):Array.prototype.slice.call(i)}function yr(i){return i!==void 0&&i.inTangents!==void 0&&i.outTangents!==void 0}var In=class{constructor(e,t,a,n){this.parameterPositions=e,this._cachedIndex=0,this.resultBuffer=n!==void 0?n:new t.constructor(a),this.sampleValues=t,this.valueSize=a,this.settings=null,this.DefaultSettings_={}}evaluate(e){let t=this.parameterPositions,a=this._cachedIndex,n=t[a],s=t[a-1];a:{e:{let r;t:{n:if(!(e<n)){for(let c=a+2;;){if(n===void 0){if(e<s)break n;return a=t.length,this._cachedIndex=a,this.copySampleValue_(a-1)}if(a===c)break;if(s=n,n=t[++a],e<n)break e}r=t.length;break t}if(!(e>=s)){let c=t[1];e<c&&(a=2,s=c);for(let o=a-2;;){if(s===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(a===o)break;if(n=s,s=t[--a-1],e>=s)break e}r=a,a=0;break t}break a}for(;a<r;){let c=a+r>>>1;e<t[c]?r=c:a=c+1}if(n=t[a],s=t[a-1],s===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(n===void 0)return a=t.length,this._cachedIndex=a,this.copySampleValue_(a-1)}this._cachedIndex=a,this.intervalChanged_(a,s,n)}return this.interpolate_(a,s,e,n)}getSettings_(){return this.settings||this.DefaultSettings_}copySampleValue_(e){let t=this.resultBuffer,a=this.sampleValues,n=this.valueSize,s=e*n;for(let r=0;r!==n;++r)t[r]=a[s+r];return t}interpolate_(){throw new Error("THREE.Interpolant: Call to abstract method.")}intervalChanged_(){}},Zr=class extends In{constructor(e,t,a,n){super(e,t,a,n),this._weightPrev=-0,this._offsetPrev=-0,this._weightNext=-0,this._offsetNext=-0,this.DefaultSettings_={endingStart:rh,endingEnd:rh}}intervalChanged_(e,t,a){let n=this.parameterPositions,s=e-2,r=e+1,c=n[s],o=n[r];if(c===void 0)switch(this.getSettings_().endingStart){case oh:s=e,c=2*t-a;break;case ch:s=n.length-2,c=t+n[s]-n[s+1];break;default:s=e,c=a}if(o===void 0)switch(this.getSettings_().endingEnd){case oh:r=e,o=2*a-t;break;case ch:r=1,o=a+n[1]-n[0];break;default:r=e-1,o=t}let h=(a-t)*.5,d=this.valueSize;this._weightPrev=h/(t-c),this._weightNext=h/(o-a),this._offsetPrev=s*d,this._offsetNext=r*d}interpolate_(e,t,a,n){let s=this.resultBuffer,r=this.sampleValues,c=this.valueSize,o=e*c,h=o-c,d=this._offsetPrev,b=this._offsetNext,m=this._weightPrev,u=this._weightNext,p=(a-t)/(n-t),g=p*p,f=g*p,l=-m*f+2*m*g-m*p,y=(1+m)*f+(-1.5-2*m)*g+(-.5+m)*p+1,_=(-1-u)*f+(1.5+u)*g+.5*p,x=u*f-u*g;for(let M=0;M!==c;++M)s[M]=l*r[d+M]+y*r[h+M]+_*r[o+M]+x*r[b+M];return s}},Qr=class extends In{constructor(e,t,a,n){super(e,t,a,n)}interpolate_(e,t,a,n){let s=this.resultBuffer,r=this.sampleValues,c=this.valueSize,o=e*c,h=o-c,d=(a-t)/(n-t),b=1-d;for(let m=0;m!==c;++m)s[m]=r[h+m]*b+r[o+m]*d;return s}},$r=class extends In{constructor(e,t,a,n){super(e,t,a,n)}interpolate_(e){return this.copySampleValue_(e-1)}},eo=class extends In{interpolate_(e,t,a,n){let s=this.resultBuffer,r=this.sampleValues,c=this.valueSize,o=e*c,h=o-c,d=this.inTangents,b=this.outTangents;if(!d||!b){let p=(a-t)/(n-t),g=1-p;for(let f=0;f!==c;++f)s[f]=r[h+f]*g+r[o+f]*p;return s}let m=c*2,u=e-1;for(let p=0;p!==c;++p){let g=r[h+p],f=r[o+p],l=u*m+p*2,y=b[l],_=b[l+1],x=e*m+p*2,M=d[x],w=d[x+1],v=ob(a,t,y,M,n);s[p]=Hd(v,g,_,w,f)}return s}};function Hd(i,e,t,a,n){let s=1-i;return s*s*s*e+3*s*s*i*t+3*s*i*i*a+i*i*i*n}function rb(i,e,t,a,n){let s=1-i;return 3*s*s*(t-e)+6*s*i*(a-t)+3*i*i*(n-a)}function ob(i,e,t,a,n){let s=(i-e)/(n-e);for(let r=0;r<8;r++){let c=Hd(s,e,t,a,n)-i;if(Math.abs(c)<1e-10)break;let o=rb(s,e,t,a,n);if(Math.abs(o)<1e-10)break;s=Math.max(0,Math.min(1,s-c/o))}return s}var ma=class{constructor(e,t,a,n){if(e===void 0)throw new Error("THREE.KeyframeTrack: track name is undefined");if(t===void 0||t.length===0)throw new Error("THREE.KeyframeTrack: no keyframes in track named "+e);this.name=e,this.times=yi(t,this.TimeBufferType),this.values=yi(a,this.ValueBufferType),this.setInterpolation(n||this.DefaultInterpolation)}static toJSON(e){let t=e.constructor,a;if(t.toJSON!==this.toJSON)a=t.toJSON(e);else{a={name:e.name,times:yi(e.times,Array),values:yi(e.values,Array)};let n=e.getInterpolation();n!==e.DefaultInterpolation&&(a.interpolation=n),yr(e.settings)&&(a.settings={inTangents:yi(e.settings.inTangents,Array),outTangents:yi(e.settings.outTangents,Array)})}return a.type=e.ValueTypeName,a}InterpolantFactoryMethodDiscrete(e){return new $r(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodLinear(e){return new Qr(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodSmooth(e){return new Zr(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodBezier(e){let t=new eo(this.times,this.values,this.getValueSize(),e);return this.settings&&(t.inTangents=this.settings.inTangents,t.outTangents=this.settings.outTangents),t}setInterpolation(e){let t;switch(e){case ss:t=this.InterpolantFactoryMethodDiscrete;break;case Nr:t=this.InterpolantFactoryMethodLinear;break;case Sr:t=this.InterpolantFactoryMethodSmooth;break;case sh:t=this.InterpolantFactoryMethodBezier;break}if(t===void 0){let a="unsupported interpolation for "+this.ValueTypeName+" keyframe track named "+this.name;if(this.createInterpolant===void 0)if(e!==this.DefaultInterpolation)this.setInterpolation(this.DefaultInterpolation);else throw new Error(a);return We("KeyframeTrack:",a),this}return this.createInterpolant=t,this}getInterpolation(){switch(this.createInterpolant){case this.InterpolantFactoryMethodDiscrete:return ss;case this.InterpolantFactoryMethodLinear:return Nr;case this.InterpolantFactoryMethodSmooth:return Sr;case this.InterpolantFactoryMethodBezier:return sh}}getValueSize(){return this.values.length/this.times.length}shift(e){if(e!==0){let t=this.times;for(let a=0,n=t.length;a!==n;++a)t[a]+=e;yr(this.settings)&&(ed(this.settings.inTangents,e),ed(this.settings.outTangents,e))}return this}scale(e){if(e!==1){let t=this.times;for(let a=0,n=t.length;a!==n;++a)t[a]*=e;yr(this.settings)&&(td(this.settings.inTangents,e),td(this.settings.outTangents,e))}return this}trim(e,t){let a=this.times,n=a.length,s=0,r=n-1;for(;s!==n&&a[s]<e;)++s;for(;r!==-1&&a[r]>t;)--r;if(++r,s!==0||r!==n){s>=r&&(r=Math.max(r,1),s=r-1);let c=this.getValueSize();this.times=a.slice(s,r),this.values=this.values.slice(s*c,r*c)}return this}validate(){let e=!0,t=this.getValueSize();t-Math.floor(t)!==0&&(He("KeyframeTrack: Invalid value size in track.",this),e=!1);let a=this.times,n=this.values,s=a.length;s===0&&(He("KeyframeTrack: Track is empty.",this),e=!1);let r=null;for(let c=0;c!==s;c++){let o=a[c];if(typeof o=="number"&&isNaN(o)){He("KeyframeTrack: Time is not a valid number.",this,c,o),e=!1;break}if(r!==null&&r>o){He("KeyframeTrack: Out of order keys.",this,c,o,r),e=!1;break}r=o}if(n!==void 0&&ou(n))for(let c=0,o=n.length;c!==o;++c){let h=n[c];if(isNaN(h)){He("KeyframeTrack: Value is not a valid number.",this,c,h),e=!1;break}}return e}optimize(){let e=this.times.slice(),t=this.values.slice(),a=this.getValueSize(),n=this.getInterpolation()===Sr,s=e.length-1,r=1;for(let c=1;c<s;++c){let o=!1,h=e[c],d=e[c+1];if(h!==d&&(c!==1||h!==e[0]))if(n)o=!0;else{let b=c*a,m=b-a,u=b+a;for(let p=0;p!==a;++p){let g=t[b+p];if(g!==t[m+p]||g!==t[u+p]){o=!0;break}}}if(o){if(c!==r){e[r]=e[c];let b=c*a,m=r*a;for(let u=0;u!==a;++u)t[m+u]=t[b+u]}++r}}if(s>0){e[r]=e[s];for(let c=s*a,o=r*a,h=0;h!==a;++h)t[o+h]=t[c+h];++r}return r!==e.length?(this.times=e.slice(0,r),this.values=t.slice(0,r*a)):(this.times=e,this.values=t),this}clone(){let e=this.times.slice(),t=this.values.slice(),a=this.constructor,n=new a(this.name,e,t);return n.createInterpolant=this.createInterpolant,yr(this.settings)&&(n.settings={inTangents:this.settings.inTangents.slice(),outTangents:this.settings.outTangents.slice()}),n}};function ed(i,e){for(let t=0,a=i.length;t!==a;t+=2)i[t]+=e}function td(i,e){for(let t=0,a=i.length;t!==a;t+=2)i[t]*=e}ma.prototype.ValueTypeName="";ma.prototype.TimeBufferType=Float32Array;ma.prototype.ValueBufferType=Float32Array;ma.prototype.DefaultInterpolation=Nr;var Cn=class extends ma{constructor(e,t,a){super(e,t,a)}};Cn.prototype.ValueTypeName="bool";Cn.prototype.ValueBufferType=Array;Cn.prototype.DefaultInterpolation=ss;Cn.prototype.InterpolantFactoryMethodLinear=void 0;Cn.prototype.InterpolantFactoryMethodSmooth=void 0;var to=class extends ma{constructor(e,t,a,n){super(e,t,a,n)}};to.prototype.ValueTypeName="color";var ao=class extends ma{constructor(e,t,a,n){super(e,t,a,n)}};ao.prototype.ValueTypeName="number";var no=class extends In{constructor(e,t,a,n){super(e,t,a,n)}interpolate_(e,t,a,n){let s=this.resultBuffer,r=this.sampleValues,c=this.valueSize,o=(a-t)/(n-t),h=e*c;for(let d=h+c;h!==d;h+=4)Wt.slerpFlat(s,0,r,h-c,r,h,o);return s}},Es=class extends ma{constructor(e,t,a,n){super(e,t,a,n)}InterpolantFactoryMethodLinear(e){return new no(this.times,this.values,this.getValueSize(),e)}};Es.prototype.ValueTypeName="quaternion";Es.prototype.InterpolantFactoryMethodSmooth=void 0;var kn=class extends ma{constructor(e,t,a){super(e,t,a)}};kn.prototype.ValueTypeName="string";kn.prototype.ValueBufferType=Array;kn.prototype.DefaultInterpolation=ss;kn.prototype.InterpolantFactoryMethodLinear=void 0;kn.prototype.InterpolantFactoryMethodSmooth=void 0;var io=class extends ma{constructor(e,t,a,n){super(e,t,a,n)}};io.prototype.ValueTypeName="vector";var so=class{constructor(e,t,a){let n=this,s=!1,r=0,c=0,o,h=[];this.onStart=void 0,this.onLoad=e,this.onProgress=t,this.onError=a,this._abortController=null,this.itemStart=function(d){c++,s===!1&&n.onStart!==void 0&&n.onStart(d,r,c),s=!0},this.itemEnd=function(d){r++,n.onProgress!==void 0&&n.onProgress(d,r,c),r===c&&(s=!1,n.onLoad!==void 0&&n.onLoad())},this.itemError=function(d){n.onError!==void 0&&n.onError(d)},this.resolveURL=function(d){return d=d.normalize("NFC"),o?o(d):d},this.setURLModifier=function(d){return o=d,this},this.addHandler=function(d,b){return h.push(d,b),this},this.removeHandler=function(d){let b=h.indexOf(d);return b!==-1&&h.splice(b,2),this},this.getHandler=function(d){for(let b=0,m=h.length;b<m;b+=2){let u=h[b],p=h[b+1];if(u.global&&(u.lastIndex=0),u.test(d))return p}return null},this.abort=function(){return this.abortController.abort(),this._abortController=null,this}}get abortController(){return this._abortController||(this._abortController=new AbortController),this._abortController}},Vd=new so,ro=class{constructor(e){this.manager=e!==void 0?e:Vd,this.crossOrigin="anonymous",this.withCredentials=!1,this.path="",this.resourcePath="",this.requestHeader={},this.priority="auto",this.cache="default",typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}load(){}loadAsync(e,t){let a=this;return new Promise(function(n,s){a.load(e,n,t,s)})}parse(){}setCrossOrigin(e){return this.crossOrigin=e,this}setWithCredentials(e){return this.withCredentials=e,this}setPath(e){return this.path=e,this}setResourcePath(e){return this.resourcePath=e,this}setRequestHeader(e){return this.requestHeader=e,this}setPriority(e){return this.priority=e,this}setCache(e){return this.cache=e,this}abort(){return this}};ro.DEFAULT_MATERIAL_NAME="__DEFAULT";var oo=class extends Ot{static registerNode(e){this.prototype._lightNode=e}constructor(e,t=1){super(),this.isLight=!0,this.type="Light",this.color=new Ke(e),this.intensity=t}copy(e,t){return super.copy(e,t),this.color.copy(e.color),this.intensity=e.intensity,this}toJSON(e){let t=super.toJSON(e);return t.object.color=this.color.getHex(),t.object.intensity=this.intensity,t}};var ih=new ht,ad=new O,nd=new O,co=class{constructor(e){this.camera=e,this.intensity=1,this.bias=0,this.biasNode=null,this.filterNode=null,this.shadowNode=null,this.normalBias=0,this.radius=1,this.blurSamples=8,this.mapSize=new se(512,512),this.mapType=ca,this.map=null,this.mapPass=null,this.matrix=new ht,this.autoUpdate=!0,this.needsUpdate=!1,this._frustum=new Rn,this._frameExtents=new se(1,1),this._viewportCount=1,this._viewports=[new at(0,0,1,1)]}getViewportCount(){return this._viewportCount}getCamera(){return this.camera}getFrustum(){return this._frustum}updateMatrices(e){let t=this.camera;ad.setFromMatrixPosition(e.matrixWorld),t.position.copy(ad),nd.setFromMatrixPosition(e.target.matrixWorld),t.lookAt(nd),t.updateMatrixWorld(),this._updateMatrix(t,this.matrix,this._frustum)}_updateMatrix(e,t,a,n){ih.multiplyMatrices(e.projectionMatrix,e.matrixWorldInverse),a.setFromProjectionMatrix(ih,e.coordinateSystem,e.reversedDepth);let s=this._frameExtents,r=n?n.z/s.x:1,c=n?n.w/s.y:1,o=n?n.x/s.x:0,h=n?n.y/s.y:0;e.coordinateSystem===Ei||e.reversedDepth?t.set(.5*r,0,0,.5*r+o,0,.5*c,0,.5*c+h,0,0,1,0,0,0,0,1):t.set(.5*r,0,0,.5*r+o,0,.5*c,0,.5*c+h,0,0,.5,.5,0,0,0,1),t.multiply(ih)}getViewport(e){return this._viewports[e]}getFrameExtents(){return this._frameExtents}dispose(){this.map&&this.map.dispose(),this.mapPass&&this.mapPass.dispose()}copy(e){return this.camera=e.camera.clone(),this.intensity=e.intensity,this.bias=e.bias,this.radius=e.radius,this.autoUpdate=e.autoUpdate,this.needsUpdate=e.needsUpdate,this.normalBias=e.normalBias,this.blurSamples=e.blurSamples,this.mapSize.copy(e.mapSize),this.mapType=e.mapType,this.biasNode=e.biasNode,this.filterNode=e.filterNode,this}clone(){return new this.constructor().copy(this)}toJSON(){let e={};return e.intensity=this.intensity,e.bias=this.bias,e.normalBias=this.normalBias,e.radius=this.radius,e.autoUpdate=this.autoUpdate,e.blurSamples=this.blurSamples,e.mapSize=this.mapSize.toArray(),e.mapType=this.mapType,e.camera=this.camera.toJSON(!1).object,delete e.camera.matrix,e}},Mr=new O,_r=new Wt,Ga=new O,Zn=class extends Ot{constructor(){super(),this.isCamera=!0,this.type="Camera",this.matrixWorldInverse=new ht,this.projectionMatrix=new ht,this.projectionMatrixInverse=new ht,this.coordinateSystem=_a,this._reversedDepth=!1}get reversedDepth(){return this._reversedDepth}copy(e,t){return super.copy(e,t),this.matrixWorldInverse.copy(e.matrixWorldInverse),this.projectionMatrix.copy(e.projectionMatrix),this.projectionMatrixInverse.copy(e.projectionMatrixInverse),this.coordinateSystem=e.coordinateSystem,this}getWorldDirection(e){return super.getWorldDirection(e).negate()}updateMatrixWorld(e){super.updateMatrixWorld(e),this.matrixWorld.decompose(Mr,_r,Ga),Ga.x===1&&Ga.y===1&&Ga.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(Mr,_r,Ga.set(1,1,1)).invert()}updateWorldMatrix(e,t,a=!1){let n=super.updateWorldMatrix(e,t,a);return this.matrixWorld.decompose(Mr,_r,Ga),Ga.x===1&&Ga.y===1&&Ga.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(Mr,_r,Ga.set(1,1,1)).invert(),n}clone(){return new this.constructor().copy(this)}},En=new O,id=new se,sd=new se,aa=class extends Zn{constructor(e=50,t=1,a=.1,n=2e3){super(),this.isPerspectiveCamera=!0,this.type="PerspectiveCamera",this.fov=e,this.zoom=1,this.near=a,this.far=n,this.focus=10,this.aspect=t,this.view=null,this.filmGauge=35,this.filmOffset=0,this.updateProjectionMatrix()}copy(e,t){return super.copy(e,t),this.fov=e.fov,this.zoom=e.zoom,this.near=e.near,this.far=e.far,this.focus=e.focus,this.aspect=e.aspect,this.view=e.view===null?null:Object.assign({},e.view),this.filmGauge=e.filmGauge,this.filmOffset=e.filmOffset,this}setFocalLength(e){let t=.5*this.getFilmHeight()/e;this.fov=Fr*2*Math.atan(t),this.updateProjectionMatrix()}getFocalLength(){let e=Math.tan(Pc*.5*this.fov);return .5*this.getFilmHeight()/e}getEffectiveFOV(){return Fr*2*Math.atan(Math.tan(Pc*.5*this.fov)/this.zoom)}getFilmWidth(){return this.filmGauge*Math.min(this.aspect,1)}getFilmHeight(){return this.filmGauge/Math.max(this.aspect,1)}getViewBounds(e,t,a){En.set(-1,-1,.5).applyMatrix4(this.projectionMatrixInverse),t.set(En.x,En.y).multiplyScalar(-e/En.z),En.set(1,1,.5).applyMatrix4(this.projectionMatrixInverse),a.set(En.x,En.y).multiplyScalar(-e/En.z)}getViewSize(e,t){return this.getViewBounds(e,id,sd),t.subVectors(sd,id)}setViewOffset(e,t,a,n,s,r){this.aspect=e/t,this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=e,this.view.fullHeight=t,this.view.offsetX=a,this.view.offsetY=n,this.view.width=s,this.view.height=r,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let e=this.near,t=e*Math.tan(Pc*.5*this.fov)/this.zoom,a=2*t,n=this.aspect*a,s=-.5*n,r=this.view;if(this.view!==null&&this.view.enabled){let o=r.fullWidth,h=r.fullHeight;s+=r.offsetX*n/o,t-=r.offsetY*a/h,n*=r.width/o,a*=r.height/h}let c=this.filmOffset;c!==0&&(s+=e*c/this.getFilmWidth()),this.projectionMatrix.makePerspective(s,s+n,t,t-a,e,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(e){let t=super.toJSON(e);return t.object.fov=this.fov,t.object.zoom=this.zoom,t.object.near=this.near,t.object.far=this.far,t.object.focus=this.focus,t.object.aspect=this.aspect,this.view!==null&&(t.object.view=Object.assign({},this.view)),t.object.filmGauge=this.filmGauge,t.object.filmOffset=this.filmOffset,t}};var Qn=class extends Zn{constructor(e=-1,t=1,a=1,n=-1,s=.1,r=2e3){super(),this.isOrthographicCamera=!0,this.type="OrthographicCamera",this.zoom=1,this.view=null,this.left=e,this.right=t,this.top=a,this.bottom=n,this.near=s,this.far=r,this.updateProjectionMatrix()}copy(e,t){return super.copy(e,t),this.left=e.left,this.right=e.right,this.top=e.top,this.bottom=e.bottom,this.near=e.near,this.far=e.far,this.zoom=e.zoom,this.view=e.view===null?null:Object.assign({},e.view),this}setViewOffset(e,t,a,n,s,r){this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=e,this.view.fullHeight=t,this.view.offsetX=a,this.view.offsetY=n,this.view.width=s,this.view.height=r,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let e=(this.right-this.left)/(2*this.zoom),t=(this.top-this.bottom)/(2*this.zoom),a=(this.right+this.left)/2,n=(this.top+this.bottom)/2,s=a-e,r=a+e,c=n+t,o=n-t;if(this.view!==null&&this.view.enabled){let h=(this.right-this.left)/this.view.fullWidth/this.zoom,d=(this.top-this.bottom)/this.view.fullHeight/this.zoom;s+=h*this.view.offsetX,r=s+h*this.view.width,c-=d*this.view.offsetY,o=c-d*this.view.height}this.projectionMatrix.makeOrthographic(s,r,c,o,this.near,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(e){let t=super.toJSON(e);return t.object.zoom=this.zoom,t.object.left=this.left,t.object.right=this.right,t.object.top=this.top,t.object.bottom=this.bottom,t.object.near=this.near,t.object.far=this.far,this.view!==null&&(t.object.view=Object.assign({},this.view)),t}},uh=class extends co{constructor(){super(new Qn(-5,5,5,-5,.5,500)),this.isDirectionalLightShadow=!0}},Ts=class extends oo{constructor(e,t){super(e,t),this.isDirectionalLight=!0,this.type="DirectionalLight",this.position.copy(Ot.DEFAULT_UP),this.updateMatrix(),this.target=new Ot,this.shadow=new uh}dispose(){super.dispose(),this.shadow.dispose()}copy(e,t){return super.copy(e,t),this.target=e.target.clone(),this.shadow=e.shadow.clone(),this}toJSON(e){let t=super.toJSON(e);return t.object.shadow=this.shadow.toJSON(),t.object.target=this.target.uuid,t}};var Ni=class extends yt{constructor(){super(),this.isInstancedBufferGeometry=!0,this.type="InstancedBufferGeometry",this.instanceCount=1/0}copy(e){return super.copy(e),this.instanceCount=e.instanceCount,this}toJSON(){let e=super.toJSON();return e.instanceCount=this.instanceCount,e.isInstancedBufferGeometry=!0,e}};var Mi=-90,_i=1,Fi=class extends Ot{constructor(e,t,a){super(),this.type="CubeCamera",this.renderTarget=a,this.coordinateSystem=null,this.activeMipmapLevel=0;let n=new aa(Mi,_i,e,t);n.layers=this.layers,this.add(n);let s=new aa(Mi,_i,e,t);s.layers=this.layers,this.add(s);let r=new aa(Mi,_i,e,t);r.layers=this.layers,this.add(r);let c=new aa(Mi,_i,e,t);c.layers=this.layers,this.add(c);let o=new aa(Mi,_i,e,t);o.layers=this.layers,this.add(o);let h=new aa(Mi,_i,e,t);h.layers=this.layers,this.add(h)}updateCoordinateSystem(){let e=this.coordinateSystem,t=this.children.concat(),[a,n,s,r,c,o]=t;for(let h of t)this.remove(h);if(e===_a)a.up.set(0,1,0),a.lookAt(1,0,0),n.up.set(0,1,0),n.lookAt(-1,0,0),s.up.set(0,0,-1),s.lookAt(0,1,0),r.up.set(0,0,1),r.lookAt(0,-1,0),c.up.set(0,1,0),c.lookAt(0,0,1),o.up.set(0,1,0),o.lookAt(0,0,-1);else if(e===Ei)a.up.set(0,-1,0),a.lookAt(-1,0,0),n.up.set(0,-1,0),n.lookAt(1,0,0),s.up.set(0,0,1),s.lookAt(0,1,0),r.up.set(0,0,-1),r.lookAt(0,-1,0),c.up.set(0,-1,0),c.lookAt(0,0,1),o.up.set(0,-1,0),o.lookAt(0,0,-1);else throw new Error("THREE.CubeCamera.updateCoordinateSystem(): Invalid coordinate system: "+e);for(let h of t)this.add(h),h.updateMatrixWorld()}update(e,t){this.parent===null&&this.updateMatrixWorld();let{renderTarget:a,activeMipmapLevel:n}=this;this.coordinateSystem!==e.coordinateSystem&&(this.coordinateSystem=e.coordinateSystem,this.updateCoordinateSystem());let[s,r,c,o,h,d]=this.children,b=e.getRenderTarget(),m=e.getActiveCubeFace(),u=e.getActiveMipmapLevel(),p=e.xr.enabled;e.xr.enabled=!1;let g=a.texture.mipmapsAutoUpdate;a.texture.mipmapsAutoUpdate=!1;let f=!1;e.isWebGLRenderer===!0?f=e.state.buffers.depth.getReversed():f=e.reversedDepthBuffer,e.setRenderTarget(a,0,n),f&&e.autoClear===!1&&e.clearDepth(),e.render(t,s),e.setRenderTarget(a,1,n),f&&e.autoClear===!1&&e.clearDepth(),e.render(t,r),e.setRenderTarget(a,2,n),f&&e.autoClear===!1&&e.clearDepth(),e.render(t,c),e.setRenderTarget(a,3,n),f&&e.autoClear===!1&&e.clearDepth(),e.render(t,o),e.setRenderTarget(a,4,n),f&&e.autoClear===!1&&e.clearDepth(),e.render(t,h),a.texture.mipmapsAutoUpdate=g,e.setRenderTarget(a,5,n),f&&e.autoClear===!1&&e.clearDepth(),e.render(t,d),e.setRenderTarget(b,m,u),e.xr.enabled=p,a.texture.needsPMREMUpdate=!0}},ho=class extends aa{constructor(e=[]){super(),this.isArrayCamera=!0,this.isMultiViewCamera=!1,this.cameras=e,this.perCameraFrustumCulled=!1}};var Hh="\\[\\]\\.:\\/",cb=new RegExp("["+Hh+"]","g"),Vh="[^"+Hh+"]",hb="[^"+Hh.replace("\\.","")+"]",lb=/((?:WC+[\/:])*)/.source.replace("WC",Vh),db=/(WCOD+)?/.source.replace("WCOD",hb),fb=/(?:\.(WC+)(?:\[(.+)\])?)?/.source.replace("WC",Vh),ub=/\.(WC+)(?:\[(.+)\])?/.source.replace("WC",Vh),bb=new RegExp("^"+lb+db+fb+ub+"$"),pb=["material","materials","bones","map"],wr=["__proto__","constructor","prototype"],bh=class{constructor(e,t,a){let n=a||wt.parseTrackName(t);this._targetGroup=e,this._bindings=e.subscribe_(t,n)}getValue(e,t){this.bind();let a=this._targetGroup.nCachedObjects_,n=this._bindings[a];n!==void 0&&n.getValue(e,t)}setValue(e,t){let a=this._bindings;for(let n=this._targetGroup.nCachedObjects_,s=a.length;n!==s;++n)a[n].setValue(e,t)}bind(){let e=this._bindings;for(let t=this._targetGroup.nCachedObjects_,a=e.length;t!==a;++t)e[t].bind()}unbind(){let e=this._bindings;for(let t=this._targetGroup.nCachedObjects_,a=e.length;t!==a;++t)e[t].unbind()}},wt=class i{constructor(e,t,a){this.path=t,this.parsedPath=a||i.parseTrackName(t),this.node=i.findNode(e,this.parsedPath.nodeName),this.rootNode=e,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}static create(e,t,a){return e&&e.isAnimationObjectGroup?new i.Composite(e,t,a):new i(e,t,a)}static sanitizeNodeName(e){return e.replace(/\s/g,"_").replace(cb,"")}static parseTrackName(e){let t=bb.exec(e);if(t===null)throw new Error("THREE.PropertyBinding: Cannot parse trackName: "+e);let a={nodeName:t[2],objectName:t[3],objectIndex:t[4],propertyName:t[5],propertyIndex:t[6]},n=a.nodeName&&a.nodeName.lastIndexOf(".");if(n!==void 0&&n!==-1){let s=a.nodeName.substring(n+1);pb.indexOf(s)!==-1&&(a.nodeName=a.nodeName.substring(0,n),a.objectName=s)}if(a.propertyName===null||a.propertyName.length===0)throw new Error("THREE.PropertyBinding: can not parse propertyName from trackName: "+e);return a}static findNode(e,t){if(t===void 0||t===""||t==="."||t===-1||t===e.name||t===e.uuid)return e;if(e.skeleton){let a=e.skeleton.getBoneByName(t);if(a!==void 0)return a}if(e.children){let a=function(s){for(let r=0;r<s.length;r++){let c=s[r];if(c.name===t||c.uuid===t)return c;let o=a(c.children);if(o)return o}return null},n=a(e.children);if(n)return n}return null}_getValue_unavailable(){}_setValue_unavailable(){}_getValue_direct(e,t){e[t]=this.targetObject[this.propertyName]}_getValue_array(e,t){let a=this.resolvedProperty;for(let n=0,s=a.length;n!==s;++n)e[t++]=a[n]}_getValue_arrayElement(e,t){e[t]=this.resolvedProperty[this.propertyIndex]}_getValue_toArray(e,t){this.resolvedProperty.toArray(e,t)}_setValue_direct(e,t){this.targetObject[this.propertyName]=e[t]}_setValue_direct_setNeedsUpdate(e,t){this.targetObject[this.propertyName]=e[t],this.targetObject.needsUpdate=!0}_setValue_direct_setMatrixWorldNeedsUpdate(e,t){this.targetObject[this.propertyName]=e[t],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_array(e,t){let a=this.resolvedProperty;for(let n=0,s=a.length;n!==s;++n)a[n]=e[t++]}_setValue_array_setNeedsUpdate(e,t){let a=this.resolvedProperty;for(let n=0,s=a.length;n!==s;++n)a[n]=e[t++];this.targetObject.needsUpdate=!0}_setValue_array_setMatrixWorldNeedsUpdate(e,t){let a=this.resolvedProperty;for(let n=0,s=a.length;n!==s;++n)a[n]=e[t++];this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_arrayElement(e,t){this.resolvedProperty[this.propertyIndex]=e[t]}_setValue_arrayElement_setNeedsUpdate(e,t){this.resolvedProperty[this.propertyIndex]=e[t],this.targetObject.needsUpdate=!0}_setValue_arrayElement_setMatrixWorldNeedsUpdate(e,t){this.resolvedProperty[this.propertyIndex]=e[t],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_fromArray(e,t){this.resolvedProperty.fromArray(e,t)}_setValue_fromArray_setNeedsUpdate(e,t){this.resolvedProperty.fromArray(e,t),this.targetObject.needsUpdate=!0}_setValue_fromArray_setMatrixWorldNeedsUpdate(e,t){this.resolvedProperty.fromArray(e,t),this.targetObject.matrixWorldNeedsUpdate=!0}_getValue_unbound(e,t){this.bind(),this.getValue(e,t)}_setValue_unbound(e,t){this.bind(),this.setValue(e,t)}bind(){let e=this.node,t=this.parsedPath,a=t.objectName,n=t.propertyName,s=t.propertyIndex;if(e||(e=i.findNode(this.rootNode,t.nodeName),this.node=e),this.getValue=this._getValue_unavailable,this.setValue=this._setValue_unavailable,!e){We("PropertyBinding: No target node found for track: "+this.path+".");return}if(wr.includes(a)||wr.includes(t.objectIndex)||wr.includes(n)||wr.includes(s)){He("PropertyBinding: Can not bind to unsafe property for track: "+this.path+".");return}if(a){let h=t.objectIndex;switch(a){case"materials":if(!e.material){He("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!e.material.materials){He("PropertyBinding: Can not bind to material.materials as node.material does not have a materials array.",this);return}e=e.material.materials;break;case"bones":if(!e.skeleton){He("PropertyBinding: Can not bind to bones as node does not have a skeleton.",this);return}e=e.skeleton.bones;for(let d=0;d<e.length;d++)if(e[d].name===h){h=d;break}break;case"map":if("map"in e){e=e.map;break}if(!e.material){He("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!e.material.map){He("PropertyBinding: Can not bind to material.map as node.material does not have a map.",this);return}e=e.material.map;break;default:if(e[a]===void 0){He("PropertyBinding: Can not bind to objectName of node undefined.",this);return}e=e[a]}if(h!==void 0){if(e[h]===void 0){He("PropertyBinding: Trying to bind to objectIndex of objectName, but is undefined.",this,e);return}e=e[h]}}let r=e[n];if(r===void 0){let h=t.nodeName;He("PropertyBinding: Trying to update property for track: "+h+"."+n+" but it wasn't found.",e);return}let c=this.Versioning.None;this.targetObject=e,e.isMaterial===!0?c=this.Versioning.NeedsUpdate:e.isObject3D===!0&&(c=this.Versioning.MatrixWorldNeedsUpdate);let o=this.BindingType.Direct;if(s!==void 0){if(n==="morphTargetInfluences"){if(!e.geometry){He("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.",this);return}if(!e.geometry.morphAttributes){He("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.morphAttributes.",this);return}e.morphTargetDictionary[s]!==void 0&&(s=e.morphTargetDictionary[s])}if(r[s]===void 0){He("PropertyBinding: Trying to update property index for track: "+this.path+" but it wasn't found.",e);return}o=this.BindingType.ArrayElement,this.resolvedProperty=r,this.propertyIndex=s}else r.fromArray!==void 0&&r.toArray!==void 0?(o=this.BindingType.HasFromToArray,this.resolvedProperty=r):Array.isArray(r)?(o=this.BindingType.EntireArray,this.resolvedProperty=r):this.propertyName=n;this.getValue=this.GetterByBindingType[o],this.setValue=this.SetterByBindingTypeAndVersioning[o][c]}unbind(){this.node=null,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}};wt.Composite=bh;wt.prototype.BindingType={Direct:0,EntireArray:1,ArrayElement:2,HasFromToArray:3};wt.prototype.Versioning={None:0,NeedsUpdate:1,MatrixWorldNeedsUpdate:2};wt.prototype.GetterByBindingType=[wt.prototype._getValue_direct,wt.prototype._getValue_array,wt.prototype._getValue_arrayElement,wt.prototype._getValue_toArray];wt.prototype.SetterByBindingTypeAndVersioning=[[wt.prototype._setValue_direct,wt.prototype._setValue_direct_setNeedsUpdate,wt.prototype._setValue_direct_setMatrixWorldNeedsUpdate],[wt.prototype._setValue_array,wt.prototype._setValue_array_setNeedsUpdate,wt.prototype._setValue_array_setMatrixWorldNeedsUpdate],[wt.prototype._setValue_arrayElement,wt.prototype._setValue_arrayElement_setNeedsUpdate,wt.prototype._setValue_arrayElement_setMatrixWorldNeedsUpdate],[wt.prototype._setValue_fromArray,wt.prototype._setValue_fromArray_setNeedsUpdate,wt.prototype._setValue_fromArray_setMatrixWorldNeedsUpdate]];var Gx=new Float32Array(1);var ph=class{static{this.prototype.isMatrix2=!0}constructor(e,t,a,n){this.elements=[1,0,0,1],e!==void 0&&this.set(e,t,a,n)}identity(){return this.set(1,0,0,1),this}fromArray(e,t=0){for(let a=0;a<4;a++)this.elements[a]=e[a+t];return this}set(e,t,a,n){let s=this.elements;return s[0]=e,s[2]=t,s[1]=a,s[3]=n,this}};function Wh(i,e,t,a){let n=mb(a);switch(t){case Dh:return i*e;case mo:return i*e/n.components*n.byteLength;case go:return i*e/n.components*n.byteLength;case Fn:return i*e*2/n.components*n.byteLength;case xo:return i*e*2/n.components*n.byteLength;case Lh:return i*e*3/n.components*n.byteLength;case la:return i*e*4/n.components*n.byteLength;case vo:return i*e*4/n.components*n.byteLength;case Ps:case Ns:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*8;case Fs:case Ds:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*16;case Mo:case wo:return Math.max(i,16)*Math.max(e,8)/4;case yo:case _o:return Math.max(i,8)*Math.max(e,8)/2;case So:case Ao:case To:case Ro:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*8;case Eo:case Ls:case Io:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*16;case Co:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*16;case ko:return Math.floor((i+4)/5)*Math.floor((e+3)/4)*16;case Po:return Math.floor((i+4)/5)*Math.floor((e+4)/5)*16;case No:return Math.floor((i+5)/6)*Math.floor((e+4)/5)*16;case Fo:return Math.floor((i+5)/6)*Math.floor((e+5)/6)*16;case Do:return Math.floor((i+7)/8)*Math.floor((e+4)/5)*16;case Lo:return Math.floor((i+7)/8)*Math.floor((e+5)/6)*16;case zo:return Math.floor((i+7)/8)*Math.floor((e+7)/8)*16;case Uo:return Math.floor((i+9)/10)*Math.floor((e+4)/5)*16;case Oo:return Math.floor((i+9)/10)*Math.floor((e+5)/6)*16;case Bo:return Math.floor((i+9)/10)*Math.floor((e+7)/8)*16;case jo:return Math.floor((i+9)/10)*Math.floor((e+9)/10)*16;case Go:return Math.floor((i+11)/12)*Math.floor((e+9)/10)*16;case Ho:return Math.floor((i+11)/12)*Math.floor((e+11)/12)*16;case Vo:case Wo:case qo:return Math.ceil(i/4)*Math.ceil(e/4)*16;case Xo:case Jo:return Math.ceil(i/4)*Math.ceil(e/4)*8;case zs:case Ko:return Math.ceil(i/4)*Math.ceil(e/4)*16}throw new Error(`Unable to determine texture byte length for ${t} format.`)}function mb(i){switch(i){case ca:case kh:return{byteLength:1,components:1};case Ui:case Ph:case ha:return{byteLength:2,components:1};case bo:case po:return{byteLength:2,components:4};case xa:case uo:case va:return{byteLength:4,components:1};case Nh:case Fh:return{byteLength:4,components:3}}throw new Error(`THREE.TextureUtils: Unknown texture type ${i}.`)}typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("register",{detail:{revision:"188"}}));typeof window<"u"&&(window.__THREE__?We("WARNING: Multiple instances of Three.js being imported."):window.__THREE__="188");function uf(){let i=null,e=!1,t=null,a=null;function n(s,r){a=i.requestAnimationFrame(n),t(s,r)}return{start:function(){e!==!0&&t!==null&&i!==null&&(a=i.requestAnimationFrame(n),e=!0)},stop:function(){i!==null&&i.cancelAnimationFrame(a),e=!1},setAnimationLoop:function(s){t=s},setContext:function(s){i=s}}}function xb(i){let e=new WeakMap;function t(o,h){let d=o.array,b=o.usage,m=d.byteLength,u=i.createBuffer();i.bindBuffer(h,u),i.bufferData(h,d,b),o.onUploadCallback();let p;if(d instanceof Float32Array)p=i.FLOAT;else if(typeof Float16Array<"u"&&d instanceof Float16Array)p=i.HALF_FLOAT;else if(d instanceof Uint16Array)p=i.UNSIGNED_SHORT;else if(d instanceof Int16Array)p=i.SHORT;else if(d instanceof Uint32Array)p=i.UNSIGNED_INT;else if(d instanceof Int32Array)p=i.INT;else if(d instanceof Int8Array)p=i.BYTE;else if(d instanceof Uint8Array)p=i.UNSIGNED_BYTE;else if(d instanceof Uint8ClampedArray)p=i.UNSIGNED_BYTE;else throw new Error("THREE.WebGLAttributes: Unsupported buffer data format: "+d);return{buffer:u,type:p,bytesPerElement:d.BYTES_PER_ELEMENT,version:o.version,size:m}}function a(o,h,d){let b=h.array,m=h.updateRanges;if(i.bindBuffer(d,o),m.length===0)i.bufferSubData(d,0,b);else{m.sort(n);let u=0;for(let p=1;p<m.length;p++){let g=m[u],f=m[p];f.start<=g.start+g.count+1?g.count=Math.max(g.count,f.start+f.count-g.start):(++u,m[u]=f)}m.length=u+1;for(let p=0,g=m.length;p<g;p++){let f=m[p];i.bufferSubData(d,f.start*b.BYTES_PER_ELEMENT,b,f.start,f.count)}h.clearUpdateRanges()}h.onUploadCallback()}function n(o,h){return o.start-h.start}function s(o){return o.isInterleavedBufferAttribute&&(o=o.data),e.get(o)}function r(o){o.isInterleavedBufferAttribute&&(o=o.data);let h=e.get(o);h&&(i.deleteBuffer(h.buffer),e.delete(o))}function c(o,h){if(o.isInterleavedBufferAttribute&&(o=o.data),o.isGLBufferAttribute){let b=e.get(o);(!b||b.version<o.version)&&e.set(o,{buffer:o.buffer,type:o.type,bytesPerElement:o.elementSize,version:o.version});return}let d=e.get(o);if(d===void 0)e.set(o,t(o,h));else if(d.version<o.version){if(d.size!==o.array.byteLength)throw new Error("THREE.WebGLAttributes: The size of the buffer attribute's array buffer does not match the original size. Resizing buffer attributes is not supported.");a(d.buffer,o,h),d.version=o.version}}return{get:s,remove:r,update:c}}var vb=`#ifdef USE_ALPHAHASH
	if ( diffuseColor.a < getAlphaHashThreshold( vPosition ) ) discard;
#endif`,yb=`#ifdef USE_ALPHAHASH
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
#endif`,Mb=`#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, vAlphaMapUv ).g;
#endif`,_b=`#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,wb=`#ifdef USE_ALPHATEST
	#ifdef ALPHA_TO_COVERAGE
	diffuseColor.a = smoothstep( alphaTest, alphaTest + fwidth( diffuseColor.a ), diffuseColor.a );
	if ( diffuseColor.a == 0.0 ) discard;
	#else
	if ( diffuseColor.a < alphaTest ) discard;
	#endif
#endif`,Sb=`#ifdef USE_ALPHATEST
	uniform float alphaTest;
#endif`,Ab=`#ifdef USE_AOMAP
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
#endif`,Eb=`#ifdef USE_AOMAP
	uniform sampler2D aoMap;
	uniform float aoMapIntensity;
#endif`,Tb=`#ifdef USE_BATCHING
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
#endif`,Rb=`#ifdef USE_BATCHING
	mat4 batchingMatrix = getBatchingMatrix( getIndirectIndex( gl_DrawID ) );
#endif`,Ib=`vec3 transformed = vec3( position );
#ifdef USE_ALPHAHASH
	vPosition = vec3( position );
#endif`,Cb=`vec3 objectNormal = vec3( normal );
#ifdef USE_TANGENT
	vec3 objectTangent = vec3( tangent.xyz );
#endif`,kb=`float G_BlinnPhong_Implicit( ) {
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
} // validated`,Pb=`#ifdef USE_IRIDESCENCE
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
#endif`,Nb=`#ifdef USE_BUMPMAP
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
#endif`,Fb=`#if NUM_CLIPPING_PLANES > 0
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
#endif`,Db=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
	uniform vec4 clippingPlanes[ NUM_CLIPPING_PLANES ];
#endif`,Lb=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
#endif`,zb=`#if NUM_CLIPPING_PLANES > 0
	vClipPosition = - mvPosition.xyz;
#endif`,Ub=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )
	diffuseColor *= vColor;
#endif`,Ob=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#endif`,Bb=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	varying vec4 vColor;
#endif`,jb=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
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
#endif`,Gb=`#define PI 3.141592653589793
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
} // validated`,Hb=`vec3 transformedNormal = objectNormal;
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
#endif`,Vb=`#ifdef USE_DISPLACEMENTMAP
	uniform sampler2D displacementMap;
	uniform float displacementScale;
	uniform float displacementBias;
#endif`,Wb=`#ifdef USE_DISPLACEMENTMAP
	transformed += normalize( objectNormal ) * ( texture2D( displacementMap, vDisplacementMapUv ).x * displacementScale + displacementBias );
#endif`,qb=`#ifdef USE_EMISSIVEMAP
	vec4 emissiveColor = texture2D( emissiveMap, vEmissiveMapUv );
	#ifdef DECODE_VIDEO_TEXTURE_EMISSIVE
		emissiveColor = sRGBTransferEOTF( emissiveColor );
	#endif
	totalEmissiveRadiance *= emissiveColor.rgb;
#endif`,Xb=`#ifdef USE_EMISSIVEMAP
	uniform sampler2D emissiveMap;
#endif`,Jb="gl_FragColor = linearToOutputTexel( gl_FragColor );",Kb=`vec4 LinearTransferOETF( in vec4 value ) {
	return value;
}
vec4 sRGBTransferEOTF( in vec4 value ) {
	return vec4( mix( pow( value.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), value.rgb * 0.0773993808, vec3( lessThanEqual( value.rgb, vec3( 0.04045 ) ) ) ), value.a );
}
vec4 sRGBTransferOETF( in vec4 value ) {
	return vec4( mix( pow( value.rgb, vec3( 0.41666 ) ) * 1.055 - vec3( 0.055 ), value.rgb * 12.92, vec3( lessThanEqual( value.rgb, vec3( 0.0031308 ) ) ) ), value.a );
}`,Yb=`#ifdef USE_ENVMAP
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
#endif`,Zb=`#ifdef USE_ENVMAP
	uniform float envMapIntensity;
	uniform mat3 envMapRotation;
	uniform samplerCube envMap;
	#ifdef ENVMAP_TYPE_PMREM
		float roughnessToMip( const in float roughness ) {
			float r = clamp( roughness, 0.0, 1.0 );
			return ENVMAP_MAX_LOD * r * ( 2.0 - r );
		}
	#endif
#endif`,Qb=`#ifdef USE_ENVMAP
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
#endif`,$b=`#ifdef USE_ENVMAP
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		
		varying vec3 vWorldPosition;
	#else
		varying vec3 vReflect;
		uniform float refractionRatio;
	#endif
#endif`,ep=`#ifdef USE_ENVMAP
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
#endif`,tp=`#ifdef USE_FOG
	vFogDepth = - mvPosition.z;
#endif`,ap=`#ifdef USE_FOG
	varying float vFogDepth;
#endif`,np=`#ifdef USE_FOG
	#ifdef FOG_EXP2
		float fogFactor = 1.0 - exp( - fogDensity * fogDensity * vFogDepth * vFogDepth );
	#else
		float fogFactor = smoothstep( fogNear, fogFar, vFogDepth );
	#endif
	gl_FragColor.rgb = mix( gl_FragColor.rgb, fogColor, fogFactor );
#endif`,ip=`#ifdef USE_FOG
	uniform vec3 fogColor;
	varying float vFogDepth;
	#ifdef FOG_EXP2
		uniform float fogDensity;
	#else
		uniform float fogNear;
		uniform float fogFar;
	#endif
#endif`,sp=`#ifdef USE_GRADIENTMAP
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
}`,rp=`#ifdef USE_LIGHTMAP
	uniform sampler2D lightMap;
	uniform float lightMapIntensity;
#endif`,op=`LambertMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularStrength = specularStrength;`,cp=`varying vec3 vViewPosition;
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
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Lambert`,hp=`uniform bool receiveShadow;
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
#include <lightprobes_pars_fragment>`,lp=`#ifdef USE_ANISOTROPY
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
#endif`,dp=`ToonMaterial material;
material.diffuseColor = diffuseColor.rgb;`,fp=`varying vec3 vViewPosition;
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
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Toon`,up=`BlinnPhongMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularColor = specular;
material.specularShininess = shininess;
material.specularStrength = specularStrength;`,bp=`varying vec3 vViewPosition;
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
#define RE_IndirectDiffuse		RE_IndirectDiffuse_BlinnPhong`,pp=`PhysicalMaterial material;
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
#endif`,mp=`uniform sampler2D dfgLUT;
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
}`,gp=`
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
#endif`,xp=`#if defined( RE_IndirectDiffuse )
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
#endif`,vp=`#if defined( RE_IndirectDiffuse )
	RE_IndirectDiffuse( irradiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif
#if defined( RE_IndirectSpecular )
	RE_IndirectSpecular( radiance, clearcoatRadiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif`,yp=`#if NUM_LIGHT_PROBE_GRIDS > 0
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
#endif`,Mp=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	gl_FragDepth = vIsPerspective == 0.0 ? gl_FragCoord.z : log2( vFragDepth ) * logDepthBufFC * 0.5;
#endif`,_p=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	uniform float logDepthBufFC;
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,wp=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,Sp=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	vFragDepth = 1.0 + gl_Position.w;
	vIsPerspective = float( isPerspectiveMatrix( projectionMatrix ) );
#endif`,Ap=`#ifdef USE_MAP
	vec4 sampledDiffuseColor = texture2D( map, vMapUv );
	#ifdef DECODE_VIDEO_TEXTURE
		sampledDiffuseColor = sRGBTransferEOTF( sampledDiffuseColor );
	#endif
	diffuseColor *= sampledDiffuseColor;
#endif`,Ep=`#ifdef USE_MAP
	uniform sampler2D map;
#endif`,Tp=`#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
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
#endif`,Rp=`#if defined( USE_POINTS_UV )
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
#endif`,Ip=`float metalnessFactor = metalness;
#ifdef USE_METALNESSMAP
	vec4 texelMetalness = texture2D( metalnessMap, vMetalnessMapUv );
	metalnessFactor *= texelMetalness.b;
#endif`,Cp=`#ifdef USE_METALNESSMAP
	uniform sampler2D metalnessMap;
#endif`,kp=`#ifdef USE_INSTANCING_MORPH
	float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	float morphTargetBaseInfluence = texelFetch( morphTexture, ivec2( 0, gl_InstanceID ), 0 ).r;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		morphTargetInfluences[i] =  texelFetch( morphTexture, ivec2( i + 1, gl_InstanceID ), 0 ).r;
	}
#endif`,Pp=`#if defined( USE_MORPHCOLORS )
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
#endif`,Np=`#ifdef USE_MORPHNORMALS
	objectNormal *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) objectNormal += getMorph( gl_VertexID, i, 1 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,Fp=`#ifdef USE_MORPHTARGETS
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
#endif`,Dp=`#ifdef USE_MORPHTARGETS
	transformed *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) transformed += getMorph( gl_VertexID, i, 0 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,Lp=`float faceDirection = gl_FrontFacing ? 1.0 : - 1.0;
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
vec3 nonPerturbedNormal = normal;`,zp=`#ifdef USE_NORMALMAP_OBJECTSPACE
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
#endif`,Up=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,Op=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,Bp=`#ifndef FLAT_SHADED
	vNormal = normalize( transformedNormal );
	#ifdef USE_TANGENT
		vTangent = normalize( transformedTangent );
		vBitangent = normalize( cross( vNormal, vTangent ) * tangent.w );
		#ifdef FLIP_SIDED
			vBitangent = - vBitangent;
		#endif
	#endif
#endif`,jp=`#ifdef USE_NORMALMAP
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
#endif`,Gp=`#ifdef USE_CLEARCOAT
	vec3 clearcoatNormal = nonPerturbedNormal;
#endif`,Hp=`#ifdef USE_CLEARCOAT_NORMALMAP
	vec3 clearcoatMapN = texture2D( clearcoatNormalMap, vClearcoatNormalMapUv ).xyz * 2.0 - 1.0;
	clearcoatMapN.xy *= clearcoatNormalScale;
	clearcoatNormal = normalize( tbn2 * clearcoatMapN );
#endif`,Vp=`#ifdef USE_CLEARCOATMAP
	uniform sampler2D clearcoatMap;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform sampler2D clearcoatNormalMap;
	uniform vec2 clearcoatNormalScale;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform sampler2D clearcoatRoughnessMap;
#endif`,Wp=`#ifdef USE_IRIDESCENCEMAP
	uniform sampler2D iridescenceMap;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform sampler2D iridescenceThicknessMap;
#endif`,qp=`#ifdef OPAQUE
diffuseColor.a = 1.0;
#endif
#ifdef USE_TRANSMISSION
diffuseColor.a *= material.transmissionAlpha;
#endif
gl_FragColor = vec4( outgoingLight, diffuseColor.a );`,Xp=`vec3 packNormalToRGB( const in vec3 normal ) {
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
}`,Jp=`#ifdef PREMULTIPLIED_ALPHA
	gl_FragColor.rgb *= gl_FragColor.a;
#endif`,Kp=`vec4 mvPosition = vec4( transformed, 1.0 );
#ifdef USE_BATCHING
	mvPosition = batchingMatrix * mvPosition;
#endif
#ifdef USE_INSTANCING
	mvPosition = instanceMatrix * mvPosition;
#endif
mvPosition = modelViewMatrix * mvPosition;
gl_Position = projectionMatrix * mvPosition;`,Yp=`#ifdef DITHERING
	gl_FragColor.rgb = dithering( gl_FragColor.rgb );
#endif`,Zp=`#ifdef DITHERING
	vec3 dithering( vec3 color ) {
		float grid_position = rand( gl_FragCoord.xy );
		vec3 dither_shift_RGB = vec3( 0.25 / 255.0, -0.25 / 255.0, 0.25 / 255.0 );
		dither_shift_RGB = mix( 2.0 * dither_shift_RGB, -2.0 * dither_shift_RGB, grid_position );
		return color + dither_shift_RGB;
	}
#endif`,Qp=`float roughnessFactor = roughness;
#ifdef USE_ROUGHNESSMAP
	vec4 texelRoughness = texture2D( roughnessMap, vRoughnessMapUv );
	roughnessFactor *= texelRoughness.g;
#endif`,$p=`#ifdef USE_ROUGHNESSMAP
	uniform sampler2D roughnessMap;
#endif`,em=`#if NUM_SPOT_LIGHT_COORDS > 0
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
#endif`,tm=`#if NUM_SPOT_LIGHT_COORDS > 0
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
#endif`,am=`#if ( defined( USE_SHADOWMAP ) && ( NUM_DIR_LIGHT_SHADOWS > 0 || NUM_SUN_LIGHT_SHADOWS > 0 || NUM_POINT_LIGHT_SHADOWS > 0 ) ) || ( NUM_SPOT_LIGHT_COORDS > 0 )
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
#endif`,nm=`float getShadowMask() {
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
}`,im=`#ifdef USE_SKINNING
	mat4 boneMatX = getBoneMatrix( skinIndex.x );
	mat4 boneMatY = getBoneMatrix( skinIndex.y );
	mat4 boneMatZ = getBoneMatrix( skinIndex.z );
	mat4 boneMatW = getBoneMatrix( skinIndex.w );
#endif`,sm=`#ifdef USE_SKINNING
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
#endif`,rm=`#ifdef USE_SKINNING
	vec4 skinVertex = bindMatrix * vec4( transformed, 1.0 );
	vec4 skinned = vec4( 0.0 );
	skinned += boneMatX * skinVertex * skinWeight.x;
	skinned += boneMatY * skinVertex * skinWeight.y;
	skinned += boneMatZ * skinVertex * skinWeight.z;
	skinned += boneMatW * skinVertex * skinWeight.w;
	transformed = ( bindMatrixInverse * skinned ).xyz;
#endif`,om=`#ifdef USE_SKINNING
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
#endif`,cm=`float specularStrength;
#ifdef USE_SPECULARMAP
	vec4 texelSpecular = texture2D( specularMap, vSpecularMapUv );
	specularStrength = texelSpecular.r;
#else
	specularStrength = 1.0;
#endif`,hm=`#ifdef USE_SPECULARMAP
	uniform sampler2D specularMap;
#endif`,lm=`#if defined( TONE_MAPPING )
	gl_FragColor.rgb = toneMapping( gl_FragColor.rgb );
#endif`,dm=`#ifndef saturate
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
vec3 CustomToneMapping( vec3 color ) { return color; }`,fm=`#ifdef USE_TRANSMISSION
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
#endif`,um=`#ifdef USE_TRANSMISSION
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
#endif`,bm=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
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
#endif`,pm=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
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
#endif`,mm=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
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
#endif`,gm=`#if defined( USE_ENVMAP ) || defined( DISTANCE ) || defined ( USE_SHADOWMAP ) || defined ( USE_TRANSMISSION ) || NUM_SPOT_LIGHT_COORDS > 0
	vec4 worldPosition = vec4( transformed, 1.0 );
	#ifdef USE_BATCHING
		worldPosition = batchingMatrix * worldPosition;
	#endif
	#ifdef USE_INSTANCING
		worldPosition = instanceMatrix * worldPosition;
	#endif
	worldPosition = modelMatrix * worldPosition;
#endif`,xm=`varying vec2 vUv;
uniform mat3 uvTransform;
void main() {
	vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	gl_Position = vec4( position.xy, 1.0, 1.0 );
}`,vm=`uniform sampler2D t2D;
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
}`,ym=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,Mm=`uniform float backgroundBlurriness;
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
}`,_m=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,wm=`uniform samplerCube tCube;
uniform float tFlip;
uniform float opacity;
varying vec3 vWorldDirection;
void main() {
	vec4 texColor = textureCube( tCube, vec3( tFlip * vWorldDirection.x, vWorldDirection.yz ) );
	gl_FragColor = texColor;
	gl_FragColor.a *= opacity;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Sm=`#include <common>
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
}`,Am=`#if DEPTH_PACKING == 3200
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
}`,Em=`#define DISTANCE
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
}`,Tm=`#define DISTANCE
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
}`,Rm=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
}`,Im=`uniform sampler2D tEquirect;
varying vec3 vWorldDirection;
#include <common>
void main() {
	vec3 direction = normalize( vWorldDirection );
	vec2 sampleUV = equirectUv( direction );
	gl_FragColor = texture2D( tEquirect, sampleUV );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Cm=`uniform float scale;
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
}`,km=`uniform vec3 diffuse;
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
}`,Pm=`#include <common>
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
}`,Nm=`uniform vec3 diffuse;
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
}`,Fm=`#define LAMBERT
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
}`,Dm=`#define LAMBERT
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
}`,Lm=`#define MATCAP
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
}`,zm=`#define MATCAP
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
}`,Um=`#define NORMAL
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
}`,Om=`#define NORMAL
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
}`,Bm=`#define PHONG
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
}`,jm=`#define PHONG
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
}`,Gm=`#define STANDARD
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
}`,Hm=`#define STANDARD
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
}`,Vm=`#define TOON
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
}`,Wm=`#define TOON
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
}`,qm=`uniform float size;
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
}`,Xm=`uniform vec3 diffuse;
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
}`,Jm=`#include <common>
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
}`,Km=`uniform vec3 color;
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
}`,Ym=`uniform float rotation;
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
}`,Zm=`uniform vec3 diffuse;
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
}`,Qe={alphahash_fragment:vb,alphahash_pars_fragment:yb,alphamap_fragment:Mb,alphamap_pars_fragment:_b,alphatest_fragment:wb,alphatest_pars_fragment:Sb,aomap_fragment:Ab,aomap_pars_fragment:Eb,batching_pars_vertex:Tb,batching_vertex:Rb,begin_vertex:Ib,beginnormal_vertex:Cb,bsdfs:kb,iridescence_fragment:Pb,bumpmap_pars_fragment:Nb,clipping_planes_fragment:Fb,clipping_planes_pars_fragment:Db,clipping_planes_pars_vertex:Lb,clipping_planes_vertex:zb,color_fragment:Ub,color_pars_fragment:Ob,color_pars_vertex:Bb,color_vertex:jb,common:Gb,defaultnormal_vertex:Hb,displacementmap_pars_vertex:Vb,displacementmap_vertex:Wb,emissivemap_fragment:qb,emissivemap_pars_fragment:Xb,colorspace_fragment:Jb,colorspace_pars_fragment:Kb,envmap_fragment:Yb,envmap_common_pars_fragment:Zb,envmap_pars_fragment:Qb,envmap_pars_vertex:$b,envmap_physical_pars_fragment:lp,envmap_vertex:ep,fog_vertex:tp,fog_pars_vertex:ap,fog_fragment:np,fog_pars_fragment:ip,gradientmap_pars_fragment:sp,lightmap_pars_fragment:rp,lights_lambert_fragment:op,lights_lambert_pars_fragment:cp,lights_pars_begin:hp,lights_toon_fragment:dp,lights_toon_pars_fragment:fp,lights_phong_fragment:up,lights_phong_pars_fragment:bp,lights_physical_fragment:pp,lights_physical_pars_fragment:mp,lights_fragment_begin:gp,lights_fragment_maps:xp,lights_fragment_end:vp,lightprobes_pars_fragment:yp,logdepthbuf_fragment:Mp,logdepthbuf_pars_fragment:_p,logdepthbuf_pars_vertex:wp,logdepthbuf_vertex:Sp,map_fragment:Ap,map_pars_fragment:Ep,map_particle_fragment:Tp,map_particle_pars_fragment:Rp,metalnessmap_fragment:Ip,metalnessmap_pars_fragment:Cp,morphinstance_vertex:kp,morphcolor_vertex:Pp,morphnormal_vertex:Np,morphtarget_pars_vertex:Fp,morphtarget_vertex:Dp,normal_fragment_begin:Lp,normal_fragment_maps:zp,normal_pars_fragment:Up,normal_pars_vertex:Op,normal_vertex:Bp,normalmap_pars_fragment:jp,clearcoat_normal_fragment_begin:Gp,clearcoat_normal_fragment_maps:Hp,clearcoat_pars_fragment:Vp,iridescence_pars_fragment:Wp,opaque_fragment:qp,packing:Xp,premultiplied_alpha_fragment:Jp,project_vertex:Kp,dithering_fragment:Yp,dithering_pars_fragment:Zp,roughnessmap_fragment:Qp,roughnessmap_pars_fragment:$p,shadowmap_pars_fragment:em,shadowmap_pars_vertex:tm,shadowmap_vertex:am,shadowmask_pars_fragment:nm,skinbase_vertex:im,skinning_pars_vertex:sm,skinning_vertex:rm,skinnormal_vertex:om,specularmap_fragment:cm,specularmap_pars_fragment:hm,tonemapping_fragment:lm,tonemapping_pars_fragment:dm,transmission_fragment:fm,transmission_pars_fragment:um,uv_pars_fragment:bm,uv_pars_vertex:pm,uv_vertex:mm,worldpos_vertex:gm,background_vert:xm,background_frag:vm,backgroundCube_vert:ym,backgroundCube_frag:Mm,cube_vert:_m,cube_frag:wm,depth_vert:Sm,depth_frag:Am,distance_vert:Em,distance_frag:Tm,equirect_vert:Rm,equirect_frag:Im,linedashed_vert:Cm,linedashed_frag:km,meshbasic_vert:Pm,meshbasic_frag:Nm,meshlambert_vert:Fm,meshlambert_frag:Dm,meshmatcap_vert:Lm,meshmatcap_frag:zm,meshnormal_vert:Um,meshnormal_frag:Om,meshphong_vert:Bm,meshphong_frag:jm,meshphysical_vert:Gm,meshphysical_frag:Hm,meshtoon_vert:Vm,meshtoon_frag:Wm,points_vert:qm,points_frag:Xm,shadow_vert:Jm,shadow_frag:Km,sprite_vert:Ym,sprite_frag:Zm},js=class extends Jt{constructor(e=1,t={}){super(e,e,t),this.isWebGLCubeRenderTarget=!0;let a={width:e,height:e,depth:1},n=[a,a,a,a,a,a];this.texture=new bs(n),this._setTextureOptions(t),this.texture.isRenderTargetTexture=!0}fromEquirectangularTexture(e,t){this.texture.type=t.type,this.texture.colorSpace=t.colorSpace,this.texture.generateMipmaps=t.generateMipmaps,this.texture.minFilter=t.minFilter,this.texture.magFilter=t.magFilter;let a={uniforms:{tEquirect:{value:null}},vertexShader:`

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
			`},n=new Ka(5,5,5),s=new Ft({name:"CubemapFromEquirect",uniforms:ai(a.uniforms),vertexShader:a.vertexShader,fragmentShader:a.fragmentShader,side:na,blending:pn});s.uniforms.tEquirect.value=t;let r=new lt(n,s),c=t.minFilter;return t.minFilter===ga&&(t.minFilter=At),new Fi(1,10,this).update(e,r),t.minFilter=c,r.geometry.dispose(),r.material.dispose(),this}clear(e,t=!0,a=!0,n=!0){let s=e.getRenderTarget();for(let r=0;r<6;r++)e.setRenderTarget(this,r),e.clear(t,a,n);e.setRenderTarget(s)}},ec=class{constructor(e,t){this._renderer=e,this._name=t,this._cubeCamera=new Fi(1,10,null),this._boxMesh=new lt(new Ka(5,5,5),null),this._cubemapMaterial=null,this._equirectMaterial=null}fromTexture(e,t){let a;return e.mapping===mn||e.mapping===Nn?(this._cubemapMaterial===null&&(this._cubemapMaterial=qd(this._name)),a=this._cubemapMaterial,a.uniforms.flipEnvMap.value=e.isRenderTargetTexture===!1?-1:1):(this._equirectMaterial===null&&(this._equirectMaterial=Wd(this._name)),a=this._equirectMaterial),a.uniforms.envMap.value=e,this.render(t,0,a),t}render(e,t,a){let n=this._boxMesh,s=this._cubeCamera;n.material=a,s.renderTarget=e,s.activeMipmapLevel=t;let r=e.width>>t;e.viewport.set(0,0,r,r),s.update(this._renderer,n),e.viewport.set(0,0,e.width,e.height)}compileCubemapShader(){this._cubemapMaterial===null&&(this._cubemapMaterial=qd(this._name),this._compileMaterial(this._cubemapMaterial))}compileEquirectangularShader(){this._equirectMaterial===null&&(this._equirectMaterial=Wd(this._name),this._compileMaterial(this._equirectMaterial))}dispose(){this._cubemapMaterial!==null&&this._cubemapMaterial.dispose(),this._equirectMaterial!==null&&this._equirectMaterial.dispose(),this._boxMesh.geometry.dispose()}_compileMaterial(e){this._boxMesh.material=e,this._renderer.compile(this._boxMesh,this._cubeCamera.children[0])}};function tc(i,e,t){return new js(i,{minFilter:ga,generateMipmaps:e,type:ha,colorSpace:Xn,depthBuffer:t})}function Gi(i,e,t){return new Ft({name:i,uniforms:e,vertexShader:Qe.cube_vert,fragmentShader:t,side:na,blending:pn,depthTest:!1,depthWrite:!1})}function Wd(i){return Gi(i+"EquirectangularToCubemap",{envMap:{value:null}},`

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
	`)}function qd(i){return Gi(i+"CubemapToCubemap",{envMap:{value:null},flipEnvMap:{value:-1}},`

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float flipEnvMap;

		void main() {

			gl_FragColor = vec4( textureLod( envMap, vec3( flipEnvMap * vWorldDirection.x, vWorldDirection.yz ), 0.0 ).rgb, 1.0 );

		}
	`)}var Qm=256,Xd=256,$m=512,Jh=class{constructor(e){this._cubeMapGenerator=new ec(e,"BackgroundBlur"),this._sourceTarget=null,this._blurMaterial=null}fromTexture(e,t,a=null){let n=t*9-1,s=(n<0?Math.max(n+1,0):Math.pow(2,n))/64,r=Math.min(Math.max(Zo(6/s),16),Qm),c=Math.min(2*r,Xd),o=2/c,h=2/r,d=Math.max(Math.sqrt(Math.max(s*s-h*h/3-o*o/6,0)),.25*h);a!==null&&a.width!==r&&(a.dispose(),a=null),a===null&&(a=tc(r,!1,!1),a.texture.minFilter=At);let b=this._getSourceTarget(e);this._blurMaterial===null&&(this._blurMaterial=eg());let m=this._blurMaterial.uniforms;return m.envMap.value=b.texture,m.falloff.value=-.5/(d*d),m.level.value=Math.log2(b.width/c),m.sourceSize.value=c,m.radius.value=r>16?Math.ceil(4*d/o):0,this._cubeMapGenerator.render(a,0,this._blurMaterial),a}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._cubeMapGenerator.dispose()}_getSourceTarget(e){let t=e.image,n=e.mapping===mn||e.mapping===Nn?t[0].width||t[0].image.width:t.width/8,s=Math.min(Math.max(Zo(n),Xd),$m);return this._sourceTarget!==null&&this._sourceTarget.width!==s&&(this._sourceTarget.dispose(),this._sourceTarget=null),this._sourceTarget===null&&(this._sourceTarget=tc(s,!0,!1)),this._cubeMapGenerator.fromTexture(e,this._sourceTarget),this._sourceTarget}};function eg(){return Gi("BackgroundBlur",{envMap:{value:null},falloff:{value:0},level:{value:0},sourceSize:{value:0},radius:{value:0}},`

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
	`)}var Ae={common:{diffuse:{value:new Ke(16777215)},opacity:{value:1},map:{value:null},mapTransform:{value:new Ye},alphaMap:{value:null},alphaMapTransform:{value:new Ye},alphaTest:{value:0}},specularmap:{specularMap:{value:null},specularMapTransform:{value:new Ye}},envmap:{envMap:{value:null},envMapRotation:{value:new Ye},reflectivity:{value:1},ior:{value:1.5},refractionRatio:{value:.98},dfgLUT:{value:null}},aomap:{aoMap:{value:null},aoMapIntensity:{value:1},aoMapTransform:{value:new Ye}},lightmap:{lightMap:{value:null},lightMapIntensity:{value:1},lightMapTransform:{value:new Ye}},bumpmap:{bumpMap:{value:null},bumpMapTransform:{value:new Ye},bumpScale:{value:1}},normalmap:{normalMap:{value:null},normalMapTransform:{value:new Ye},normalScale:{value:new se(1,1)}},displacementmap:{displacementMap:{value:null},displacementMapTransform:{value:new Ye},displacementScale:{value:1},displacementBias:{value:0}},emissivemap:{emissiveMap:{value:null},emissiveMapTransform:{value:new Ye}},metalnessmap:{metalnessMap:{value:null},metalnessMapTransform:{value:new Ye}},roughnessmap:{roughnessMap:{value:null},roughnessMapTransform:{value:new Ye}},gradientmap:{gradientMap:{value:null}},fog:{fogDensity:{value:25e-5},fogNear:{value:1},fogFar:{value:2e3},fogColor:{value:new Ke(16777215)}},lights:{ambientLightColor:{value:[]},sunLights:{value:[],properties:{direction:{},color:{}}},sunLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},sunShadowMatrix:{value:[]},sunShadowCascade:{value:[]},directionalLights:{value:[],properties:{direction:{},color:{}}},directionalLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},directionalShadowMatrix:{value:[]},spotLights:{value:[],properties:{color:{},position:{},direction:{},distance:{},coneCos:{},penumbraCos:{},decay:{}}},spotLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},spotLightMap:{value:[]},spotLightMatrix:{value:[]},pointLights:{value:[],properties:{color:{},position:{},decay:{},distance:{}}},pointLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{},shadowCameraNear:{},shadowCameraFar:{}}},pointShadowMatrix:{value:[]},hemisphereLights:{value:[],properties:{direction:{},skyColor:{},groundColor:{}}},rectAreaLights:{value:[],properties:{color:{},position:{},width:{},height:{}}},ltc_1:{value:null},ltc_2:{value:null},probesSH:{value:[]},probesMin:{value:[]},probesMax:{value:[]},probesResolution:{value:[]},probesIntensity:{value:[]}},points:{diffuse:{value:new Ke(16777215)},opacity:{value:1},size:{value:1},scale:{value:1},map:{value:null},alphaMap:{value:null},alphaMapTransform:{value:new Ye},alphaTest:{value:0},uvTransform:{value:new Ye}},sprite:{diffuse:{value:new Ke(16777215)},opacity:{value:1},center:{value:new se(.5,.5)},rotation:{value:0},map:{value:null},mapTransform:{value:new Ye},alphaMap:{value:null},alphaMapTransform:{value:new Ye},alphaTest:{value:0}}},tn={basic:{uniforms:ea([Ae.common,Ae.specularmap,Ae.envmap,Ae.aomap,Ae.lightmap,Ae.fog]),vertexShader:Qe.meshbasic_vert,fragmentShader:Qe.meshbasic_frag},lambert:{uniforms:ea([Ae.common,Ae.specularmap,Ae.envmap,Ae.aomap,Ae.lightmap,Ae.emissivemap,Ae.bumpmap,Ae.normalmap,Ae.displacementmap,Ae.fog,Ae.lights,{emissive:{value:new Ke(0)},envMapIntensity:{value:1}}]),vertexShader:Qe.meshlambert_vert,fragmentShader:Qe.meshlambert_frag},phong:{uniforms:ea([Ae.common,Ae.specularmap,Ae.envmap,Ae.aomap,Ae.lightmap,Ae.emissivemap,Ae.bumpmap,Ae.normalmap,Ae.displacementmap,Ae.fog,Ae.lights,{emissive:{value:new Ke(0)},specular:{value:new Ke(1118481)},shininess:{value:30},envMapIntensity:{value:1}}]),vertexShader:Qe.meshphong_vert,fragmentShader:Qe.meshphong_frag},standard:{uniforms:ea([Ae.common,Ae.envmap,Ae.aomap,Ae.lightmap,Ae.emissivemap,Ae.bumpmap,Ae.normalmap,Ae.displacementmap,Ae.roughnessmap,Ae.metalnessmap,Ae.fog,Ae.lights,{emissive:{value:new Ke(0)},roughness:{value:1},metalness:{value:0},envMapIntensity:{value:1}}]),vertexShader:Qe.meshphysical_vert,fragmentShader:Qe.meshphysical_frag},toon:{uniforms:ea([Ae.common,Ae.aomap,Ae.lightmap,Ae.emissivemap,Ae.bumpmap,Ae.normalmap,Ae.displacementmap,Ae.gradientmap,Ae.fog,Ae.lights,{emissive:{value:new Ke(0)}}]),vertexShader:Qe.meshtoon_vert,fragmentShader:Qe.meshtoon_frag},matcap:{uniforms:ea([Ae.common,Ae.bumpmap,Ae.normalmap,Ae.displacementmap,Ae.fog,{matcap:{value:null}}]),vertexShader:Qe.meshmatcap_vert,fragmentShader:Qe.meshmatcap_frag},points:{uniforms:ea([Ae.points,Ae.fog]),vertexShader:Qe.points_vert,fragmentShader:Qe.points_frag},dashed:{uniforms:ea([Ae.common,Ae.fog,{scale:{value:1},dashSize:{value:1},totalSize:{value:2}}]),vertexShader:Qe.linedashed_vert,fragmentShader:Qe.linedashed_frag},depth:{uniforms:ea([Ae.common,Ae.displacementmap]),vertexShader:Qe.depth_vert,fragmentShader:Qe.depth_frag},normal:{uniforms:ea([Ae.common,Ae.bumpmap,Ae.normalmap,Ae.displacementmap,{opacity:{value:1}}]),vertexShader:Qe.meshnormal_vert,fragmentShader:Qe.meshnormal_frag},sprite:{uniforms:ea([Ae.sprite,Ae.fog]),vertexShader:Qe.sprite_vert,fragmentShader:Qe.sprite_frag},background:{uniforms:{uvTransform:{value:new Ye},t2D:{value:null},backgroundIntensity:{value:1}},vertexShader:Qe.background_vert,fragmentShader:Qe.background_frag},backgroundCube:{uniforms:{envMap:{value:null},backgroundBlurriness:{value:0},backgroundIntensity:{value:1},backgroundRotation:{value:new Ye}},vertexShader:Qe.backgroundCube_vert,fragmentShader:Qe.backgroundCube_frag},cube:{uniforms:{tCube:{value:null},tFlip:{value:-1},opacity:{value:1}},vertexShader:Qe.cube_vert,fragmentShader:Qe.cube_frag},equirect:{uniforms:{tEquirect:{value:null}},vertexShader:Qe.equirect_vert,fragmentShader:Qe.equirect_frag},distance:{uniforms:ea([Ae.common,Ae.displacementmap,{referencePosition:{value:new O},nearDistance:{value:1},farDistance:{value:1e3}}]),vertexShader:Qe.distance_vert,fragmentShader:Qe.distance_frag},shadow:{uniforms:ea([Ae.lights,Ae.fog,{color:{value:new Ke(0)},opacity:{value:1}}]),vertexShader:Qe.shadow_vert,fragmentShader:Qe.shadow_frag}};tn.physical={uniforms:ea([tn.standard.uniforms,{clearcoat:{value:0},clearcoatMap:{value:null},clearcoatMapTransform:{value:new Ye},clearcoatNormalMap:{value:null},clearcoatNormalMapTransform:{value:new Ye},clearcoatNormalScale:{value:new se(1,1)},clearcoatRoughness:{value:0},clearcoatRoughnessMap:{value:null},clearcoatRoughnessMapTransform:{value:new Ye},diffuseRoughness:{value:0},diffuseRoughnessMap:{value:null},diffuseRoughnessMapTransform:{value:new Ye},dispersion:{value:0},retroreflectivity:{value:0},iridescence:{value:0},iridescenceMap:{value:null},iridescenceMapTransform:{value:new Ye},iridescenceIOR:{value:1.3},iridescenceThicknessMinimum:{value:100},iridescenceThicknessMaximum:{value:400},iridescenceThicknessMap:{value:null},iridescenceThicknessMapTransform:{value:new Ye},sheen:{value:0},sheenColor:{value:new Ke(0)},sheenColorMap:{value:null},sheenColorMapTransform:{value:new Ye},sheenRoughness:{value:1},sheenRoughnessMap:{value:null},sheenRoughnessMapTransform:{value:new Ye},transmission:{value:0},transmissionMap:{value:null},transmissionMapTransform:{value:new Ye},transmissionSamplerSize:{value:new se},transmissionSamplerMap:{value:null},thickness:{value:0},thicknessMap:{value:null},thicknessMapTransform:{value:new Ye},attenuationDistance:{value:0},attenuationColor:{value:new Ke(0)},specularColor:{value:new Ke(1,1,1)},specularColorMap:{value:null},specularColorMapTransform:{value:new Ye},specularIntensity:{value:1},specularIntensityMap:{value:null},specularIntensityMapTransform:{value:new Ye},anisotropyVector:{value:new se},anisotropyMap:{value:null},anisotropyMapTransform:{value:new Ye}}]),vertexShader:Qe.meshphysical_vert,fragmentShader:Qe.meshphysical_frag};var Qo={r:0,b:0,g:0},tg=new ht,bf=new Ye;bf.set(-1,0,0,0,1,0,0,0,1);function ag(i,e,t,a,n,s){let r=new Ke(0),c=n===!0?0:1,o,h,d=null,b=0,m=null,u=new WeakMap,p=null;function g(M){let w=M.isScene===!0?M.background:null;if(w&&w.isTexture){let v=w.mapping;(v===mn||v===Nn||v===$n||v===ks)&&M.backgroundBlurriness>0&&w.isPMREMTexture===!1?w=f(M):w=e.get(w)}return w}function f(M){let w=M.background,v=u.get(M);v===void 0&&(v={texture:null,version:0,blurriness:0,renderTarget:null,onTextureDispose:function(){v.texture.removeEventListener("dispose",v.onTextureDispose),v.texture=null,v.renderTarget.dispose(),v.renderTarget=null}},u.set(M,v));let S=M.backgroundBlurriness;if(v.texture!==w||v.version!==w.pmremVersion||v.blurriness!==S){let E=w.image;if(!(E&&(w.isCubeTexture===!0?E.length===6&&E.includes(void 0)===!1:E.height>0)))return null;p===null&&(p=new Jh(i)),v.renderTarget=p.fromTexture(w,S,v.renderTarget),v.texture!==w&&(v.texture!==null&&v.texture.removeEventListener("dispose",v.onTextureDispose),w.addEventListener("dispose",v.onTextureDispose),v.texture=w),v.version=w.pmremVersion,v.blurriness=S}return v.renderTarget.texture}function l(M){let w=!1,v=g(M);v===null?_(r,c):v&&v.isColor&&(_(v,1),w=!0);let S=i.xr.getEnvironmentBlendMode();S==="additive"?t.buffers.color.setClear(0,0,0,1,s):S==="alpha-blend"&&t.buffers.color.setClear(0,0,0,0,s),(i.autoClear||w)&&(t.buffers.depth.setTest(!0),t.buffers.depth.setMask(!0),t.buffers.color.setMask(!0),i.clear(i.autoClearColor,i.autoClearDepth,i.autoClearStencil))}function y(M,w){let v=g(w);v&&v.isCubeTexture?(h===void 0&&(h=new lt(new Ka(1,1,1),new Ft({name:"BackgroundCubeMaterial",uniforms:ai(tn.backgroundCube.uniforms),vertexShader:tn.backgroundCube.vertexShader,fragmentShader:tn.backgroundCube.fragmentShader,side:na,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),h.geometry.deleteAttribute("normal"),h.geometry.deleteAttribute("uv"),h.onBeforeRender=function(S,E,R){this.matrixWorld.copyPosition(R.matrixWorld)},Object.defineProperty(h.material,"envMap",{get:function(){return this.uniforms.envMap.value}}),a.update(h)),h.material.uniforms.envMap.value=v,h.material.uniforms.backgroundBlurriness.value=w.backgroundBlurriness,h.material.uniforms.backgroundIntensity.value=w.backgroundIntensity,h.material.uniforms.backgroundRotation.value.setFromMatrix4(tg.makeRotationFromEuler(w.backgroundRotation)).transpose(),v.isRenderTargetTexture===!1&&h.material.uniforms.backgroundRotation.value.premultiply(bf),h.material.toneMapped=ct.getTransfer(v.colorSpace)!==bt,(d!==v||b!==v.version||m!==i.toneMapping)&&(h.material.needsUpdate=!0,d=v,b=v.version,m=i.toneMapping),h.layers.enableAll(),M.unshift(h,h.geometry,h.material,0,0,null)):v&&v.isTexture&&(o===void 0&&(o=new lt(new Aa(2,2),new Ft({name:"BackgroundMaterial",uniforms:ai(tn.background.uniforms),vertexShader:tn.background.vertexShader,fragmentShader:tn.background.fragmentShader,side:Qa,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),o.geometry.deleteAttribute("normal"),Object.defineProperty(o.material,"map",{get:function(){return this.uniforms.t2D.value}}),a.update(o)),o.material.uniforms.t2D.value=v,o.material.uniforms.backgroundIntensity.value=w.backgroundIntensity,o.material.toneMapped=ct.getTransfer(v.colorSpace)!==bt,v.matrixAutoUpdate===!0&&v.updateMatrix(),o.material.uniforms.uvTransform.value.copy(v.matrix),(d!==v||b!==v.version||m!==i.toneMapping)&&(o.material.needsUpdate=!0,d=v,b=v.version,m=i.toneMapping),o.layers.enableAll(),M.unshift(o,o.geometry,o.material,0,0,null))}function _(M,w){M.getRGB(Qo,Gh(i)),t.buffers.color.setClear(Qo.r,Qo.g,Qo.b,w,s)}function x(){h!==void 0&&(h.geometry.dispose(),h.material.dispose(),h=void 0),o!==void 0&&(o.geometry.dispose(),o.material.dispose(),o=void 0),u=new WeakMap,p!==null&&(p.dispose(),p=null)}return{getClearColor:function(){return r},setClearColor:function(M,w=1){r.set(M),c=w,_(r,c)},getClearAlpha:function(){return c},setClearAlpha:function(M){c=M,_(r,c)},render:l,addToRenderList:y,dispose:x}}function ng(i,e){let t=i.getParameter(i.MAX_VERTEX_ATTRIBS),a={},n=m(null),s=n,r=!1;function c(I,N,C,L,F){let U=!1,D=b(I,L,C,N);s!==D&&(s=D,h(s.object)),U=u(I,L,C,F),U&&p(I,L,C,F),F!==null&&e.update(F,i.ELEMENT_ARRAY_BUFFER),(U||r)&&(r=!1,x(I,N,C,L),F!==null&&i.bindBuffer(i.ELEMENT_ARRAY_BUFFER,e.get(F).buffer))}function o(){return i.createVertexArray()}function h(I){return i.bindVertexArray(I)}function d(I){return i.deleteVertexArray(I)}function b(I,N,C,L){let F=L.wireframe===!0,U=a[N.id];U===void 0&&(U={},a[N.id]=U);let D=I.isInstancedMesh===!0?I.id:0,H=U[D];H===void 0&&(H={},U[D]=H);let G=H[C.id];G===void 0&&(G={},H[C.id]=G);let V=G[F];return V===void 0&&(V=m(o()),G[F]=V),V}function m(I){let N=[],C=[],L=[];for(let F=0;F<t;F++)N[F]=0,C[F]=0,L[F]=0;return{geometry:null,program:null,wireframe:!1,newAttributes:N,enabledAttributes:C,attributeDivisors:L,object:I,attributes:{},index:null}}function u(I,N,C,L){let F=s.attributes,U=N.attributes,D=0,H=C.getAttributes();for(let G in H)if(H[G].location>=0){let $=F[G],ne=U[G];if(ne===void 0&&(G==="instanceMatrix"&&I.instanceMatrix&&(ne=I.instanceMatrix),G==="instanceColor"&&I.instanceColor&&(ne=I.instanceColor)),$===void 0||$.attribute!==ne||ne&&$.data!==ne.data)return!0;D++}return s.attributesNum!==D||s.index!==L}function p(I,N,C,L){let F={},U=N.attributes,D=0,H=C.getAttributes();for(let G in H)if(H[G].location>=0){let $=U[G];$===void 0&&(G==="instanceMatrix"&&I.instanceMatrix&&($=I.instanceMatrix),G==="instanceColor"&&I.instanceColor&&($=I.instanceColor));let ne={};ne.attribute=$,$&&$.data&&(ne.data=$.data),F[G]=ne,D++}s.attributes=F,s.attributesNum=D,s.index=L}function g(){let I=s.newAttributes;for(let N=0,C=I.length;N<C;N++)I[N]=0}function f(I){l(I,0)}function l(I,N){let C=s.newAttributes,L=s.enabledAttributes,F=s.attributeDivisors;C[I]=1,L[I]===0&&(i.enableVertexAttribArray(I),L[I]=1),F[I]!==N&&(i.vertexAttribDivisor(I,N),F[I]=N)}function y(){let I=s.newAttributes,N=s.enabledAttributes;for(let C=0,L=N.length;C<L;C++)N[C]!==I[C]&&(i.disableVertexAttribArray(C),N[C]=0)}function _(I,N,C,L,F,U,D){D===!0?i.vertexAttribIPointer(I,N,C,F,U):i.vertexAttribPointer(I,N,C,L,F,U)}function x(I,N,C,L){g();let F=L.attributes,U=C.getAttributes(),D=N.defaultAttributeValues;for(let H in U){let G=U[H];if(G.location>=0){let V=F[H];if(V===void 0&&(H==="instanceMatrix"&&I.instanceMatrix&&(V=I.instanceMatrix),H==="instanceColor"&&I.instanceColor&&(V=I.instanceColor)),V!==void 0){let $=V.normalized,ne=V.itemSize,Ie=e.get(V);if(Ie===void 0)continue;let P=Ie.buffer,X=Ie.type,ae=Ie.bytesPerElement,be=X===i.INT||X===i.UNSIGNED_INT||V.gpuType===uo;if(V.isInterleavedBufferAttribute){let ie=V.data,Ee=ie.isInterleavedBuffer===!0?ie.stride:ie.itemSize,Je=V.offset;if(ie.isInstancedInterleavedBuffer||ie.isInstancedBufferAttribute){for(let de=0;de<G.locationSize;de++)l(G.location+de,ie.meshPerAttribute);I.isInstancedMesh!==!0&&L._maxInstanceCount===void 0&&(L._maxInstanceCount=ie.meshPerAttribute*ie.count)}else for(let de=0;de<G.locationSize;de++)f(G.location+de);i.bindBuffer(i.ARRAY_BUFFER,P);for(let de=0;de<G.locationSize;de++)_(G.location+de,ne/G.locationSize,X,$,Ee*ae,(Je+ne/G.locationSize*de)*ae,be)}else{if(V.isInstancedBufferAttribute){for(let ie=0;ie<G.locationSize;ie++)l(G.location+ie,V.meshPerAttribute);I.isInstancedMesh!==!0&&L._maxInstanceCount===void 0&&(L._maxInstanceCount=V.meshPerAttribute*V.count)}else for(let ie=0;ie<G.locationSize;ie++)f(G.location+ie);i.bindBuffer(i.ARRAY_BUFFER,P);for(let ie=0;ie<G.locationSize;ie++)_(G.location+ie,ne/G.locationSize,X,$,ne*ae,ne/G.locationSize*ie*ae,be)}}else if(D!==void 0){let $=D[H];if($!==void 0)switch($.length){case 2:i.vertexAttrib2fv(G.location,$);break;case 3:i.vertexAttrib3fv(G.location,$);break;case 4:i.vertexAttrib4fv(G.location,$);break;default:i.vertexAttrib1fv(G.location,$)}}}}y()}function M(){E();for(let I in a){let N=a[I];for(let C in N){let L=N[C];for(let F in L){let U=L[F];for(let D in U)d(U[D].object),delete U[D];delete L[F]}}delete a[I]}}function w(I){if(a[I.id]===void 0)return;let N=a[I.id];for(let C in N){let L=N[C];for(let F in L){let U=L[F];for(let D in U)d(U[D].object),delete U[D];delete L[F]}}delete a[I.id]}function v(I){for(let N in a){let C=a[N];for(let L in C){let F=C[L];if(F[I.id]===void 0)continue;let U=F[I.id];for(let D in U)d(U[D].object),delete U[D];delete F[I.id]}}}function S(I){for(let N in a){let C=a[N],L=I.isInstancedMesh===!0?I.id:0,F=C[L];if(F!==void 0){for(let U in F){let D=F[U];for(let H in D)d(D[H].object),delete D[H];delete F[U]}delete C[L],Object.keys(C).length===0&&delete a[N]}}}function E(){R(),r=!0,s!==n&&(s=n,h(s.object))}function R(){n.geometry=null,n.program=null,n.wireframe=!1}return{setup:c,reset:E,resetDefaultState:R,dispose:M,releaseStatesOfGeometry:w,releaseStatesOfObject:S,releaseStatesOfProgram:v,initAttributes:g,enableAttribute:f,disableUnusedAttributes:y}}function ig(i,e,t){let a;function n(o){a=o}function s(o,h){i.drawArrays(a,o,h),t.update(h,a,1)}function r(o,h,d){d!==0&&(i.drawArraysInstanced(a,o,h,d),t.update(h,a,d))}function c(o,h,d){if(d===0)return;e.get("WEBGL_multi_draw").multiDrawArraysWEBGL(a,o,0,h,0,d);let m=0;for(let u=0;u<d;u++)m+=h[u];t.update(m,a,1)}this.setMode=n,this.render=s,this.renderInstances=r,this.renderMultiDraw=c}function sg(i,e,t,a){let n;function s(){if(n!==void 0)return n;if(e.has("EXT_texture_filter_anisotropic")===!0){let v=e.get("EXT_texture_filter_anisotropic");n=i.getParameter(v.MAX_TEXTURE_MAX_ANISOTROPY_EXT)}else n=0;return n}function r(v){return!(v!==la&&a.convert(v)!==i.getParameter(i.IMPLEMENTATION_COLOR_READ_FORMAT))}function c(v){let S=v===ha&&(e.has("EXT_color_buffer_half_float")||e.has("EXT_color_buffer_float"));return!(v!==ca&&v!==va&&!S&&a.convert(v)!==i.getParameter(i.IMPLEMENTATION_COLOR_READ_TYPE))}function o(v){if(v==="highp"){if(i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.HIGH_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.HIGH_FLOAT).precision>0)return"highp";v="mediump"}return v==="mediump"&&i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.MEDIUM_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.MEDIUM_FLOAT).precision>0?"mediump":"lowp"}let h=t.precision!==void 0?t.precision:"highp",d=o(h);d!==h&&(We("WebGLRenderer:",h,"not supported, using",d,"instead."),h=d);let b=t.reversedDepthBuffer===!0&&e.has("EXT_clip_control"),m=t.logarithmicDepthBuffer===!0&&b===!1;t.reversedDepthBuffer===!0&&b===!1&&We("WebGLRenderer: Unable to use reversed depth buffer due to missing EXT_clip_control extension. Fallback to default depth buffer."),t.logarithmicDepthBuffer===!0&&b===!0&&We("WebGLRenderer: Logarithmic depth buffer is ignored when reversed depth buffer is enabled.");let u=i.getParameter(i.MAX_TEXTURE_IMAGE_UNITS),p=i.getParameter(i.MAX_VERTEX_TEXTURE_IMAGE_UNITS),g=i.getParameter(i.MAX_TEXTURE_SIZE),f=i.getParameter(i.MAX_CUBE_MAP_TEXTURE_SIZE),l=i.getParameter(i.MAX_VERTEX_ATTRIBS),y=i.getParameter(i.MAX_VERTEX_UNIFORM_VECTORS),_=i.getParameter(i.MAX_VARYING_VECTORS),x=i.getParameter(i.MAX_FRAGMENT_UNIFORM_VECTORS),M=i.getParameter(i.MAX_SAMPLES),w=i.getParameter(i.SAMPLES);return{isWebGL2:!0,getMaxAnisotropy:s,getMaxPrecision:o,textureFormatReadable:r,textureTypeReadable:c,precision:h,logarithmicDepthBuffer:m,reversedDepthBuffer:b,maxTextures:u,maxVertexTextures:p,maxTextureSize:g,maxCubemapSize:f,maxAttributes:l,maxVertexUniforms:y,maxVaryings:_,maxFragmentUniforms:x,maxSamples:M,samples:w}}function rg(i){let e=this,t=null,a=0,n=!1,s=!1,r=new Fa,c=new Ye,o={value:null,needsUpdate:!1};this.uniform=o,this.numPlanes=0,this.numIntersection=0,this.init=function(b,m){let u=b.length!==0||m||a!==0||n;return n=m,a=b.length,u},this.beginShadows=function(){s=!0,d(null)},this.endShadows=function(){s=!1},this.setGlobalState=function(b,m){t=d(b,m,0)},this.setState=function(b,m,u){let p=b.clippingPlanes,g=b.clipIntersection,f=b.clipShadows,l=i.get(b);if(!n||p===null||p.length===0||s&&!f)s?d(null):h();else{let y=s?0:a,_=y*4,x=l.clippingState||null;o.value=x,x=d(p,m,_,u);for(let M=0;M!==_;++M)x[M]=t[M];l.clippingState=x,this.numIntersection=g?this.numPlanes:0,this.numPlanes+=y}};function h(){o.value!==t&&(o.value=t,o.needsUpdate=a>0),e.numPlanes=a,e.numIntersection=0}function d(b,m,u,p){let g=b!==null?b.length:0,f=null;if(g!==0){if(f=o.value,p!==!0||f===null){let l=u+g*4,y=m.matrixWorldInverse;c.getNormalMatrix(y),(f===null||f.length<l)&&(f=new Float32Array(l));for(let _=0,x=u;_!==g;++_,x+=4)r.copy(b[_]).applyMatrix4(y,c),r.normal.toArray(f,x),f[x+3]=r.constant}o.value=f,o.needsUpdate=!0}return e.numPlanes=g,e.numIntersection=0,f}}var Jd=256,og=3,cg=20,pf=256,mf=16,hg=3,lg=new O,dg=new Ke,ji=class i{constructor(e){this._renderer=e,this._cubeSize=0,this._sourceTarget=null,this._cubeMapGenerator=new ec(e,"PMREM"),this._blurMaterial=null,this._ggxMaterial=null,this._integrationMaterial=null}fromScene(e,t=0,a=.1,n=100,s={}){let{size:r=256,position:c=lg}=s,o=this._renderer;this._setSize(r);let h=this._allocateTarget(),d=this._getSourceTarget(!0);t>0&&(d.texture.mipmapsAutoUpdate=!1);let b=o.autoClear,m=o.autoClearColor,u=o.autoClearDepth,p=o.autoClearStencil,g=e.background;o.autoClear=!0,o.autoClearColor=!0,o.autoClearDepth=!0,o.autoClearStencil=!0,g===null&&(e.background=o.getClearColor(dg));let f=new Fi(a,n,d);return f.position.copy(c),f.update(o,e),o.autoClear=b,o.autoClearColor=m,o.autoClearDepth=u,o.autoClearStencil=p,e.background=g,t>0&&(d.texture.mipmapsAutoUpdate=!0,this._blur(h,t)),this._applyPMREM(h),h}fromEquirectangular(e,t=null){return this._fromTexture(e,t)}fromCubemap(e,t=null){return this._fromTexture(e,t)}compileCubemapShader(){this._cubeMapGenerator.compileCubemapShader()}compileEquirectangularShader(){this._cubeMapGenerator.compileEquirectangularShader()}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._ggxMaterial!==null&&this._ggxMaterial.dispose(),this._integrationMaterial!==null&&this._integrationMaterial.dispose(),this._cubeMapGenerator.dispose()}static lodToRoughness(e,t){return t>0?1-Math.sqrt(1-e/t):0}_setSize(e){this._cubeSize=Math.max(Jd,Zo(e))}_fromTexture(e,t){e.mapping===mn||e.mapping===Nn?this._setSize(e.image.length===0?Jd:e.image[0].width||e.image[0].image.width):this._setSize(e.image.width/4);let a=t||this._allocateTarget();return this._cubeMapGenerator.fromTexture(e,this._getSourceTarget()),this._applyPMREM(a),a}_allocateTarget(){let e=this._cubeSize,t=tc(e,!1,!1),a=Math.log2(e)-og;for(let n=0;n<=a;n++)t.texture.mipmaps.push({width:e>>n,height:e>>n});return t.texture.name="PMREM",t.texture.isPMREMTexture=!0,t}_getSourceTarget(e=!1){let t=this._cubeSize,a=this._sourceTarget;return(a===null||a.width!==t||e&&a.depthBuffer===!1)&&(a!==null&&a.dispose(),this._sourceTarget=tc(t,!0,e)),this._sourceTarget}_applyPMREM(e){this._ggxMaterial===null&&(this._ggxMaterial=fg(),this._integrationMaterial=ug());let t=this._cubeSize,a=e.texture.mipmaps.length-1,n=this._ggxMaterial.uniforms;n.envMap.value=this._sourceTarget.texture;let s=this._integrationMaterial.uniforms;s.envMap.value=this._sourceTarget.texture,s.sourceLod.value=Math.log2(t/mf);for(let r=0;r<=a;r++){let c=i.lodToRoughness(r,a);if(r>a-hg)s.roughness.value=c,this._cubeMapGenerator.render(e,r,this._integrationMaterial);else{let o=c>0?Math.log2(t)+.5*Math.log2(6/(pf*Math.pow(c,4)))+.5:0;n.roughness.value=c,n.lodBias.value=o,this._cubeMapGenerator.render(e,r,this._ggxMaterial)}}}_blur(e,t){this._blurMaterial===null&&(this._blurMaterial=bg());let a=this._blurMaterial,n=a.uniforms,s=this._sourceTarget;n.sigma.value=Math.min(t,Math.PI)/Math.SQRT2,n.envMap.value=s.texture,this._cubeMapGenerator.render(e,0,a),n.envMap.value=e.texture,this._cubeMapGenerator.render(s,0,a)}};function fg(){return Gi("PMREMGGXConvolution",{envMap:{value:null},roughness:{value:0},lodBias:{value:0}},`

		#define GGX_SAMPLES ${pf}u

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
	`)}function ug(){return Gi("PMREMGGXIntegration",{envMap:{value:null},roughness:{value:0},sourceLod:{value:0},sourceSize:{value:mf}},`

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
	`)}function bg(){return Gi("PMREMSphericalGaussianBlur",{envMap:{value:null},sigma:{value:0}},`

		#define SAMPLES ${cg}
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
	`)}function pg(i){let e=new WeakMap,t=new WeakMap,a=null;function n(m,u=!1){return m==null?null:u?r(m):s(m)}function s(m){if(m&&m.isTexture){let u=m.mapping;if(u===$n||u===ks)if(e.has(m)){let p=e.get(m).texture;return c(p,m.mapping)}else{let p=m.image;if(p&&p.height>0){let g=new js(p.height);return g.fromEquirectangularTexture(i,m),e.set(m,g),m.addEventListener("dispose",h),c(g.texture,m.mapping)}else return null}}return m}function r(m){if(m&&m.isTexture&&m.isPMREMTexture!==!0){let u=m.mapping,p=u===$n||u===ks,g=u===mn||u===Nn;if(p||g){let f=t.get(m),l=f!==void 0?f.texture.pmremVersion:0;if(m.isRenderTargetTexture&&m.pmremVersion!==l)return a===null&&(a=new ji(i)),f=p?a.fromEquirectangular(m,f):a.fromCubemap(m,f),f.texture.pmremVersion=m.pmremVersion,t.set(m,f),f.texture;if(f!==void 0)return f.texture;{let y=m.image;return p&&y&&y.height>0||g&&y&&o(y)?(a===null&&(a=new ji(i)),f=p?a.fromEquirectangular(m):a.fromCubemap(m),f.texture.pmremVersion=m.pmremVersion,t.set(m,f),m.addEventListener("dispose",d),f.texture):null}}}return m}function c(m,u){return u===$n?m.mapping=mn:u===ks&&(m.mapping=Nn),m}function o(m){let u=0,p=6;for(let g=0;g<p;g++)m[g]!==void 0&&u++;return u===p}function h(m){let u=m.target;u.removeEventListener("dispose",h);let p=e.get(u);p!==void 0&&(e.delete(u),p.dispose())}function d(m){let u=m.target;u.removeEventListener("dispose",d);let p=t.get(u);p!==void 0&&(t.delete(u),p.dispose())}function b(){e=new WeakMap,t=new WeakMap,a!==null&&(a.dispose(),a=null)}return{get:n,dispose:b}}function mg(i){let e={};function t(a){if(e[a]!==void 0)return e[a];let n=i.getExtension(a);return e[a]=n,n}return{has:function(a){return t(a)!==null},init:function(){t("EXT_color_buffer_float"),t("WEBGL_clip_cull_distance"),t("OES_texture_float_linear"),t("EXT_color_buffer_half_float"),t("WEBGL_multisampled_render_to_texture"),t("WEBGL_render_shared_exponent")},get:function(a){let n=t(a);return n===null&&wa("WebGLRenderer: "+a+" extension not supported."),n}}}function gg(i,e,t,a){let n={},s=new WeakMap,r=new FinalizationRegistry(p=>delete n[p]);function c(p){o(p.target)}function o(p){p.index!==null&&e.remove(p.index);for(let f in p.attributes)e.remove(p.attributes[f]);p.removeEventListener("dispose",c),delete n[p.id],r.unregister(p);let g=s.get(p);g&&(e.remove(g),s.delete(p)),a.releaseStatesOfGeometry(p),p.isInstancedBufferGeometry===!0&&delete p._maxInstanceCount,t.memory.geometries--}function h(p,g){return n[g.id]!==void 0||(g.addEventListener("dispose",c),n[g.id]=new WeakRef(g),r.register(g,g.id,g),t.memory.geometries++),g}function d(p){let g=p.attributes;for(let f in g)e.update(g[f],i.ARRAY_BUFFER)}function b(p){let g=p.index,f=p.attributes.position,l=0;if(f===void 0)return;let y=g!==null?g.count:f.count-1,_=f.count>=65535?fs:ds,x=new _(Math.ceil(y/3)*6,1),M=x.array;if(g!==null){let v=g.array;l=g.version;for(let S=0,E=0;S<y;S+=3){let R=v[S+0],I=v[S+1],N=v[S+2];M[E++]=R,M[E++]=I,M[E++]=I,M[E++]=N,M[E++]=N,M[E++]=R}}else{l=f.version;for(let v=0,S=0;v<y;v+=3){let E=v+0,R=v+1,I=v+2;M[S++]=E,M[S++]=R,M[S++]=R,M[S++]=I,M[S++]=I,M[S++]=E}}x.version=l;let w=s.get(p);w&&e.remove(w),s.set(p,x)}function m(p){let g=s.get(p);if(g){let f=p.index;f!==null&&g.version<f.version&&b(p)}else b(p);return s.get(p)}function u(){for(let p in n){let g=n[p].deref();g!==void 0&&o(g)}}return{get:h,update:d,getWireframeAttribute:m,dispose:u}}function xg(i,e,t){let a;function n(b){a=b}let s,r;function c(b){s=b.type,r=b.bytesPerElement}function o(b,m){i.drawElements(a,m,s,b*r),t.update(m,a,1)}function h(b,m,u){u!==0&&(i.drawElementsInstanced(a,m,s,b*r,u),t.update(m,a,u))}function d(b,m,u){if(u===0)return;e.get("WEBGL_multi_draw").multiDrawElementsWEBGL(a,m,0,s,b,0,u);let g=0;for(let f=0;f<u;f++)g+=m[f];t.update(g,a,1)}this.setMode=n,this.setIndex=c,this.render=o,this.renderInstances=h,this.renderMultiDraw=d}function vg(i){let e={geometries:0,textures:0},t={frame:0,calls:0,triangles:0,points:0,lines:0};function a(s,r,c){switch(t.calls++,r){case i.TRIANGLES:t.triangles+=c*(s/3);break;case i.LINES:t.lines+=c*(s/2);break;case i.LINE_STRIP:t.lines+=c*(s-1);break;case i.LINE_LOOP:t.lines+=c*s;break;case i.POINTS:t.points+=c*s;break;default:He("WebGLInfo: Unknown draw mode:",r);break}}function n(){t.calls=0,t.triangles=0,t.points=0,t.lines=0}return{memory:e,render:t,programs:null,autoReset:!0,reset:n,update:a}}function yg(i,e,t){let a=new WeakMap,n=new at;function s(r,c,o){let h=r.morphTargetInfluences,d=c.morphAttributes.position||c.morphAttributes.normal||c.morphAttributes.color,b=d!==void 0?d.length:0,m=a.get(c);if(m===void 0||m.count!==b){let E=function(){v.dispose(),a.delete(c),c.removeEventListener("dispose",E)};m!==void 0&&m.texture.dispose();let u=c.morphAttributes.position!==void 0,p=c.morphAttributes.normal!==void 0,g=c.morphAttributes.color!==void 0,f=c.morphAttributes.position||[],l=c.morphAttributes.normal||[],y=c.morphAttributes.color||[],_=0;u===!0&&(_=1),p===!0&&(_=2),g===!0&&(_=3);let x=c.attributes.position.count*_,M=1;x>e.maxTextureSize&&(M=Math.ceil(x/e.maxTextureSize),x=e.maxTextureSize);let w=new Float32Array(x*M*4*b),v=new cs(w,x,M,b);v.type=va,v.needsUpdate=!0;let S=_*4;for(let R=0;R<b;R++){let I=f[R],N=l[R],C=y[R],L=x*M*4*R;for(let F=0;F<I.count;F++){let U=F*S;u===!0&&(n.fromBufferAttribute(I,F),w[L+U+0]=n.x,w[L+U+1]=n.y,w[L+U+2]=n.z,w[L+U+3]=0),p===!0&&(n.fromBufferAttribute(N,F),w[L+U+4]=n.x,w[L+U+5]=n.y,w[L+U+6]=n.z,w[L+U+7]=0),g===!0&&(n.fromBufferAttribute(C,F),w[L+U+8]=n.x,w[L+U+9]=n.y,w[L+U+10]=n.z,w[L+U+11]=C.itemSize===4?n.w:1)}}m={count:b,texture:v,size:new se(x,M)},a.set(c,m),c.addEventListener("dispose",E)}if(r.isInstancedMesh===!0&&r.morphTexture!==null)o.getUniforms().setValue(i,"morphTexture",r.morphTexture,t);else{let u=0;for(let g=0;g<h.length;g++)u+=h[g];let p=c.morphTargetsRelative?1:1-u;o.getUniforms().setValue(i,"morphTargetBaseInfluence",p),o.getUniforms().setValue(i,"morphTargetInfluences",h)}o.getUniforms().setValue(i,"morphTargetsTexture",m.texture,t),o.getUniforms().setValue(i,"morphTargetsTextureSize",m.size)}return{update:s}}function Mg(i,e,t,a,n){let s=new WeakMap;function r(h){let d=n.render.frame,b=h.geometry,m=e.get(h,b);if(s.get(m)!==d&&(e.update(m),s.set(m,d)),h.isInstancedMesh&&(h.hasEventListener("dispose",o)===!1&&h.addEventListener("dispose",o),s.get(h)!==d&&(t.update(h.instanceMatrix,i.ARRAY_BUFFER),h.instanceColor!==null&&t.update(h.instanceColor,i.ARRAY_BUFFER),s.set(h,d))),h.isSkinnedMesh){let u=h.skeleton;s.get(u)!==d&&(u.update(),s.set(u,d))}return m}function c(){s=new WeakMap}function o(h){let d=h.target;d.removeEventListener("dispose",o),a.releaseStatesOfObject(d),t.remove(d.instanceMatrix),d.instanceColor!==null&&t.remove(d.instanceColor)}return{update:r,dispose:c}}var _g={[_h]:"LINEAR_TONE_MAPPING",[wh]:"REINHARD_TONE_MAPPING",[Sh]:"CINEON_TONE_MAPPING",[Ah]:"ACES_FILMIC_TONE_MAPPING",[Th]:"AGX_TONE_MAPPING",[Rh]:"NEUTRAL_TONE_MAPPING",[Eh]:"CUSTOM_TONE_MAPPING"};function wg(i,e,t,a,n,s){let r=new Jt(e,t,{type:i,depthBuffer:n,stencilBuffer:s,samples:a?4:0,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,resolveDepthBuffer:!1,resolveStencilBuffer:!1}),c=null,o=null,h=null,d=new yt;d.setAttribute("position",new Ue([-1,3,0,-1,-1,0,3,-1,0],3)),d.setAttribute("uv",new Ue([0,2,0,0,2,0],2));let b=new Xr({uniforms:{tDiffuse:{value:null}},vertexShader:`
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
			}`,depthTest:!1,depthWrite:!1}),m=new lt(d,b),u=new Qn(-1,1,1,-1,0,1),p=null,g=null,f=!1,l,y=null,_=[],x=!1,M=performance.now();this.setSize=function(w,v){r.setSize(w,v),c!==null&&c.setSize(w,v),o!==null&&o.setSize(w,v);for(let S=0;S<_.length;S++){let E=_[S];E.setSize&&E.setSize(w,v)}},this.setEffects=function(w){_=w,x=_.length>0&&_[0].isRenderPass===!0;let v=r.width,S=r.height;_.length>0&&c===null&&(c=new Jt(v,S,{type:ha,depthBuffer:!1,stencilBuffer:!1}),o=new Jt(v,S,{type:ha,depthBuffer:!1,stencilBuffer:!1}));let E=n===!0&&_.some(R=>R.needsDepthTexture===!0);E!==(r.depthTexture!==null)&&(E===!0&&h===null&&(h=new La(v,S),s===!0&&(h.format=$a,h.type=ei)),r.dispose(),r.depthTexture=E?h:null,r.resolveDepthBuffer=E,r.storeMultisampledDepthBuffer=E);for(let R=0;R<_.length;R++){let I=_[R];I.setSize&&I.setSize(v,S),E&&I.needsDepthTexture===!0&&I.setDepthTexture&&I.setDepthTexture(h)}},this.begin=function(w,v){if(f||w.toneMapping===Ea&&_.length===0)return!1;if(y=v,v!==null){let S=v.width,E=v.height;(r.width!==S||r.height!==E)&&this.setSize(S,E)}return x===!1&&w.setRenderTarget(r),l=w.toneMapping,w.toneMapping=Ea,!0},this.hasRenderPass=function(){return x},this.end=function(w){w.toneMapping=l,f=!0;let v=performance.now(),S=(v-M)/1e3;M=v;let E=r,R=c;for(let I=0;I<_.length;I++){let N=_[I];N.enabled!==!1&&(N.render(w,R,E,S),N.needsSwap!==!1&&(E=R,R=R===c?o:c))}if(p!==w.outputColorSpace||g!==w.toneMapping){p=w.outputColorSpace,g=w.toneMapping,b.defines={},ct.getTransfer(p)===bt&&(b.defines.SRGB_TRANSFER="");let I=_g[g];I&&(b.defines[I]=""),b.needsUpdate=!0}b.uniforms.tDiffuse.value=E.texture,w.setRenderTarget(y),w.render(m,u),y=null,f=!1},this.isCompositing=function(){return f},this.dispose=function(){r.dispose(),c!==null&&c.dispose(),o!==null&&o.dispose(),h!==null&&h.dispose(),d.dispose(),b.dispose()}}var gf=new Ut,xf=new La(1,1),vf=new ps(1),yf=new cs,Mf=new zr,_f=new bs,Kd=[],Yd=[],Zd=new Float32Array(16),Qd=new Float32Array(9),$d=new Float32Array(4);function Hi(i,e,t){let a=i[0];if(a<=0||a>0)return i;let n=e*t,s=Kd[n];if(s===void 0&&(s=new Float32Array(n),Kd[n]=s),e!==0){a.toArray(s,0);for(let r=1,c=0;r!==e;++r)c+=t,i[r].toArray(s,c)}return s}function jt(i,e){if(i.length!==e.length)return!1;for(let t=0,a=i.length;t<a;t++)if(i[t]!==e[t])return!1;return!0}function Gt(i,e){for(let t=0,a=e.length;t<a;t++)i[t]=e[t]}function nc(i,e){let t=Yd[e];t===void 0&&(t=new Int32Array(e),Yd[e]=t);for(let a=0;a!==e;++a)t[a]=i.allocateTextureUnit();return t}function Sg(i,e){let t=this.cache;t[0]!==e&&(i.uniform1f(this.addr,e),t[0]=e)}function Ag(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2f(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(jt(t,e))return;i.uniform2fv(this.addr,e),Gt(t,e)}}function Eg(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3f(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else if(e.r!==void 0)(t[0]!==e.r||t[1]!==e.g||t[2]!==e.b)&&(i.uniform3f(this.addr,e.r,e.g,e.b),t[0]=e.r,t[1]=e.g,t[2]=e.b);else{if(jt(t,e))return;i.uniform3fv(this.addr,e),Gt(t,e)}}function Tg(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4f(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(jt(t,e))return;i.uniform4fv(this.addr,e),Gt(t,e)}}function Rg(i,e){let t=this.cache,a=e.elements;if(a===void 0){if(jt(t,e))return;i.uniformMatrix2fv(this.addr,!1,e),Gt(t,e)}else{if(jt(t,a))return;$d.set(a),i.uniformMatrix2fv(this.addr,!1,$d),Gt(t,a)}}function Ig(i,e){let t=this.cache,a=e.elements;if(a===void 0){if(jt(t,e))return;i.uniformMatrix3fv(this.addr,!1,e),Gt(t,e)}else{if(jt(t,a))return;Qd.set(a),i.uniformMatrix3fv(this.addr,!1,Qd),Gt(t,a)}}function Cg(i,e){let t=this.cache,a=e.elements;if(a===void 0){if(jt(t,e))return;i.uniformMatrix4fv(this.addr,!1,e),Gt(t,e)}else{if(jt(t,a))return;Zd.set(a),i.uniformMatrix4fv(this.addr,!1,Zd),Gt(t,a)}}function kg(i,e){let t=this.cache;e=Number(e),t[0]!==e&&(i.uniform1i(this.addr,e),t[0]=e)}function Pg(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2i(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(jt(t,e))return;i.uniform2iv(this.addr,e),Gt(t,e)}}function Ng(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3i(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else{if(jt(t,e))return;i.uniform3iv(this.addr,e),Gt(t,e)}}function Fg(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4i(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(jt(t,e))return;i.uniform4iv(this.addr,e),Gt(t,e)}}function Dg(i,e){let t=this.cache;t[0]!==e&&(i.uniform1ui(this.addr,e),t[0]=e)}function Lg(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2ui(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(jt(t,e))return;i.uniform2uiv(this.addr,e),Gt(t,e)}}function zg(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3ui(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else{if(jt(t,e))return;i.uniform3uiv(this.addr,e),Gt(t,e)}}function Ug(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4ui(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(jt(t,e))return;i.uniform4uiv(this.addr,e),Gt(t,e)}}function ic(i){return i.version===0&&(i.compareFunction=Uh,i.needsUpdate=!0),i}function Og(i,e,t){let a=this.cache,n=t.allocateTextureUnit();a[0]!==n&&(i.uniform1i(this.addr,n),a[0]=n);let s;this.type===i.SAMPLER_2D_SHADOW?s=ic(xf):s=gf,t.setTexture2D(e||s,n)}function Bg(i,e,t){let a=this.cache,n=t.allocateTextureUnit();a[0]!==n&&(i.uniform1i(this.addr,n),a[0]=n),t.setTexture3D(e||Mf,n)}function jg(i,e,t){let a=this.cache,n=t.allocateTextureUnit();a[0]!==n&&(i.uniform1i(this.addr,n),a[0]=n);let s;this.type===i.SAMPLER_CUBE_SHADOW?s=ic(vf):s=_f,t.setTextureCube(e||s,n)}function Gg(i,e,t){let a=this.cache,n=t.allocateTextureUnit();a[0]!==n&&(i.uniform1i(this.addr,n),a[0]=n),t.setTexture2DArray(e||yf,n)}function Hg(i){switch(i){case 5126:return Sg;case 35664:return Ag;case 35665:return Eg;case 35666:return Tg;case 35674:return Rg;case 35675:return Ig;case 35676:return Cg;case 5124:case 35670:return kg;case 35667:case 35671:return Pg;case 35668:case 35672:return Ng;case 35669:case 35673:return Fg;case 5125:return Dg;case 36294:return Lg;case 36295:return zg;case 36296:return Ug;case 35678:case 36198:case 36298:case 36306:case 35682:return Og;case 35679:case 36299:case 36307:return Bg;case 35680:case 36300:case 36308:case 36293:return jg;case 36289:case 36303:case 36311:case 36292:return Gg}}function Vg(i,e){i.uniform1fv(this.addr,e)}function Wg(i,e){let t=Hi(e,this.size,2);i.uniform2fv(this.addr,t)}function qg(i,e){let t=Hi(e,this.size,3);i.uniform3fv(this.addr,t)}function Xg(i,e){let t=Hi(e,this.size,4);i.uniform4fv(this.addr,t)}function Jg(i,e){let t=Hi(e,this.size,4);i.uniformMatrix2fv(this.addr,!1,t)}function Kg(i,e){let t=Hi(e,this.size,9);i.uniformMatrix3fv(this.addr,!1,t)}function Yg(i,e){let t=Hi(e,this.size,16);i.uniformMatrix4fv(this.addr,!1,t)}function Zg(i,e){i.uniform1iv(this.addr,e)}function Qg(i,e){i.uniform2iv(this.addr,e)}function $g(i,e){i.uniform3iv(this.addr,e)}function e0(i,e){i.uniform4iv(this.addr,e)}function t0(i,e){i.uniform1uiv(this.addr,e)}function a0(i,e){i.uniform2uiv(this.addr,e)}function n0(i,e){i.uniform3uiv(this.addr,e)}function i0(i,e){i.uniform4uiv(this.addr,e)}function s0(i,e,t){let a=this.cache,n=e.length,s=nc(t,n);jt(a,s)||(i.uniform1iv(this.addr,s),Gt(a,s));let r;this.type===i.SAMPLER_2D_SHADOW?r=ic(xf):r=gf;for(let c=0;c!==n;++c)t.setTexture2D(e[c]||r,s[c])}function r0(i,e,t){let a=this.cache,n=e.length,s=nc(t,n);jt(a,s)||(i.uniform1iv(this.addr,s),Gt(a,s));for(let r=0;r!==n;++r)t.setTexture3D(e[r]||Mf,s[r])}function o0(i,e,t){let a=this.cache,n=e.length,s=nc(t,n);jt(a,s)||(i.uniform1iv(this.addr,s),Gt(a,s));let r;this.type===i.SAMPLER_CUBE_SHADOW?r=ic(vf):r=_f;for(let c=0;c!==n;++c)t.setTextureCube(e[c]||r,s[c])}function c0(i,e,t){let a=this.cache,n=e.length,s=nc(t,n);jt(a,s)||(i.uniform1iv(this.addr,s),Gt(a,s));for(let r=0;r!==n;++r)t.setTexture2DArray(e[r]||yf,s[r])}function h0(i){switch(i){case 5126:return Vg;case 35664:return Wg;case 35665:return qg;case 35666:return Xg;case 35674:return Jg;case 35675:return Kg;case 35676:return Yg;case 5124:case 35670:return Zg;case 35667:case 35671:return Qg;case 35668:case 35672:return $g;case 35669:case 35673:return e0;case 5125:return t0;case 36294:return a0;case 36295:return n0;case 36296:return i0;case 35678:case 36198:case 36298:case 36306:case 35682:return s0;case 35679:case 36299:case 36307:return r0;case 35680:case 36300:case 36308:case 36293:return o0;case 36289:case 36303:case 36311:case 36292:return c0}}var Kh=class{constructor(e,t,a){this.id=e,this.addr=a,this.cache=[],this.type=t.type,this.setValue=Hg(t.type)}},Yh=class{constructor(e,t,a){this.id=e,this.addr=a,this.cache=[],this.type=t.type,this.size=t.size,this.setValue=h0(t.type)}},Zh=class{constructor(e){this.id=e,this.seq=[],this.map={}}setValue(e,t,a){let n=this.seq;for(let s=0,r=n.length;s!==r;++s){let c=n[s];c.setValue(e,t[c.id],a)}}},qh=/(\w+)(\])?(\[|\.)?/g;function ef(i,e){i.seq.push(e),i.map[e.id]=e}function l0(i,e,t){let a=i.name,n=a.length;for(qh.lastIndex=0;;){let s=qh.exec(a),r=qh.lastIndex,c=s[1],o=s[2]==="]",h=s[3];if(o&&(c=c|0),h===void 0||h==="["&&r+2===n){ef(t,h===void 0?new Kh(c,i,e):new Yh(c,i,e));break}else{let b=t.map[c];b===void 0&&(b=new Zh(c),ef(t,b)),t=b}}}var Bi=class{constructor(e,t){this.seq=[],this.map={};let a=e.getProgramParameter(t,e.ACTIVE_UNIFORMS);for(let r=0;r<a;++r){let c=e.getActiveUniform(t,r),o=e.getUniformLocation(t,c.name);l0(c,o,this)}let n=[],s=[];for(let r of this.seq)r.type===e.SAMPLER_2D_SHADOW||r.type===e.SAMPLER_CUBE_SHADOW||r.type===e.SAMPLER_2D_ARRAY_SHADOW?n.push(r):s.push(r);n.length>0&&(this.seq=n.concat(s))}setValue(e,t,a,n){let s=this.map[t];s!==void 0&&s.setValue(e,a,n)}setOptional(e,t,a){let n=t[a];n!==void 0&&this.setValue(e,a,n)}static upload(e,t,a,n){for(let s=0,r=t.length;s!==r;++s){let c=t[s],o=a[c.id];o.needsUpdate!==!1&&c.setValue(e,o.value,n)}}static seqWithValue(e,t){let a=[];for(let n=0,s=e.length;n!==s;++n){let r=e[n];r.id in t&&a.push(r)}return a}};function tf(i,e,t){let a=i.createShader(e);return i.shaderSource(a,t),i.compileShader(a),a}var d0=37297,f0=0;function u0(i,e){let t=i.split(`
`),a=[],n=Math.max(e-6,0),s=Math.min(e+6,t.length);for(let r=n;r<s;r++){let c=r+1;a.push(`${c===e?">":" "} ${c}: ${t[r]}`)}return a.join(`
`)}var af=new Ye;function b0(i){ct._getMatrix(af,ct.workingColorSpace,i);let e=`mat3( ${af.elements.map(t=>t.toFixed(4))} )`;switch(ct.getTransfer(i)){case rs:return[e,"LinearTransferOETF"];case bt:return[e,"sRGBTransferOETF"];default:return We("WebGLProgram: Unsupported color space: ",i),[e,"LinearTransferOETF"]}}function nf(i,e,t){let a=i.getShaderParameter(e,i.COMPILE_STATUS),s=(i.getShaderInfoLog(e)||"").trim();if(a&&s==="")return"";let r=/ERROR: 0:(\d+)/.exec(s);if(r){let c=parseInt(r[1]);return t.toUpperCase()+`

`+s+`

`+u0(i.getShaderSource(e),c)}else return s}function p0(i,e){let t=b0(e);return[`vec4 ${i}( vec4 value ) {`,`	return ${t[1]}( vec4( ${t[0]} * value.rgb, value.a ) );`,"}"].join(`
`)}var m0={[_h]:"Linear",[wh]:"Reinhard",[Sh]:"Cineon",[Ah]:"ACESFilmic",[Th]:"AgX",[Rh]:"Neutral",[Eh]:"Custom"};function g0(i,e){let t=m0[e];return t===void 0?(We("WebGLProgram: Unsupported toneMapping:",e),"vec3 "+i+"( vec3 color ) { return LinearToneMapping( color ); }"):"vec3 "+i+"( vec3 color ) { return "+t+"ToneMapping( color ); }"}var $o=new O;function x0(){ct.getLuminanceCoefficients($o);let i=$o.x.toFixed(4),e=$o.y.toFixed(4),t=$o.z.toFixed(4);return["float luminance( const in vec3 rgb ) {",`	const vec3 weights = vec3( ${i}, ${e}, ${t} );`,"	return dot( weights, rgb );","}"].join(`
`)}function v0(i){return[i.extensionClipCullDistance?"#extension GL_ANGLE_clip_cull_distance : require":"",i.extensionMultiDraw?"#extension GL_ANGLE_multi_draw : require":""].filter(Bs).join(`
`)}function y0(i){let e=[];for(let t in i){let a=i[t];a!==!1&&e.push("#define "+t+" "+a)}return e.join(`
`)}function M0(i,e){let t={},a=i.getProgramParameter(e,i.ACTIVE_ATTRIBUTES);for(let n=0;n<a;n++){let s=i.getActiveAttrib(e,n),r=s.name,c=1;s.type===i.FLOAT_MAT2&&(c=2),s.type===i.FLOAT_MAT3&&(c=3),s.type===i.FLOAT_MAT4&&(c=4),t[r]={type:s.type,location:i.getAttribLocation(e,r),locationSize:c}}return t}function Bs(i){return i!==""}function sf(i,e){let t=e.numSpotLightShadows+e.numSpotLightMaps-e.numSpotLightShadowsWithMaps;return i.replace(/NUM_SUN_LIGHTS/g,e.numSunLights).replace(/NUM_DIR_LIGHTS/g,e.numDirLights).replace(/NUM_SPOT_LIGHTS/g,e.numSpotLights).replace(/NUM_SPOT_LIGHT_MAPS/g,e.numSpotLightMaps).replace(/NUM_SPOT_LIGHT_COORDS/g,t).replace(/NUM_RECT_AREA_LIGHTS/g,e.numRectAreaLights).replace(/NUM_POINT_LIGHTS/g,e.numPointLights).replace(/NUM_HEMI_LIGHTS/g,e.numHemiLights).replace(/NUM_SUN_LIGHT_SHADOWS/g,e.numSunLightShadows).replace(/NUM_DIR_LIGHT_SHADOWS/g,e.numDirLightShadows).replace(/NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS/g,e.numSpotLightShadowsWithMaps).replace(/NUM_SPOT_LIGHT_SHADOWS/g,e.numSpotLightShadows).replace(/NUM_POINT_LIGHT_SHADOWS/g,e.numPointLightShadows).replace(/NUM_LIGHT_PROBE_GRIDS/g,e.numLightProbeGrids)}function rf(i,e){return i.replace(/NUM_CLIPPING_PLANES/g,e.numClippingPlanes).replace(/UNION_CLIPPING_PLANES/g,e.numClippingPlanes-e.numClipIntersection)}var _0=/^[ \t]*#include +<([\w\d./]+)>/gm;function Qh(i){return i.replace(_0,w0)}function w0(i,e){let t=Qe[e];if(t===void 0)throw new Error("THREE.WebGLProgram: Can not resolve #include <"+e+">");return Qh(t)}var S0=/#pragma unroll_loop_start\s+for\s*\(\s*int\s+i\s*=\s*(\d+)\s*;\s*i\s*<\s*(\d+)\s*;\s*i\s*\+\+\s*\)\s*{([\s\S]+?)}\s+#pragma unroll_loop_end/g;function of(i){return i.replace(S0,A0)}function A0(i,e,t,a){let n="";for(let s=parseInt(e);s<parseInt(t);s++)n+=a.replace(/\[\s*i\s*\]/g,"[ "+s+" ]").replace(/UNROLLED_LOOP_INDEX/g,s);return n}function cf(i){let e=`precision ${i.precision} float;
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
#define LOW_PRECISION`),e}var E0={[Rs]:"SHADOWMAP_TYPE_PCF",[Di]:"SHADOWMAP_TYPE_VSM"};function T0(i){return E0[i.shadowMapType]||"SHADOWMAP_TYPE_BASIC"}var R0={[Nn]:"ENVMAP_MODE_REFRACTION"};function I0(i){return i.envMap===!1?"ENVMAP_MODE_REFLECTION":R0[i.envMapMode]||"ENVMAP_MODE_REFLECTION"}var C0={[Mh]:"ENVMAP_BLENDING_MULTIPLY",[Md]:"ENVMAP_BLENDING_MIX",[_d]:"ENVMAP_BLENDING_ADD"};function k0(i){return i.envMap===!1?"ENVMAP_BLENDING_NONE":C0[i.combine]||"ENVMAP_BLENDING_NONE"}function P0(i,e,t,a){let n=i.getContext(),s=t.defines,r=t.vertexShader,c=t.fragmentShader,o=T0(t),h=t.envMapPMREM===!0?"ENVMAP_TYPE_PMREM":"ENVMAP_TYPE_CUBE",d=I0(t),b=k0(t),m=v0(t),u=y0(s),p=n.createProgram(),g,f,l=t.glslVersion?"#version "+t.glslVersion+`
`:"";t.isRawShaderMaterial?(g=["#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,u].filter(Bs).join(`
`),g.length>0&&(g+=`
`),f=["#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,u].filter(Bs).join(`
`),f.length>0&&(f+=`
`)):(g=[cf(t),"#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,u,t.extensionClipCullDistance?"#define USE_CLIP_DISTANCE":"",t.batching?"#define USE_BATCHING":"",t.batchingColor?"#define USE_BATCHING_COLOR":"",t.instancing?"#define USE_INSTANCING":"",t.instancingColor?"#define USE_INSTANCING_COLOR":"",t.instancingMorph?"#define USE_INSTANCING_MORPH":"",t.useFog&&t.fog?"#define USE_FOG":"",t.useFog&&t.fogExp2?"#define FOG_EXP2":"",t.map?"#define USE_MAP":"",t.envMap?"#define USE_ENVMAP":"",t.envMap?"#define "+d:"",t.lightMap?"#define USE_LIGHTMAP":"",t.aoMap?"#define USE_AOMAP":"",t.bumpMap?"#define USE_BUMPMAP":"",t.normalMap?"#define USE_NORMALMAP":"",t.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",t.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",t.displacementMap?"#define USE_DISPLACEMENTMAP":"",t.emissiveMap?"#define USE_EMISSIVEMAP":"",t.anisotropy?"#define USE_ANISOTROPY":"",t.anisotropyMap?"#define USE_ANISOTROPYMAP":"",t.clearcoatMap?"#define USE_CLEARCOATMAP":"",t.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",t.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",t.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",t.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",t.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",t.specularMap?"#define USE_SPECULARMAP":"",t.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",t.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",t.roughnessMap?"#define USE_ROUGHNESSMAP":"",t.metalnessMap?"#define USE_METALNESSMAP":"",t.alphaMap?"#define USE_ALPHAMAP":"",t.alphaHash?"#define USE_ALPHAHASH":"",t.transmission?"#define USE_TRANSMISSION":"",t.transmissionMap?"#define USE_TRANSMISSIONMAP":"",t.thicknessMap?"#define USE_THICKNESSMAP":"",t.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",t.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",t.mapUv?"#define MAP_UV "+t.mapUv:"",t.alphaMapUv?"#define ALPHAMAP_UV "+t.alphaMapUv:"",t.lightMapUv?"#define LIGHTMAP_UV "+t.lightMapUv:"",t.aoMapUv?"#define AOMAP_UV "+t.aoMapUv:"",t.emissiveMapUv?"#define EMISSIVEMAP_UV "+t.emissiveMapUv:"",t.bumpMapUv?"#define BUMPMAP_UV "+t.bumpMapUv:"",t.normalMapUv?"#define NORMALMAP_UV "+t.normalMapUv:"",t.displacementMapUv?"#define DISPLACEMENTMAP_UV "+t.displacementMapUv:"",t.metalnessMapUv?"#define METALNESSMAP_UV "+t.metalnessMapUv:"",t.roughnessMapUv?"#define ROUGHNESSMAP_UV "+t.roughnessMapUv:"",t.anisotropyMapUv?"#define ANISOTROPYMAP_UV "+t.anisotropyMapUv:"",t.clearcoatMapUv?"#define CLEARCOATMAP_UV "+t.clearcoatMapUv:"",t.clearcoatNormalMapUv?"#define CLEARCOAT_NORMALMAP_UV "+t.clearcoatNormalMapUv:"",t.clearcoatRoughnessMapUv?"#define CLEARCOAT_ROUGHNESSMAP_UV "+t.clearcoatRoughnessMapUv:"",t.diffuseRoughnessMapUv?"#define DIFFUSE_ROUGHNESSMAP_UV "+t.diffuseRoughnessMapUv:"",t.iridescenceMapUv?"#define IRIDESCENCEMAP_UV "+t.iridescenceMapUv:"",t.iridescenceThicknessMapUv?"#define IRIDESCENCE_THICKNESSMAP_UV "+t.iridescenceThicknessMapUv:"",t.sheenColorMapUv?"#define SHEEN_COLORMAP_UV "+t.sheenColorMapUv:"",t.sheenRoughnessMapUv?"#define SHEEN_ROUGHNESSMAP_UV "+t.sheenRoughnessMapUv:"",t.specularMapUv?"#define SPECULARMAP_UV "+t.specularMapUv:"",t.specularColorMapUv?"#define SPECULAR_COLORMAP_UV "+t.specularColorMapUv:"",t.specularIntensityMapUv?"#define SPECULAR_INTENSITYMAP_UV "+t.specularIntensityMapUv:"",t.transmissionMapUv?"#define TRANSMISSIONMAP_UV "+t.transmissionMapUv:"",t.thicknessMapUv?"#define THICKNESSMAP_UV "+t.thicknessMapUv:"",t.vertexTangents&&t.flatShading===!1?"#define USE_TANGENT":"",t.vertexNormals?"#define HAS_NORMAL":"",t.vertexColors?"#define USE_COLOR":"",t.vertexAlphas?"#define USE_COLOR_ALPHA":"",t.vertexUv1s?"#define USE_UV1":"",t.vertexUv2s?"#define USE_UV2":"",t.vertexUv3s?"#define USE_UV3":"",t.pointsUvs?"#define USE_POINTS_UV":"",t.flatShading?"#define FLAT_SHADED":"",t.skinning?"#define USE_SKINNING":"",t.morphTargets?"#define USE_MORPHTARGETS":"",t.morphNormals&&t.flatShading===!1?"#define USE_MORPHNORMALS":"",t.morphColors?"#define USE_MORPHCOLORS":"",t.morphTargetsCount>0?"#define MORPHTARGETS_TEXTURE_STRIDE "+t.morphTextureStride:"",t.morphTargetsCount>0?"#define MORPHTARGETS_COUNT "+t.morphTargetsCount:"",t.doubleSided?"#define DOUBLE_SIDED":"",t.flipSided?"#define FLIP_SIDED":"",t.shadowMapEnabled?"#define USE_SHADOWMAP":"",t.shadowMapEnabled?"#define "+o:"",t.sizeAttenuation?"#define USE_SIZEATTENUATION":"",t.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",t.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 modelMatrix;","uniform mat4 modelViewMatrix;","uniform mat4 projectionMatrix;","uniform mat4 viewMatrix;","uniform mat3 normalMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;","#ifdef USE_INSTANCING","	attribute mat4 instanceMatrix;","#endif","#ifdef USE_INSTANCING_COLOR","	attribute vec3 instanceColor;","#endif","#ifdef USE_INSTANCING_MORPH","	uniform sampler2D morphTexture;","#endif","attribute vec3 position;","attribute vec3 normal;","attribute vec2 uv;","#ifdef USE_UV1","	attribute vec2 uv1;","#endif","#ifdef USE_UV2","	attribute vec2 uv2;","#endif","#ifdef USE_UV3","	attribute vec2 uv3;","#endif","#ifdef USE_TANGENT","	attribute vec4 tangent;","#endif","#if defined( USE_COLOR_ALPHA )","	attribute vec4 color;","#elif defined( USE_COLOR )","	attribute vec3 color;","#endif","#ifdef USE_SKINNING","	attribute vec4 skinIndex;","	attribute vec4 skinWeight;","#endif",`
`].filter(Bs).join(`
`),f=[cf(t),"#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,u,t.useFog&&t.fog?"#define USE_FOG":"",t.useFog&&t.fogExp2?"#define FOG_EXP2":"",t.alphaToCoverage?"#define ALPHA_TO_COVERAGE":"",t.map?"#define USE_MAP":"",t.matcap?"#define USE_MATCAP":"",t.envMap?"#define USE_ENVMAP":"",t.envMap?"#define "+h:"",t.envMap?"#define "+d:"",t.envMap?"#define "+b:"",t.envMapPMREM?"#define ENVMAP_MAX_LOD "+t.envMapMaxLod+".0":"",t.envMapPMREM?"#define ENVMAP_SIZE "+t.envMapSize+".0":"",t.lightMap?"#define USE_LIGHTMAP":"",t.aoMap?"#define USE_AOMAP":"",t.bumpMap?"#define USE_BUMPMAP":"",t.normalMap?"#define USE_NORMALMAP":"",t.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",t.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",t.packedNormalMap?"#define USE_PACKED_NORMALMAP":"",t.emissiveMap?"#define USE_EMISSIVEMAP":"",t.anisotropy?"#define USE_ANISOTROPY":"",t.anisotropyMap?"#define USE_ANISOTROPYMAP":"",t.clearcoat?"#define USE_CLEARCOAT":"",t.clearcoatMap?"#define USE_CLEARCOATMAP":"",t.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",t.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",t.diffuseRoughness?"#define USE_DIFFUSE_ROUGHNESS":"",t.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",t.dispersion?"#define USE_DISPERSION":"",t.retroreflection?"#define USE_RETROREFLECTION":"",t.iridescence?"#define USE_IRIDESCENCE":"",t.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",t.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",t.specularMap?"#define USE_SPECULARMAP":"",t.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",t.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",t.roughnessMap?"#define USE_ROUGHNESSMAP":"",t.metalnessMap?"#define USE_METALNESSMAP":"",t.alphaMap?"#define USE_ALPHAMAP":"",t.alphaTest?"#define USE_ALPHATEST":"",t.alphaHash?"#define USE_ALPHAHASH":"",t.sheen?"#define USE_SHEEN":"",t.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",t.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",t.transmission?"#define USE_TRANSMISSION":"",t.transmissionMap?"#define USE_TRANSMISSIONMAP":"",t.thicknessMap?"#define USE_THICKNESSMAP":"",t.vertexTangents&&t.flatShading===!1?"#define USE_TANGENT":"",t.vertexColors||t.instancingColor?"#define USE_COLOR":"",t.vertexAlphas||t.batchingColor?"#define USE_COLOR_ALPHA":"",t.vertexUv1s?"#define USE_UV1":"",t.vertexUv2s?"#define USE_UV2":"",t.vertexUv3s?"#define USE_UV3":"",t.pointsUvs?"#define USE_POINTS_UV":"",t.gradientMap?"#define USE_GRADIENTMAP":"",t.flatShading?"#define FLAT_SHADED":"",t.doubleSided?"#define DOUBLE_SIDED":"",t.flipSided?"#define FLIP_SIDED":"",t.shadowMapEnabled?"#define USE_SHADOWMAP":"",t.shadowMapEnabled?"#define "+o:"",t.premultipliedAlpha?"#define PREMULTIPLIED_ALPHA":"",t.decodeVideoTexture?"#define DECODE_VIDEO_TEXTURE":"",t.decodeVideoTextureEmissive?"#define DECODE_VIDEO_TEXTURE_EMISSIVE":"",t.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",t.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 viewMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;",t.toneMapping!==Ea?"#define TONE_MAPPING":"",t.toneMapping!==Ea?Qe.tonemapping_pars_fragment:"",t.toneMapping!==Ea?g0("toneMapping",t.toneMapping):"",t.dithering?"#define DITHERING":"",t.opaque?"#define OPAQUE":"",Qe.colorspace_pars_fragment,p0("linearToOutputTexel",t.outputColorSpace),x0(),t.useDepthPacking?"#define DEPTH_PACKING "+t.depthPacking:"",`
`].filter(Bs).join(`
`)),r=Qh(r),r=sf(r,t),r=rf(r,t),c=Qh(c),c=sf(c,t),c=rf(c,t),r=of(r),c=of(c),t.isRawShaderMaterial!==!0&&(l=`#version 300 es
`,g=[m,"#define attribute in","#define varying out","#define texture2D texture"].join(`
`)+`
`+g,f=["#define varying in",t.glslVersion===za?"":"layout(location = 0) out highp vec4 pc_fragColor;",t.glslVersion===za?"":"#define gl_FragColor pc_fragColor","#define gl_FragDepthEXT gl_FragDepth","#define texture2D texture","#define textureCube texture","#define texture2DProj textureProj","#define texture2DLodEXT textureLod","#define texture2DProjLodEXT textureProjLod","#define textureCubeLodEXT textureLod","#define texture2DGradEXT textureGrad","#define texture2DProjGradEXT textureProjGrad","#define textureCubeGradEXT textureGrad"].join(`
`)+`
`+f);let y=l+g+r,_=l+f+c,x=tf(n,n.VERTEX_SHADER,y),M=tf(n,n.FRAGMENT_SHADER,_);n.attachShader(p,x),n.attachShader(p,M),t.index0AttributeName!==void 0?n.bindAttribLocation(p,0,t.index0AttributeName):t.hasPositionAttribute===!0&&n.bindAttribLocation(p,0,"position"),n.linkProgram(p);function w(R){if(i.debug.checkShaderErrors){let I=n.getProgramInfoLog(p)||"",N=n.getShaderInfoLog(x)||"",C=n.getShaderInfoLog(M)||"",L=I.trim(),F=N.trim(),U=C.trim(),D=!0,H=!0;if(n.getProgramParameter(p,n.LINK_STATUS)===!1)if(D=!1,typeof i.debug.onShaderError=="function")i.debug.onShaderError(n,p,x,M);else{let G=nf(n,x,"vertex"),V=nf(n,M,"fragment");He("WebGLProgram: Shader Error "+n.getError()+" - VALIDATE_STATUS "+n.getProgramParameter(p,n.VALIDATE_STATUS)+`

Material Name: `+R.name+`
Material Type: `+R.type+`

Program Info Log: `+L+`
`+G+`
`+V)}else L!==""?We("WebGLProgram: Program Info Log:",L):(F===""||U==="")&&(H=!1);H&&(R.diagnostics={runnable:D,programLog:L,vertexShader:{log:F,prefix:g},fragmentShader:{log:U,prefix:f}})}n.deleteShader(x),n.deleteShader(M),v=new Bi(n,p),S=M0(n,p)}let v;this.getUniforms=function(){return v===void 0&&w(this),v};let S;this.getAttributes=function(){return S===void 0&&w(this),S};let E=t.rendererExtensionParallelShaderCompile===!1;return this.isReady=function(){return E===!1&&(E=n.getProgramParameter(p,d0)),E},this.destroy=function(){a.releaseStatesOfProgram(this),n.deleteProgram(p),this.program=void 0},this.type=t.shaderType,this.name=t.shaderName,this.id=f0++,this.cacheKey=e,this.usedTimes=1,this.program=p,this.vertexShader=x,this.fragmentShader=M,this}var N0=0,$h=class{constructor(){this.shaderCache=new Map,this.materialCache=new Map}update(e,t,a){let n=this._getShaderCacheForMaterial(e);return n.has(t)===!1&&(n.add(t),t.usedTimes++),n.has(a)===!1&&(n.add(a),a.usedTimes++),this}remove(e){let t=this.materialCache.get(e);for(let a of t)a.usedTimes--,a.usedTimes===0&&this.shaderCache.delete(a.code);return this.materialCache.delete(e),this}getVertexShaderStage(e){return this._getShaderStage(e.vertexShader)}getFragmentShaderStage(e){return this._getShaderStage(e.fragmentShader)}dispose(){this.shaderCache.clear(),this.materialCache.clear()}_getShaderCacheForMaterial(e){let t=this.materialCache,a=t.get(e);return a===void 0&&(a=new Set,t.set(e,a)),a}_getShaderStage(e){let t=this.shaderCache,a=t.get(e);return a===void 0&&(a=new el(e),t.set(e,a)),a}},el=class{constructor(e){this.id=N0++,this.code=e,this.usedTimes=0}};function F0(i){return i===Fn||i===Ls||i===zs}function D0(i,e,t,a,n,s){let r=new hs,c=new $h,o=new Set,h=[],d=new Map,b=a.logarithmicDepthBuffer,m={MeshDepthMaterial:"depth",MeshDistanceMaterial:"distance",MeshNormalMaterial:"normal",MeshBasicMaterial:"basic",MeshLambertMaterial:"lambert",MeshPhongMaterial:"phong",MeshToonMaterial:"toon",MeshStandardMaterial:"physical",MeshPhysicalMaterial:"physical",MeshMatcapMaterial:"matcap",LineBasicMaterial:"basic",LineDashedMaterial:"dashed",PointsMaterial:"points",ShadowMaterial:"shadow",SpriteMaterial:"sprite"};function u(v){return o.add(v),v===0?"uv":`uv${v}`}function p(v,S,E,R,I,N){let C=R.fog,L=I.geometry,F=v.isMeshStandardMaterial||v.isMeshLambertMaterial||v.isMeshPhongMaterial?R.environment:null,U=v.isMeshStandardMaterial||v.isMeshLambertMaterial&&!v.envMap||v.isMeshPhongMaterial&&!v.envMap,D=e.get(v.envMap||F,U),H=m[v.type],G=a.precision;v.precision!==null&&(G=a.getMaxPrecision(v.precision),G!==v.precision&&We("WebGLProgram.getParameters:",v.precision,"not supported, using",G,"instead."));let V=L.morphAttributes.position||L.morphAttributes.normal||L.morphAttributes.color,$=V!==void 0?V.length:0,ne=0;L.morphAttributes.position!==void 0&&(ne=1),L.morphAttributes.normal!==void 0&&(ne=2),L.morphAttributes.color!==void 0&&(ne=3);let Ie,P,X,ae;if(H){let Se=tn[H];Ie=Se.vertexShader,P=Se.fragmentShader}else{Ie=v.vertexShader,P=v.fragmentShader;let Se=c.getVertexShaderStage(v),et=c.getFragmentShaderStage(v);c.update(v,Se,et),X=Se.id,ae=et.id}let be=i.getRenderTarget(),ie=i.state.buffers.depth.getReversed(),Ee=I.isInstancedMesh===!0,Je=I.isBatchedMesh===!0,de=!!v.map,Be=!!v.matcap,Ze=!!D,ee=Ze&&D.isPMREMTexture===!0,fe=!!v.aoMap,he=!!v.lightMap,Te=!!v.bumpMap&&v.wireframe===!1,le=!!v.normalMap,Ge=!!v.displacementMap,De=!!v.emissiveMap,nt=!!v.metalnessMap,rt=!!v.roughnessMap,ft=v.anisotropy>0,j=v.clearcoat>0,Ct=v.diffuseRoughness>0,it=v.dispersion>0,mt=v.retroreflectivity>0,me=v.iridescence>0,Rt=v.sheen>0,je=v.transmission>0,Xe=ft&&!!v.anisotropyMap,k=j&&!!v.clearcoatMap,A=j&&!!v.clearcoatNormalMap,W=j&&!!v.clearcoatRoughnessMap,re=Ct&&!!v.diffuseRoughnessMap,te=me&&!!v.iridescenceMap,ge=me&&!!v.iridescenceThicknessMap,ve=Rt&&!!v.sheenColorMap,Z=Rt&&!!v.sheenRoughnessMap,Q=!!v.specularMap,xe=!!v.specularColorMap,Ce=!!v.specularIntensityMap,z=je&&!!v.transmissionMap,Y=je&&!!v.thicknessMap,oe=!!v.gradientMap,ue=!!v.alphaMap,_e=v.alphaTest>0,we=!!v.alphaHash,Ve=!!v.extensions,ce=Ea;v.toneMapped&&(be===null||be.isXRRenderTarget===!0)&&(ce=i.toneMapping);let $e=ee?D.isCompressedCubeTexture?D.image[0].mipmaps:D.mipmaps:null,Fe={shaderID:H,shaderType:v.type,shaderName:v.name,vertexShader:Ie,fragmentShader:P,defines:v.defines,customVertexShaderID:X,customFragmentShaderID:ae,isRawShaderMaterial:v.isRawShaderMaterial===!0,glslVersion:v.glslVersion,precision:G,batching:Je,batchingColor:Je&&I._colorsTexture!==null,instancing:Ee,instancingColor:Ee&&I.instanceColor!==null,instancingMorph:Ee&&I.morphTexture!==null,outputColorSpace:be===null?i.outputColorSpace:be.isXRRenderTarget===!0?be.texture.colorSpace:ct.workingColorSpace,alphaToCoverage:!!v.alphaToCoverage,map:de,matcap:Be,envMap:Ze,envMapMode:Ze&&D.mapping,envMapPMREM:ee,envMapMaxLod:ee?$e.length-1:null,envMapSize:ee?$e[0].width:null,aoMap:fe,lightMap:he,bumpMap:Te,normalMap:le,displacementMap:Ge,emissiveMap:De,normalMapObjectSpace:le&&v.normalMapType===Ad,normalMapTangentSpace:le&&v.normalMapType===Yo,packedNormalMap:le&&v.normalMapType===Yo&&F0(v.normalMap.format),metalnessMap:nt,roughnessMap:rt,anisotropy:ft,anisotropyMap:Xe,clearcoat:j,clearcoatMap:k,clearcoatNormalMap:A,clearcoatRoughnessMap:W,diffuseRoughness:Ct,diffuseRoughnessMap:re,dispersion:it,retroreflection:mt,iridescence:me,iridescenceMap:te,iridescenceThicknessMap:ge,sheen:Rt,sheenColorMap:ve,sheenRoughnessMap:Z,specularMap:Q,specularColorMap:xe,specularIntensityMap:Ce,transmission:je,transmissionMap:z,thicknessMap:Y,gradientMap:oe,opaque:v.transparent===!1&&v.blending===Li&&v.alphaToCoverage===!1,alphaMap:ue,alphaTest:_e,alphaHash:we,combine:v.combine,mapUv:de&&u(v.map.channel),aoMapUv:fe&&u(v.aoMap.channel),lightMapUv:he&&u(v.lightMap.channel),bumpMapUv:Te&&u(v.bumpMap.channel),normalMapUv:le&&u(v.normalMap.channel),displacementMapUv:Ge&&u(v.displacementMap.channel),emissiveMapUv:De&&u(v.emissiveMap.channel),metalnessMapUv:nt&&u(v.metalnessMap.channel),roughnessMapUv:rt&&u(v.roughnessMap.channel),anisotropyMapUv:Xe&&u(v.anisotropyMap.channel),clearcoatMapUv:k&&u(v.clearcoatMap.channel),clearcoatNormalMapUv:A&&u(v.clearcoatNormalMap.channel),clearcoatRoughnessMapUv:W&&u(v.clearcoatRoughnessMap.channel),diffuseRoughnessMapUv:re&&u(v.diffuseRoughnessMap.channel),iridescenceMapUv:te&&u(v.iridescenceMap.channel),iridescenceThicknessMapUv:ge&&u(v.iridescenceThicknessMap.channel),sheenColorMapUv:ve&&u(v.sheenColorMap.channel),sheenRoughnessMapUv:Z&&u(v.sheenRoughnessMap.channel),specularMapUv:Q&&u(v.specularMap.channel),specularColorMapUv:xe&&u(v.specularColorMap.channel),specularIntensityMapUv:Ce&&u(v.specularIntensityMap.channel),transmissionMapUv:z&&u(v.transmissionMap.channel),thicknessMapUv:Y&&u(v.thicknessMap.channel),alphaMapUv:ue&&u(v.alphaMap.channel),vertexTangents:!!L.attributes.tangent&&(le||ft),vertexNormals:!!L.attributes.normal,vertexColors:v.vertexColors,vertexAlphas:v.vertexColors===!0&&!!L.attributes.color&&L.attributes.color.itemSize===4,pointsUvs:I.isPoints===!0&&!!L.attributes.uv&&(de||ue),fog:!!C,useFog:v.fog===!0,fogExp2:!!C&&C.isFogExp2,flatShading:v.wireframe===!1&&(v.flatShading===!0||L.attributes.normal===void 0&&le===!1&&(v.isMeshLambertMaterial||v.isMeshPhongMaterial||v.isMeshStandardMaterial||v.isMeshPhysicalMaterial)),sizeAttenuation:v.sizeAttenuation===!0,logarithmicDepthBuffer:b,reversedDepthBuffer:ie,skinning:I.isSkinnedMesh===!0,hasPositionAttribute:L.attributes.position!==void 0,morphTargets:L.morphAttributes.position!==void 0,morphNormals:L.morphAttributes.normal!==void 0,morphColors:L.morphAttributes.color!==void 0,morphTargetsCount:$,morphTextureStride:ne,numSunLights:S.sun.length,numDirLights:S.directional.length,numPointLights:S.point.length,numSpotLights:S.spot.length,numSpotLightMaps:S.spotLightMap.length,numRectAreaLights:S.rectArea.length,numHemiLights:S.hemi.length,numSunLightShadows:S.sunShadowMap.length,numDirLightShadows:S.directionalShadowMap.length,numPointLightShadows:S.pointShadowMap.length,numSpotLightShadows:S.spotShadowMap.length,numSpotLightShadowsWithMaps:S.numSpotLightShadowsWithMaps,numLightProbeGrids:N.filter(Se=>Se.texture!==null).length,numClippingPlanes:s.numPlanes,numClipIntersection:s.numIntersection,dithering:v.dithering,shadowMapEnabled:i.shadowMap.enabled&&E.length>0,shadowMapType:i.shadowMap.type,toneMapping:ce,decodeVideoTexture:de&&v.map.isVideoTexture===!0&&ct.getTransfer(v.map.colorSpace)===bt,decodeVideoTextureEmissive:De&&v.emissiveMap.isVideoTexture===!0&&ct.getTransfer(v.emissiveMap.colorSpace)===bt,premultipliedAlpha:v.premultipliedAlpha,doubleSided:v.side===Dt,flipSided:v.side===na,useDepthPacking:v.depthPacking>=0,depthPacking:v.depthPacking||0,index0AttributeName:v.index0AttributeName,extensionClipCullDistance:Ve&&v.extensions.clipCullDistance===!0&&t.has("WEBGL_clip_cull_distance"),extensionMultiDraw:(Ve&&v.extensions.multiDraw===!0||Je)&&t.has("WEBGL_multi_draw"),rendererExtensionParallelShaderCompile:t.has("KHR_parallel_shader_compile"),customProgramCacheKey:v.customProgramCacheKey()};return Fe.vertexUv1s=o.has(1),Fe.vertexUv2s=o.has(2),Fe.vertexUv3s=o.has(3),o.clear(),Fe}function g(v){let S=[];if(v.shaderID?S.push(v.shaderID):(S.push(v.customVertexShaderID),S.push(v.customFragmentShaderID)),v.defines!==void 0)for(let E in v.defines)S.push(E),S.push(v.defines[E]);return v.isRawShaderMaterial===!1&&(f(S,v),l(S,v)),S.push(v.customProgramCacheKey),S.join()}function f(v,S){v.push(S.precision),v.push(S.outputColorSpace),v.push(S.envMapMode),v.push(S.envMapPMREM),v.push(S.envMapMaxLod),v.push(S.envMapSize),v.push(S.mapUv),v.push(S.alphaMapUv),v.push(S.lightMapUv),v.push(S.aoMapUv),v.push(S.bumpMapUv),v.push(S.normalMapUv),v.push(S.displacementMapUv),v.push(S.emissiveMapUv),v.push(S.metalnessMapUv),v.push(S.roughnessMapUv),v.push(S.anisotropyMapUv),v.push(S.clearcoatMapUv),v.push(S.clearcoatNormalMapUv),v.push(S.clearcoatRoughnessMapUv),v.push(S.diffuseRoughnessMapUv),v.push(S.iridescenceMapUv),v.push(S.iridescenceThicknessMapUv),v.push(S.sheenColorMapUv),v.push(S.sheenRoughnessMapUv),v.push(S.specularMapUv),v.push(S.specularColorMapUv),v.push(S.specularIntensityMapUv),v.push(S.transmissionMapUv),v.push(S.thicknessMapUv),v.push(S.combine),v.push(S.fogExp2),v.push(S.sizeAttenuation),v.push(S.morphTargetsCount),v.push(S.numSunLights),v.push(S.numDirLights),v.push(S.numPointLights),v.push(S.numSpotLights),v.push(S.numSpotLightMaps),v.push(S.numHemiLights),v.push(S.numRectAreaLights),v.push(S.numSunLightShadows),v.push(S.numDirLightShadows),v.push(S.numPointLightShadows),v.push(S.numSpotLightShadows),v.push(S.numSpotLightShadowsWithMaps),v.push(S.numLightProbeGrids),v.push(S.shadowMapType),v.push(S.toneMapping),v.push(S.numClippingPlanes),v.push(S.numClipIntersection),v.push(S.depthPacking)}function l(v,S){r.disableAll(),S.instancing&&r.enable(0),S.instancingColor&&r.enable(1),S.instancingMorph&&r.enable(2),S.matcap&&r.enable(3),S.envMap&&r.enable(4),S.normalMapObjectSpace&&r.enable(5),S.normalMapTangentSpace&&r.enable(6),S.clearcoat&&r.enable(7),S.iridescence&&r.enable(8),S.alphaTest&&r.enable(9),S.vertexColors&&r.enable(10),S.vertexAlphas&&r.enable(11),S.vertexUv1s&&r.enable(12),S.vertexUv2s&&r.enable(13),S.vertexUv3s&&r.enable(14),S.vertexTangents&&r.enable(15),S.anisotropy&&r.enable(16),S.alphaHash&&r.enable(17),S.batching&&r.enable(18),S.dispersion&&r.enable(19),S.retroreflection&&r.enable(24),S.diffuseRoughness&&r.enable(25),S.batchingColor&&r.enable(20),S.gradientMap&&r.enable(21),S.packedNormalMap&&r.enable(22),S.vertexNormals&&r.enable(23),v.push(r.mask),r.disableAll(),S.fog&&r.enable(0),S.useFog&&r.enable(1),S.flatShading&&r.enable(2),S.logarithmicDepthBuffer&&r.enable(3),S.reversedDepthBuffer&&r.enable(4),S.skinning&&r.enable(5),S.morphTargets&&r.enable(6),S.morphNormals&&r.enable(7),S.morphColors&&r.enable(8),S.premultipliedAlpha&&r.enable(9),S.shadowMapEnabled&&r.enable(10),S.doubleSided&&r.enable(11),S.flipSided&&r.enable(12),S.useDepthPacking&&r.enable(13),S.dithering&&r.enable(14),S.transmission&&r.enable(15),S.sheen&&r.enable(16),S.opaque&&r.enable(17),S.pointsUvs&&r.enable(18),S.decodeVideoTexture&&r.enable(19),S.decodeVideoTextureEmissive&&r.enable(20),S.alphaToCoverage&&r.enable(21),S.numLightProbeGrids>0&&r.enable(22),S.hasPositionAttribute&&r.enable(23),v.push(r.mask)}function y(v){let S=m[v.type],E;if(S){let R=tn[S];E=Gd.clone(R.uniforms)}else E=v.uniforms;return E}function _(v,S){let E=d.get(S);return E!==void 0?++E.usedTimes:(E=new P0(i,S,v,n),h.push(E),d.set(S,E)),E}function x(v){if(--v.usedTimes===0){let S=h.indexOf(v);h[S]=h[h.length-1],h.pop(),d.delete(v.cacheKey),v.destroy()}}function M(v){c.remove(v)}function w(){c.dispose()}return{getParameters:p,getProgramCacheKey:g,getUniforms:y,acquireProgram:_,releaseProgram:x,releaseShaderCache:M,programs:h,dispose:w}}function L0(){let i=new WeakMap;function e(r){return i.has(r)}function t(r){let c=i.get(r);return c===void 0&&(c={},i.set(r,c)),c}function a(r){i.delete(r)}function n(r,c,o){i.get(r)[c]=o}function s(){i=new WeakMap}return{has:e,get:t,remove:a,update:n,dispose:s}}function z0(i,e){return i.groupOrder!==e.groupOrder?i.groupOrder-e.groupOrder:i.renderOrder!==e.renderOrder?i.renderOrder-e.renderOrder:i.material.id!==e.material.id?i.material.id-e.material.id:i.materialVariant!==e.materialVariant?i.materialVariant-e.materialVariant:i.z!==e.z?i.z-e.z:i.id-e.id}function hf(i,e){return i.groupOrder!==e.groupOrder?i.groupOrder-e.groupOrder:i.renderOrder!==e.renderOrder?i.renderOrder-e.renderOrder:i.z!==e.z?e.z-i.z:i.id-e.id}function lf(){let i=[],e=0,t=[],a=[],n=[];function s(){e=0,t.length=0,a.length=0,n.length=0}function r(m){let u=0;return m.isInstancedMesh&&(u+=2),m.isSkinnedMesh&&(u+=1),u}function c(m,u,p,g,f,l){let y=i[e];return y===void 0?(y={id:m.id,object:m,geometry:u,material:p,materialVariant:r(m),groupOrder:g,renderOrder:m.renderOrder,z:f,group:l},i[e]=y):(y.id=m.id,y.object=m,y.geometry=u,y.material=p,y.materialVariant=r(m),y.groupOrder=g,y.renderOrder=m.renderOrder,y.z=f,y.group=l),e++,y}function o(m,u,p,g,f,l,y){y.reversedDepth===!0&&(f=-f);let _=c(m,u,p,g,f,l);p.transmission>0?a.push(_):p.transparent===!0?n.push(_):t.push(_)}function h(m,u,p,g,f,l){let y=c(m,u,p,g,f,l);p.transmission>0?a.unshift(y):p.transparent===!0?n.unshift(y):t.unshift(y)}function d(m,u){t.length>1&&t.sort(m||z0),a.length>1&&a.sort(u||hf),n.length>1&&n.sort(u||hf)}function b(){for(let m=e,u=i.length;m<u;m++){let p=i[m];if(p.id===null)break;p.id=null,p.object=null,p.geometry=null,p.material=null,p.group=null}}return{opaque:t,transmissive:a,transparent:n,init:s,push:o,unshift:h,finish:b,sort:d}}function U0(){let i=new WeakMap;function e(a,n){let s=i.get(a),r;return s===void 0?(r=new lf,i.set(a,[r])):n>=s.length?(r=new lf,s.push(r)):r=s[n],r}function t(){i=new WeakMap}return{get:e,dispose:t}}function O0(){let i={};return{get:function(e){if(i[e.id]!==void 0)return i[e.id];let t;switch(e.type){case"SunLight":case"DirectionalLight":t={direction:new O,color:new Ke};break;case"SpotLight":t={position:new O,direction:new O,color:new Ke,distance:0,coneCos:0,penumbraCos:0,decay:0};break;case"PointLight":t={position:new O,color:new Ke,distance:0,decay:0};break;case"HemisphereLight":t={direction:new O,skyColor:new Ke,groundColor:new Ke};break;case"RectAreaLight":t={color:new Ke,position:new O,halfWidth:new O,halfHeight:new O};break}return i[e.id]=t,t}}}function B0(){let i={};return{get:function(e){if(i[e.id]!==void 0)return i[e.id];let t;switch(e.type){case"SunLight":case"DirectionalLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new se};break;case"SpotLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new se};break;case"PointLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new se,shadowCameraNear:1,shadowCameraFar:1e3};break}return i[e.id]=t,t}}}var j0=0;function G0(i,e){return(e.castShadow?2:0)-(i.castShadow?2:0)+(e.map?1:0)-(i.map?1:0)}function H0(i){let e=new O0,t=B0(),a={version:0,hash:{sunLength:-1,directionalLength:-1,pointLength:-1,spotLength:-1,rectAreaLength:-1,hemiLength:-1,numSunShadows:-1,numDirectionalShadows:-1,numPointShadows:-1,numSpotShadows:-1,numSpotMaps:-1},ambient:[0,0,0],sun:[],sunShadow:[],sunShadowMap:[],sunShadowMatrix:[],sunShadowCascade:[],directional:[],directionalShadow:[],directionalShadowMap:[],directionalShadowMatrix:[],spot:[],spotLightMap:[],spotShadow:[],spotShadowMap:[],spotLightMatrix:[],rectArea:[],rectAreaLTC1:null,rectAreaLTC2:null,point:[],pointShadow:[],pointShadowMap:[],pointShadowMatrix:[],hemi:[],numSpotLightShadowsWithMaps:0},n=new O,s=new ht,r=new ht;function c(h){let d=0,b=0,m=0,u=0,p=0,g=0,f=0,l=0,y=0,_=0,x=0,M=0,w=0,v=0,S=0,E=0;h.sort(G0);for(let I=0,N=h.length;I<N;I++){let C=h[I],L=C.color,F=C.intensity,U=C.distance,D=null;if(C.shadow&&C.shadow.map&&(C.shadow.map.texture.format===Fn?D=C.shadow.map.texture:D=C.shadow.map.depthTexture||C.shadow.map.texture),C.isAmbientLight)d+=L.r*F,b+=L.g*F,m+=L.b*F;else if(C.isSunLight){let H=e.get(C);if(H.color.copy(C.color).multiplyScalar(C.intensity),C.castShadow){let G=C.shadow,V=t.get(C);V.shadowIntensity=G.intensity,V.shadowBias=G.bias,V.shadowNormalBias=G.normalBias,V.shadowRadius=G.radius,V.shadowMapSize.copy(G.mapSize).multiply(G.getFrameExtents()),a.sunShadow[p]=V,a.sunShadowMap[p]=D;let $=G.getViewportCount();for(let ne=0;ne<$;ne++)a.sunShadowMatrix[g+ne]=G.getMatrix(ne),a.sunShadowCascade[g+ne]=G._cascadeData[ne];g+=$,p++}a.sun[u]=H,u++}else if(C.isDirectionalLight){let H=e.get(C);if(H.color.copy(C.color).multiplyScalar(C.intensity),C.castShadow){let G=C.shadow,V=t.get(C);V.shadowIntensity=G.intensity,V.shadowBias=G.bias,V.shadowNormalBias=G.normalBias,V.shadowRadius=G.radius,V.shadowMapSize=G.mapSize,a.directionalShadow[f]=V,a.directionalShadowMap[f]=D,a.directionalShadowMatrix[f]=C.shadow.matrix,M++}a.directional[f]=H,f++}else if(C.isSpotLight){let H=e.get(C);H.position.setFromMatrixPosition(C.matrixWorld),H.color.copy(L).multiplyScalar(F),H.distance=U,H.coneCos=Math.cos(C.angle),H.penumbraCos=Math.cos(C.angle*(1-C.penumbra)),H.decay=C.decay,a.spot[y]=H;let G=C.shadow;if(C.map&&(a.spotLightMap[S]=C.map,S++,G.updateMatrices(C),C.castShadow&&E++),a.spotLightMatrix[y]=G.matrix,C.castShadow){let V=t.get(C);V.shadowIntensity=G.intensity,V.shadowBias=G.bias,V.shadowNormalBias=G.normalBias,V.shadowRadius=G.radius,V.shadowMapSize=G.mapSize,a.spotShadow[y]=V,a.spotShadowMap[y]=D,v++}y++}else if(C.isRectAreaLight){let H=e.get(C);H.color.copy(L).multiplyScalar(F),H.halfWidth.set(C.width*.5,0,0),H.halfHeight.set(0,C.height*.5,0),a.rectArea[_]=H,_++}else if(C.isPointLight){let H=e.get(C);if(H.color.copy(C.color).multiplyScalar(C.intensity),H.distance=C.distance,H.decay=C.decay,C.castShadow){let G=C.shadow,V=t.get(C);V.shadowIntensity=G.intensity,V.shadowBias=G.bias,V.shadowNormalBias=G.normalBias,V.shadowRadius=G.radius,V.shadowMapSize=G.mapSize,V.shadowCameraNear=G.camera.near,V.shadowCameraFar=G.camera.far,a.pointShadow[l]=V,a.pointShadowMap[l]=D,a.pointShadowMatrix[l]=C.shadow.matrix,w++}a.point[l]=H,l++}else if(C.isHemisphereLight){let H=e.get(C);H.skyColor.copy(C.color).multiplyScalar(F),H.groundColor.copy(C.groundColor).multiplyScalar(F),a.hemi[x]=H,x++}}_>0&&(i.has("OES_texture_float_linear")===!0?(a.rectAreaLTC1=Ae.LTC_FLOAT_1,a.rectAreaLTC2=Ae.LTC_FLOAT_2):(a.rectAreaLTC1=Ae.LTC_HALF_1,a.rectAreaLTC2=Ae.LTC_HALF_2)),a.ambient[0]=d,a.ambient[1]=b,a.ambient[2]=m;let R=a.hash;(R.sunLength!==u||R.directionalLength!==f||R.pointLength!==l||R.spotLength!==y||R.rectAreaLength!==_||R.hemiLength!==x||R.numSunShadows!==p||R.numDirectionalShadows!==M||R.numPointShadows!==w||R.numSpotShadows!==v||R.numSpotMaps!==S)&&(a.sun.length=u,a.directional.length=f,a.spot.length=y,a.rectArea.length=_,a.point.length=l,a.hemi.length=x,a.sunShadow.length=p,a.sunShadowMap.length=p,a.sunShadowMatrix.length=g,a.sunShadowCascade.length=g,a.directionalShadow.length=M,a.directionalShadowMap.length=M,a.directionalShadowMatrix.length=M,a.pointShadow.length=w,a.pointShadowMap.length=w,a.pointShadowMatrix.length=w,a.spotShadow.length=v,a.spotShadowMap.length=v,a.spotLightMatrix.length=v+S-E,a.spotLightMap.length=S,a.numSpotLightShadowsWithMaps=E,R.sunLength=u,R.directionalLength=f,R.pointLength=l,R.spotLength=y,R.rectAreaLength=_,R.hemiLength=x,R.numSunShadows=p,R.numDirectionalShadows=M,R.numPointShadows=w,R.numSpotShadows=v,R.numSpotMaps=S,a.version=j0++)}function o(h,d){let b=0,m=0,u=0,p=0,g=0,f=0,l=d.matrixWorldInverse;for(let y=0,_=h.length;y<_;y++){let x=h[y];if(x.isSunLight){let M=a.sun[b];M.direction.setFromMatrixPosition(x.matrixWorld),M.direction.transformDirection(l),b++}else if(x.isDirectionalLight){let M=a.directional[m];M.direction.setFromMatrixPosition(x.matrixWorld),n.setFromMatrixPosition(x.target.matrixWorld),M.direction.sub(n),M.direction.transformDirection(l),m++}else if(x.isSpotLight){let M=a.spot[p];M.position.setFromMatrixPosition(x.matrixWorld),M.position.applyMatrix4(l),M.direction.setFromMatrixPosition(x.matrixWorld),n.setFromMatrixPosition(x.target.matrixWorld),M.direction.sub(n),M.direction.transformDirection(l),p++}else if(x.isRectAreaLight){let M=a.rectArea[g];M.position.setFromMatrixPosition(x.matrixWorld),M.position.applyMatrix4(l),r.identity(),s.copy(x.matrixWorld),s.premultiply(l),r.extractRotation(s),M.halfWidth.set(x.width*.5,0,0),M.halfHeight.set(0,x.height*.5,0),M.halfWidth.applyMatrix4(r),M.halfHeight.applyMatrix4(r),g++}else if(x.isPointLight){let M=a.point[u];M.position.setFromMatrixPosition(x.matrixWorld),M.position.applyMatrix4(l),u++}else if(x.isHemisphereLight){let M=a.hemi[f];M.direction.setFromMatrixPosition(x.matrixWorld),M.direction.transformDirection(l),f++}}}return{setup:c,setupView:o,state:a}}function df(i){let e=new H0(i),t=[],a=[],n=[];function s(b){d.camera=b,t.length=0,a.length=0,n.length=0}function r(b){b.isLightProbeGrid?n.push(b):t.push(b)}function c(b){a.push(b)}function o(){e.setup(t),n.sort((b,m)=>b.priority-m.priority||b.id-m.id)}function h(b){e.setupView(t,b)}let d={lightsArray:t,shadowsArray:a,lightProbeGridArray:n,camera:null,lights:e,transmissionRenderTarget:{},textureUnits:0};return{init:s,state:d,setupLights:o,setupLightsView:h,pushLight:r,pushShadow:c}}function V0(i){let e=new WeakMap;function t(n,s=0){let r=e.get(n),c;return r===void 0?(c=new df(i),e.set(n,[c])):s>=r.length?(c=new df(i),r.push(c)):c=r[s],c}function a(){e=new WeakMap}return{get:t,dispose:a}}var W0=`void main() {
	gl_Position = vec4( position, 1.0 );
}`,q0=`uniform sampler2D shadow_pass;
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
}`,X0=[new O(1,0,0),new O(-1,0,0),new O(0,1,0),new O(0,-1,0),new O(0,0,1),new O(0,0,-1)],J0=[new O(0,-1,0),new O(0,-1,0),new O(0,0,1),new O(0,0,-1),new O(0,-1,0),new O(0,-1,0)],ff=new ht,Os=new O,Xh=new O;function K0(i,e,t){let a=new Rn,n=new se,s=new se,r=new at,c=new Kr,o=new Yr,h={},d=t.maxTextureSize,b={[Qa]:na,[na]:Qa,[Dt]:Dt},m=new Ft({defines:{VSM_SAMPLES:8},uniforms:{shadow_pass:{value:null},resolution:{value:new se},radius:{value:4}},vertexShader:W0,fragmentShader:q0}),u=m.clone();u.defines.HORIZONTAL_PASS=1;let p=new yt;p.setAttribute("position",new Nt(new Float32Array([-1,-1,.5,3,-1,.5,-1,3,.5]),3));let g=new lt(p,m),f=this;this.enabled=!1,this.autoUpdate=!0,this.needsUpdate=!1,this.type=Rs;let l=this.type;this.render=function(w,v,S){if(f.enabled===!1||f.autoUpdate===!1&&f.needsUpdate===!1||w.length===0)return;this.type===cd&&(We("WebGLShadowMap: PCFSoftShadowMap has been removed. Using PCFShadowMap instead."),this.type=Rs);let E=i.getRenderTarget(),R=i.getActiveCubeFace(),I=i.getActiveMipmapLevel(),N=i.state;N.setBlending(pn),N.buffers.depth.getReversed()===!0?N.buffers.color.setClear(0,0,0,0):N.buffers.color.setClear(1,1,1,1),N.buffers.depth.setTest(!0),N.setScissorTest(!1);let C=l!==this.type;C&&v.traverse(function(L){L.material&&(Array.isArray(L.material)?L.material.forEach(F=>F.needsUpdate=!0):L.material.needsUpdate=!0)});for(let L=0,F=w.length;L<F;L++){let U=w[L],D=U.shadow;if(D===void 0){We("WebGLShadowMap:",U,"has no shadow.");continue}if(D.autoUpdate===!1&&D.needsUpdate===!1)continue;n.copy(D.mapSize);let H=D.getFrameExtents();n.multiply(H),s.copy(D.mapSize),(n.x>d||n.y>d)&&(n.x>d&&(s.x=Math.floor(d/H.x),n.x=s.x*H.x,D.mapSize.x=s.x),n.y>d&&(s.y=Math.floor(d/H.y),n.y=s.y*H.y,D.mapSize.y=s.y));let G=i.state.buffers.depth.getReversed();if(D.camera._reversedDepth=G,D.map===null||C===!0){if(D.map!==null&&(D.map.depthTexture!==null&&(D.map.depthTexture.dispose(),D.map.depthTexture=null),D.map.dispose()),this.type===Di){if(U.isPointLight){We("WebGLShadowMap: VSM shadow maps are not supported for PointLights. Use PCF or BasicShadowMap instead.");continue}D.map=new Jt(n.x,n.y,{format:Fn,type:ha,minFilter:At,magFilter:At,generateMipmaps:!1}),D.map.texture.name=U.name+".shadowMap",D.map.depthTexture=new La(n.x,n.y,va),D.map.depthTexture.name=U.name+".shadowMapDepth",D.map.depthTexture.format=Wa,D.map.depthTexture.compareFunction=null,D.map.depthTexture.minFilter=vt,D.map.depthTexture.magFilter=vt}else U.isPointLight?(D.map=new js(n.x),D.map.depthTexture=new ps(n.x,xa)):(D.map=new Jt(n.x,n.y),D.map.depthTexture=new La(n.x,n.y,xa)),D.map.depthTexture.name=U.name+".shadowMap",D.map.depthTexture.format=Wa,this.type===Rs?(D.map.depthTexture.compareFunction=G?zh:Us,D.map.depthTexture.minFilter=At,D.map.depthTexture.magFilter=At):(D.map.depthTexture.compareFunction=null,D.map.depthTexture.minFilter=vt,D.map.depthTexture.magFilter=vt);D.camera.updateProjectionMatrix()}D.map.isWebGLCubeRenderTarget!==!0&&(D.map.width!==n.x||D.map.height!==n.y)&&D.map.setSize(n.x,n.y);let V=D.map.isWebGLCubeRenderTarget?6:D.getViewportCount();U.isPointLight!==!0&&D.updateMatrices(U,S);let $=(D.camera.layers.mask&4294967294)!==0?D.camera.layers:S.layers;for(let ne=0;ne<V;ne++){let Ie=D.getCamera(ne);if(U.isPointLight){let P=D.camera,X=D.matrix,ae=U.distance||P.far;ae!==P.far&&(P.far=ae,P.updateProjectionMatrix()),Os.setFromMatrixPosition(U.matrixWorld),P.position.copy(Os),Xh.copy(P.position),Xh.add(X0[ne]),P.up.copy(J0[ne]),P.lookAt(Xh),P.updateMatrixWorld(),X.makeTranslation(-Os.x,-Os.y,-Os.z),ff.multiplyMatrices(P.projectionMatrix,P.matrixWorldInverse),D._frustum.setFromProjectionMatrix(ff,P.coordinateSystem,P.reversedDepth)}if(D.map.isWebGLCubeRenderTarget)i.setRenderTarget(D.map,ne),i.clear();else{ne===0&&(i.setRenderTarget(D.map),i.clear());let P=D.getViewport(ne);r.set(s.x*P.x,s.y*P.y,s.x*P.z,s.y*P.w),N.viewport(r)}a=D.getFrustum(ne),x(v,S,Ie,U,$,this.type)}D.isPointLightShadow!==!0&&this.type===Di&&y(D,S),D.needsUpdate=!1}l=this.type,f.needsUpdate=!1,i.setRenderTarget(E,R,I)};function y(w,v){let S=e.update(g);m.defines.VSM_SAMPLES!==w.blurSamples&&(m.defines.VSM_SAMPLES=w.blurSamples,u.defines.VSM_SAMPLES=w.blurSamples,m.needsUpdate=!0,u.needsUpdate=!0),w.mapPass===null?w.mapPass=new Jt(n.x,n.y,{format:Fn,type:ha}):(w.mapPass.width!==w.map.width||w.mapPass.height!==w.map.height)&&w.mapPass.setSize(w.map.width,w.map.height),m.uniforms.shadow_pass.value=w.map.depthTexture,m.uniforms.resolution.value.set(w.map.width,w.map.height),m.uniforms.radius.value=w.radius,i.setRenderTarget(w.mapPass),i.clear(),i.renderBufferDirect(v,null,S,m,g,null),u.uniforms.shadow_pass.value=w.mapPass.texture,u.uniforms.resolution.value.set(w.map.width,w.map.height),u.uniforms.radius.value=w.radius,i.setRenderTarget(w.map),i.clear(),i.renderBufferDirect(v,null,S,u,g,null)}function _(w,v,S,E){let R=null,I=S.isPointLight===!0?w.customDistanceMaterial:w.customDepthMaterial;if(I!==void 0)R=I;else if(R=S.isPointLight===!0?o:c,i.localClippingEnabled&&v.clipShadows===!0&&Array.isArray(v.clippingPlanes)&&v.clippingPlanes.length!==0||v.displacementMap&&v.displacementScale!==0||v.alphaMap&&v.alphaTest>0||v.map&&v.alphaTest>0||v.alphaToCoverage===!0){let N=R.uuid,C=v.uuid,L=h[N];L===void 0&&(L={},h[N]=L);let F=L[C];F===void 0&&(F=R.clone(),L[C]=F,v.addEventListener("dispose",M)),R=F}if(R.visible=v.visible,R.wireframe=v.wireframe,E===Di?R.side=v.shadowSide!==null?v.shadowSide:v.side:R.side=v.shadowSide!==null?v.shadowSide:b[v.side],R.alphaMap=v.alphaMap,R.alphaTest=v.alphaToCoverage===!0?.5:v.alphaTest,R.map=v.map,R.clipShadows=v.clipShadows,R.clippingPlanes=v.clippingPlanes,R.clipIntersection=v.clipIntersection,R.displacementMap=v.displacementMap,R.displacementScale=v.displacementScale,R.displacementBias=v.displacementBias,R.wireframeLinewidth=v.wireframeLinewidth,R.linewidth=v.linewidth,S.isPointLight===!0&&R.isMeshDistanceMaterial===!0){let N=i.properties.get(R);N.light=S}return R}function x(w,v,S,E,R,I){if(w.visible===!1)return;if(w.layers.test(R)&&(w.isMesh||w.isLine||w.isPoints)&&(w.castShadow||w.receiveShadow&&I===Di)&&(!w.frustumCulled||w.intersectsFrustum(a))){w.modelViewMatrix.multiplyMatrices(S.matrixWorldInverse,w.matrixWorld);let L=e.update(w),F=w.material;if(Array.isArray(F)){let U=L.groups;for(let D=0,H=U.length;D<H;D++){let G=U[D],V=F[G.materialIndex];if(V&&V.visible){let $=_(w,V,E,I);w.onBeforeShadow(i,w,v,S,L,$,G),i.renderBufferDirect(S,null,L,$,w,G),w.onAfterShadow(i,w,v,S,L,$,G)}}}else if(F.visible){let U=_(w,F,E,I);w.onBeforeShadow(i,w,v,S,L,U,null),i.renderBufferDirect(S,null,L,U,w,null),w.onAfterShadow(i,w,v,S,L,U,null)}}let C=w.children;for(let L=0,F=C.length;L<F;L++)x(C[L],v,S,E,R,I)}function M(w){w.target.removeEventListener("dispose",M);for(let S in h){let E=h[S],R=w.target.uuid;R in E&&(E[R].dispose(),delete E[R])}}}function Y0(i,e){function t(){let z=!1,Y=new at,oe=null,ue=new at(0,0,0,0);return{setMask:function(_e){oe!==_e&&!z&&(i.colorMask(_e,_e,_e,_e),oe=_e)},setLocked:function(_e){z=_e},setClear:function(_e,we,Ve,ce,$e){$e===!0&&(_e*=ce,we*=ce,Ve*=ce),Y.set(_e,we,Ve,ce),ue.equals(Y)===!1&&(i.clearColor(_e,we,Ve,ce),ue.copy(Y))},reset:function(){z=!1,oe=null,ue.set(-1,0,0,0)}}}function a(){let z=!1,Y=!1,oe=null,ue=null,_e=null;return{setReversed:function(we){if(Y!==we){let Ve=e.get("EXT_clip_control");we?Ve.clipControlEXT(Ve.LOWER_LEFT_EXT,Ve.ZERO_TO_ONE_EXT):Ve.clipControlEXT(Ve.LOWER_LEFT_EXT,Ve.NEGATIVE_ONE_TO_ONE_EXT),Y=we;let ce=_e;_e=null,this.setClear(ce)}},getReversed:function(){return Y},setTest:function(we){we?ie(i.DEPTH_TEST):Ee(i.DEPTH_TEST)},setMask:function(we){oe!==we&&!z&&(i.depthMask(we),oe=we)},setFunc:function(we){if(Y&&(we=Ld[we]),ue!==we){switch(we){case Er:i.depthFunc(i.NEVER);break;case Tr:i.depthFunc(i.ALWAYS);break;case Rr:i.depthFunc(i.LESS);break;case Si:i.depthFunc(i.LEQUAL);break;case Ir:i.depthFunc(i.EQUAL);break;case Cr:i.depthFunc(i.GEQUAL);break;case kr:i.depthFunc(i.GREATER);break;case Pr:i.depthFunc(i.NOTEQUAL);break;default:i.depthFunc(i.LEQUAL)}ue=we}},setLocked:function(we){z=we},setClear:function(we){_e!==we&&(_e=we,Y&&(we=1-we),i.clearDepth(we))},reset:function(){z=!1,oe=null,ue=null,_e=null,Y=!1}}}function n(){let z=!1,Y=null,oe=null,ue=null,_e=null,we=null,Ve=null,ce=null,$e=null;return{setTest:function(Fe){z||(Fe?ie(i.STENCIL_TEST):Ee(i.STENCIL_TEST))},setMask:function(Fe){Y!==Fe&&!z&&(i.stencilMask(Fe),Y=Fe)},setFunc:function(Fe,Se,et){(oe!==Fe||ue!==Se||_e!==et)&&(i.stencilFunc(Fe,Se,et),oe=Fe,ue=Se,_e=et)},setOp:function(Fe,Se,et){(we!==Fe||Ve!==Se||ce!==et)&&(i.stencilOp(Fe,Se,et),we=Fe,Ve=Se,ce=et)},setLocked:function(Fe){z=Fe},setClear:function(Fe){$e!==Fe&&(i.clearStencil(Fe),$e=Fe)},reset:function(){z=!1,Y=null,oe=null,ue=null,_e=null,we=null,Ve=null,ce=null,$e=null}}}let s=new t,r=new a,c=new n,o={},h=new WeakMap,d={},b={},m={},u=new WeakMap,p=[],g=null,f=!1,l=null,y=null,_=null,x=null,M=null,w=null,v=null,S=new Ke(0,0,0),E=0,R=!1,I=null,N=null,C=null,L=null,F=null,U=i.getParameter(i.MAX_COMBINED_TEXTURE_IMAGE_UNITS),D=!1,H=0,G=i.getParameter(i.VERSION);G.indexOf("WebGL")!==-1?(H=parseFloat(/^WebGL (\d)/.exec(G)[1]),D=H>=1):G.indexOf("OpenGL ES")!==-1&&(H=parseFloat(/^OpenGL ES (\d)/.exec(G)[1]),D=H>=2);let V=null,$={},ne=i.getParameter(i.SCISSOR_BOX),Ie=i.getParameter(i.VIEWPORT),P=new at().fromArray(ne),X=new at().fromArray(Ie);function ae(z,Y,oe,ue){let _e=new Uint8Array(4),we=i.createTexture();i.bindTexture(z,we),i.texParameteri(z,i.TEXTURE_MIN_FILTER,i.NEAREST),i.texParameteri(z,i.TEXTURE_MAG_FILTER,i.NEAREST);for(let Ve=0;Ve<oe;Ve++)z===i.TEXTURE_3D||z===i.TEXTURE_2D_ARRAY?i.texImage3D(Y,0,i.RGBA,1,1,ue,0,i.RGBA,i.UNSIGNED_BYTE,_e):i.texImage2D(Y+Ve,0,i.RGBA,1,1,0,i.RGBA,i.UNSIGNED_BYTE,_e);return we}let be={};be[i.TEXTURE_2D]=ae(i.TEXTURE_2D,i.TEXTURE_2D,1),be[i.TEXTURE_CUBE_MAP]=ae(i.TEXTURE_CUBE_MAP,i.TEXTURE_CUBE_MAP_POSITIVE_X,6),be[i.TEXTURE_2D_ARRAY]=ae(i.TEXTURE_2D_ARRAY,i.TEXTURE_2D_ARRAY,1,1),be[i.TEXTURE_3D]=ae(i.TEXTURE_3D,i.TEXTURE_3D,1,1),s.setClear(0,0,0,1),r.setClear(1),c.setClear(0),ie(i.DEPTH_TEST),r.setFunc(Si),le(!1),Ge(mh),ie(i.CULL_FACE),he(pn);function ie(z){d[z]!==!0&&(i.enable(z),d[z]=!0)}function Ee(z){d[z]!==!1&&(i.disable(z),d[z]=!1)}function Je(z,Y){return z===i.FRAMEBUFFER?m[i.DRAW_FRAMEBUFFER]===Y&&m[i.READ_FRAMEBUFFER]===Y?!1:(i.bindFramebuffer(i.FRAMEBUFFER,Y),m[i.DRAW_FRAMEBUFFER]=Y,m[i.READ_FRAMEBUFFER]=Y,!0):m[z]===Y?!1:(i.bindFramebuffer(z,Y),m[z]=Y,!0)}function de(z){return z===i.FRAMEBUFFER&&(z=i.DRAW_FRAMEBUFFER),m[z]||null}function Be(z,Y){let oe=p,ue=!1;if(z){oe=u.get(Y),oe===void 0&&(oe=[],u.set(Y,oe));let _e=z.textures;if(oe.length!==_e.length||oe[0]!==i.COLOR_ATTACHMENT0){for(let we=0,Ve=_e.length;we<Ve;we++)oe[we]=i.COLOR_ATTACHMENT0+we;oe.length=_e.length,ue=!0}}else oe[0]!==i.BACK&&(oe[0]=i.BACK,ue=!0);ue&&i.drawBuffers(oe)}function Ze(z){return g!==z?(i.useProgram(z),g=z,!0):!1}let ee={[sa]:i.FUNC_ADD,[hd]:i.FUNC_SUBTRACT,[ld]:i.FUNC_REVERSE_SUBTRACT};ee[dd]=i.MIN,ee[lo]=i.MAX;let fe={[Pn]:i.ZERO,[Bt]:i.ONE,[fd]:i.SRC_COLOR,[yh]:i.SRC_ALPHA,[xd]:i.SRC_ALPHA_SATURATE,[md]:i.DST_COLOR,[bd]:i.DST_ALPHA,[ud]:i.ONE_MINUS_SRC_COLOR,[zi]:i.ONE_MINUS_SRC_ALPHA,[gd]:i.ONE_MINUS_DST_COLOR,[pd]:i.ONE_MINUS_DST_ALPHA,[vd]:i.CONSTANT_COLOR,[yd]:i.ONE_MINUS_CONSTANT_COLOR,[Is]:i.CONSTANT_ALPHA,[Cs]:i.ONE_MINUS_CONSTANT_ALPHA};function he(z,Y,oe,ue,_e,we,Ve,ce,$e,Fe){if(z===pn){f===!0&&(Ee(i.BLEND),f=!1);return}if(f===!1&&(ie(i.BLEND),f=!0),z!==ia){if(z!==l||Fe!==R){if((y!==sa||M!==sa)&&(i.blendEquation(i.FUNC_ADD),y=sa,M=sa),Fe)switch(z){case Li:i.blendFuncSeparate(i.ONE,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case gh:i.blendFunc(i.ONE,i.ONE);break;case xh:i.blendFuncSeparate(i.ZERO,i.ONE_MINUS_SRC_COLOR,i.ZERO,i.ONE);break;case vh:i.blendFuncSeparate(i.DST_COLOR,i.ONE_MINUS_SRC_ALPHA,i.ZERO,i.ONE);break;default:He("WebGLState: Invalid blending: ",z);break}else switch(z){case Li:i.blendFuncSeparate(i.SRC_ALPHA,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case gh:i.blendFuncSeparate(i.SRC_ALPHA,i.ONE,i.ONE,i.ONE);break;case xh:He("WebGLState: SubtractiveBlending requires material.premultipliedAlpha = true");break;case vh:He("WebGLState: MultiplyBlending requires material.premultipliedAlpha = true");break;default:He("WebGLState: Invalid blending: ",z);break}_=null,x=null,w=null,v=null,S.set(0,0,0),E=0,l=z,R=Fe}return}_e=_e||Y,we=we||oe,Ve=Ve||ue,(Y!==y||_e!==M)&&(i.blendEquationSeparate(ee[Y],ee[_e]),y=Y,M=_e),(oe!==_||ue!==x||we!==w||Ve!==v)&&(i.blendFuncSeparate(fe[oe],fe[ue],fe[we],fe[Ve]),_=oe,x=ue,w=we,v=Ve),(ce.equals(S)===!1||$e!==E)&&(i.blendColor(ce.r,ce.g,ce.b,$e),S.copy(ce),E=$e),l=z,R=!1}function Te(z,Y){z.side===Dt?Ee(i.CULL_FACE):ie(i.CULL_FACE);let oe=z.side===na;Y&&(oe=!oe),le(oe),z.blending===Li&&z.transparent===!1?he(pn):he(z.blending,z.blendEquation,z.blendSrc,z.blendDst,z.blendEquationAlpha,z.blendSrcAlpha,z.blendDstAlpha,z.blendColor,z.blendAlpha,z.premultipliedAlpha),r.setFunc(z.depthFunc),r.setTest(z.depthTest),r.setMask(z.depthWrite),s.setMask(z.colorWrite);let ue=z.stencilWrite;c.setTest(ue),ue&&(c.setMask(z.stencilWriteMask),c.setFunc(z.stencilFunc,z.stencilRef,z.stencilFuncMask),c.setOp(z.stencilFail,z.stencilZFail,z.stencilZPass)),nt(z.polygonOffset,z.polygonOffsetFactor,z.polygonOffsetUnits),z.alphaToCoverage===!0?ie(i.SAMPLE_ALPHA_TO_COVERAGE):Ee(i.SAMPLE_ALPHA_TO_COVERAGE)}function le(z){I!==z&&(z?i.frontFace(i.CW):i.frontFace(i.CCW),I=z)}function Ge(z){z!==rd?(ie(i.CULL_FACE),z!==N&&(z===mh?i.cullFace(i.BACK):z===od?i.cullFace(i.FRONT):i.cullFace(i.FRONT_AND_BACK))):Ee(i.CULL_FACE),N=z}function De(z){z!==C&&(D&&i.lineWidth(z),C=z)}function nt(z,Y,oe){z?(ie(i.POLYGON_OFFSET_FILL),(L!==Y||F!==oe)&&(L=Y,F=oe,r.getReversed()&&(Y=-Y,oe=-oe),i.polygonOffset(Y,oe))):Ee(i.POLYGON_OFFSET_FILL)}function rt(z){z?ie(i.SCISSOR_TEST):Ee(i.SCISSOR_TEST)}function ft(z){z===void 0&&(z=i.TEXTURE0+U-1),V!==z&&(i.activeTexture(z),V=z)}function j(z,Y,oe){oe===void 0&&(V===null?oe=i.TEXTURE0+U-1:oe=V);let ue=$[oe];ue===void 0&&(ue={type:void 0,texture:void 0},$[oe]=ue),(ue.type!==z||ue.texture!==Y)&&(V!==oe&&(i.activeTexture(oe),V=oe),i.bindTexture(z,Y||be[z]),ue.type=z,ue.texture=Y)}function Ct(){let z=$[V];z!==void 0&&z.type!==void 0&&(i.bindTexture(z.type,null),z.type=void 0,z.texture=void 0)}function it(){try{i.compressedTexImage2D(...arguments)}catch(z){He("WebGLState:",z)}}function mt(){try{i.compressedTexImage3D(...arguments)}catch(z){He("WebGLState:",z)}}function me(){try{i.texSubImage2D(...arguments)}catch(z){He("WebGLState:",z)}}function Rt(){try{i.texSubImage3D(...arguments)}catch(z){He("WebGLState:",z)}}function je(){try{i.compressedTexSubImage2D(...arguments)}catch(z){He("WebGLState:",z)}}function Xe(){try{i.compressedTexSubImage3D(...arguments)}catch(z){He("WebGLState:",z)}}function k(){try{i.texStorage2D(...arguments)}catch(z){He("WebGLState:",z)}}function A(){try{i.texStorage3D(...arguments)}catch(z){He("WebGLState:",z)}}function W(){try{i.texImage2D(...arguments)}catch(z){He("WebGLState:",z)}}function re(){try{i.texImage3D(...arguments)}catch(z){He("WebGLState:",z)}}function te(z){return b[z]!==void 0?b[z]:i.getParameter(z)}function ge(z,Y){b[z]!==Y&&(i.pixelStorei(z,Y),b[z]=Y)}function ve(z){P.equals(z)===!1&&(i.scissor(z.x,z.y,z.z,z.w),P.copy(z))}function Z(z){X.equals(z)===!1&&(i.viewport(z.x,z.y,z.z,z.w),X.copy(z))}function Q(z,Y){let oe=h.get(Y);oe===void 0&&(oe=new WeakMap,h.set(Y,oe));let ue=oe.get(z);ue===void 0&&(ue=i.getUniformBlockIndex(Y,z.name),i.uniformBlockBinding(Y,ue,ue),oe.set(z,ue))}function xe(z,Y,oe){let _e=h.get(Y).get(z);o[_e]!==oe&&(i.bindBufferBase(i.UNIFORM_BUFFER,_e,oe),o[_e]=oe)}function Ce(){i.disable(i.BLEND),i.disable(i.CULL_FACE),i.disable(i.DEPTH_TEST),i.disable(i.POLYGON_OFFSET_FILL),i.disable(i.SCISSOR_TEST),i.disable(i.STENCIL_TEST),i.disable(i.SAMPLE_ALPHA_TO_COVERAGE),i.blendEquation(i.FUNC_ADD),i.blendFunc(i.ONE,i.ZERO),i.blendFuncSeparate(i.ONE,i.ZERO,i.ONE,i.ZERO),i.blendColor(0,0,0,0),i.colorMask(!0,!0,!0,!0),i.clearColor(0,0,0,0),i.depthMask(!0),i.depthFunc(i.LESS),r.setReversed(!1),i.clearDepth(1),i.stencilMask(4294967295),i.stencilFunc(i.ALWAYS,0,4294967295),i.stencilOp(i.KEEP,i.KEEP,i.KEEP),i.clearStencil(0),i.cullFace(i.BACK),i.frontFace(i.CCW),i.polygonOffset(0,0),i.activeTexture(i.TEXTURE0),i.bindFramebuffer(i.FRAMEBUFFER,null),i.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),i.bindFramebuffer(i.READ_FRAMEBUFFER,null),i.useProgram(null),i.lineWidth(1),i.scissor(0,0,i.canvas.width,i.canvas.height),i.viewport(0,0,i.canvas.width,i.canvas.height),i.pixelStorei(i.PACK_ALIGNMENT,4),i.pixelStorei(i.UNPACK_ALIGNMENT,4),i.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,!1),i.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,!1),i.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,i.BROWSER_DEFAULT_WEBGL),i.pixelStorei(i.PACK_ROW_LENGTH,0),i.pixelStorei(i.PACK_SKIP_PIXELS,0),i.pixelStorei(i.PACK_SKIP_ROWS,0),i.pixelStorei(i.UNPACK_ROW_LENGTH,0),i.pixelStorei(i.UNPACK_IMAGE_HEIGHT,0),i.pixelStorei(i.UNPACK_SKIP_PIXELS,0),i.pixelStorei(i.UNPACK_SKIP_ROWS,0),i.pixelStorei(i.UNPACK_SKIP_IMAGES,0),d={},b={},V=null,$={},m={},o={},u=new WeakMap,p=[],g=null,f=!1,l=null,y=null,_=null,x=null,M=null,w=null,v=null,S=new Ke(0,0,0),E=0,R=!1,I=null,N=null,C=null,L=null,F=null,P.set(0,0,i.canvas.width,i.canvas.height),X.set(0,0,i.canvas.width,i.canvas.height),s.reset(),r.reset(),c.reset()}return{buffers:{color:s,depth:r,stencil:c},enable:ie,disable:Ee,bindFramebuffer:Je,getBoundFramebuffer:de,drawBuffers:Be,useProgram:Ze,setBlending:he,setMaterial:Te,setFlipSided:le,setCullFace:Ge,setLineWidth:De,setPolygonOffset:nt,setScissorTest:rt,activeTexture:ft,bindTexture:j,unbindTexture:Ct,compressedTexImage2D:it,compressedTexImage3D:mt,texImage2D:W,texImage3D:re,pixelStorei:ge,getParameter:te,updateUBOMapping:Q,uniformBlockBinding:xe,texStorage2D:k,texStorage3D:A,texSubImage2D:me,texSubImage3D:Rt,compressedTexSubImage2D:je,compressedTexSubImage3D:Xe,scissor:ve,viewport:Z,reset:Ce}}function Z0(i,e,t,a,n,s,r){let c=e.has("WEBGL_multisampled_render_to_texture")?e.get("WEBGL_multisampled_render_to_texture"):null,o=typeof navigator>"u"?!1:/OculusBrowser/g.test(navigator.userAgent),h=new se,d=new WeakMap,b=new Set,m,u=new WeakMap,p=new Set,g=new FinalizationRegistry(k=>p.delete(k)),f=!1;try{f=typeof OffscreenCanvas<"u"&&new OffscreenCanvas(1,1).getContext("2d")!==null}catch{}function l(k,A){return f?new OffscreenCanvas(k,A):os("canvas")}function y(k,A,W){let re=1,te=Xe(k);if((te.width>W||te.height>W)&&(re=W/Math.max(te.width,te.height)),re<1)if(typeof HTMLImageElement<"u"&&k instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&k instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&k instanceof ImageBitmap||typeof VideoFrame<"u"&&k instanceof VideoFrame){let ge=Math.floor(re*te.width),ve=Math.floor(re*te.height);m===void 0&&(m=l(ge,ve));let Z=A?l(ge,ve):m;return Z.width=ge,Z.height=ve,Z.getContext("2d").drawImage(k,0,0,ge,ve),We("WebGLRenderer: Texture has been resized from ("+te.width+"x"+te.height+") to ("+ge+"x"+ve+")."),Z}else return"data"in k&&We("WebGLRenderer: Image in DataTexture is too big ("+te.width+"x"+te.height+")."),k;return k}function _(k){return k.type===va&&(e.has("OES_texture_float_linear")===!1||e.has("EXT_color_buffer_float")===!1)?!1:k.generateMipmaps}function x(k){i.generateMipmap(k)}function M(k){return k.isWebGLCubeRenderTarget?i.TEXTURE_CUBE_MAP:k.isWebGL3DRenderTarget?i.TEXTURE_3D:k.isWebGLArrayRenderTarget||k.isCompressedArrayTexture?i.TEXTURE_2D_ARRAY:i.TEXTURE_2D}function w(k,A,W,re,te,ge=!1){if(k!==null){if(i[k]!==void 0)return i[k];We("WebGLRenderer: Attempt to use non-existing WebGL internal format '"+k+"'")}let ve;re&&(ve=e.get("EXT_texture_norm16"),ve||We("WebGLRenderer: Unable to use normalized textures without EXT_texture_norm16 extension"));let Z=A;if(A===i.RED&&(W===i.FLOAT&&(Z=i.R32F),W===i.HALF_FLOAT&&(Z=i.R16F),W===i.UNSIGNED_BYTE&&(Z=i.R8),W===i.UNSIGNED_SHORT&&ve&&(Z=ve.R16_EXT),W===i.SHORT&&ve&&(Z=ve.R16_SNORM_EXT)),A===i.RED_INTEGER&&(W===i.UNSIGNED_BYTE&&(Z=i.R8UI),W===i.UNSIGNED_SHORT&&(Z=i.R16UI),W===i.UNSIGNED_INT&&(Z=i.R32UI),W===i.BYTE&&(Z=i.R8I),W===i.SHORT&&(Z=i.R16I),W===i.INT&&(Z=i.R32I)),A===i.RG&&(W===i.FLOAT&&(Z=i.RG32F),W===i.HALF_FLOAT&&(Z=i.RG16F),W===i.UNSIGNED_BYTE&&(Z=i.RG8),W===i.UNSIGNED_SHORT&&ve&&(Z=ve.RG16_EXT),W===i.SHORT&&ve&&(Z=ve.RG16_SNORM_EXT)),A===i.RG_INTEGER&&(W===i.UNSIGNED_BYTE&&(Z=i.RG8UI),W===i.UNSIGNED_SHORT&&(Z=i.RG16UI),W===i.UNSIGNED_INT&&(Z=i.RG32UI),W===i.BYTE&&(Z=i.RG8I),W===i.SHORT&&(Z=i.RG16I),W===i.INT&&(Z=i.RG32I)),A===i.RGB_INTEGER&&(W===i.UNSIGNED_BYTE&&(Z=i.RGB8UI),W===i.UNSIGNED_SHORT&&(Z=i.RGB16UI),W===i.UNSIGNED_INT&&(Z=i.RGB32UI),W===i.BYTE&&(Z=i.RGB8I),W===i.SHORT&&(Z=i.RGB16I),W===i.INT&&(Z=i.RGB32I)),A===i.RGBA_INTEGER&&(W===i.UNSIGNED_BYTE&&(Z=i.RGBA8UI),W===i.UNSIGNED_SHORT&&(Z=i.RGBA16UI),W===i.UNSIGNED_INT&&(Z=i.RGBA32UI),W===i.BYTE&&(Z=i.RGBA8I),W===i.SHORT&&(Z=i.RGBA16I),W===i.INT&&(Z=i.RGBA32I)),A===i.RGB&&(W===i.UNSIGNED_SHORT&&ve&&(Z=ve.RGB16_EXT),W===i.SHORT&&ve&&(Z=ve.RGB16_SNORM_EXT),W===i.UNSIGNED_INT_5_9_9_9_REV&&(Z=i.RGB9_E5),W===i.UNSIGNED_INT_10F_11F_11F_REV&&(Z=i.R11F_G11F_B10F)),A===i.RGBA){let Q=ge?rs:ct.getTransfer(te);W===i.FLOAT&&(Z=i.RGBA32F),W===i.HALF_FLOAT&&(Z=i.RGBA16F),W===i.UNSIGNED_BYTE&&(Z=Q===bt?i.SRGB8_ALPHA8:i.RGBA8),W===i.UNSIGNED_SHORT&&ve&&(Z=ve.RGBA16_EXT),W===i.SHORT&&ve&&(Z=ve.RGBA16_SNORM_EXT),W===i.UNSIGNED_SHORT_4_4_4_4&&(Z=i.RGBA4),W===i.UNSIGNED_SHORT_5_5_5_1&&(Z=i.RGB5_A1)}return(Z===i.R16F||Z===i.R32F||Z===i.RG16F||Z===i.RG32F||Z===i.RGBA16F||Z===i.RGBA32F)&&e.get("EXT_color_buffer_float"),Z}function v(k,A){let W;return k?A===null||A===xa||A===ei?W=i.DEPTH24_STENCIL8:A===va?W=i.DEPTH32F_STENCIL8:A===Ui&&(W=i.DEPTH24_STENCIL8,We("DepthTexture: 16 bit depth attachment is not supported with stencil. Using 24-bit attachment.")):A===null||A===xa||A===ei?W=i.DEPTH_COMPONENT24:A===va?W=i.DEPTH_COMPONENT32F:A===Ui&&(W=i.DEPTH_COMPONENT16),W}function S(k,A){return _(k)===!0||k.isFramebufferTexture&&k.minFilter!==vt&&k.minFilter!==At?Math.log2(Math.max(A.width,A.height))+1:k.mipmaps.length>0?k.mipmaps.length:k.isCompressedTexture&&Array.isArray(k.image)?A.mipmaps.length:1}function E(k){let A=new WeakRef(k);a.get(k).__ref=A,p.add(A),g.register(k,A,A)}function R(k){let A=a.get(k).__ref;A!==void 0&&(p.delete(A),g.unregister(A))}function I(k){C(k.target)}function N(k){L(k.target)}function C(k){k.removeEventListener("dispose",I),R(k),U(k),k.isVideoTexture&&d.delete(k),k.isHTMLTexture&&b.delete(k)}function L(k){k.removeEventListener("dispose",N),R(k),H(k)}function F(){for(let k of p){let A=k.deref();A!==void 0&&(A.isRenderTarget===!0?L(A):C(A))}p.clear(),b.clear()}function U(k){let A=a.get(k);if(A.__webglInit===void 0)return;let W=k.source,re=u.get(W);if(re){let te=re[A.__cacheKey];te.usedTimes--,te.usedTimes===0&&D(k),Object.keys(re).length===0&&u.delete(W)}a.remove(k)}function D(k){let A=a.get(k);i.deleteTexture(A.__webglTexture);let W=k.source,re=u.get(W);delete re[A.__cacheKey],r.memory.textures--}function H(k){let A=a.get(k);A.__depthDisposeCallback&&A.__depthDisposeCallback();let W=k.depthTexture;if(W&&W.renderTarget===k&&C(W),k.isWebGLCubeRenderTarget)for(let te=0;te<6;te++){if(Array.isArray(A.__webglFramebuffer[te]))for(let ge=0;ge<A.__webglFramebuffer[te].length;ge++)i.deleteFramebuffer(A.__webglFramebuffer[te][ge]);else i.deleteFramebuffer(A.__webglFramebuffer[te]);A.__webglDepthbuffer&&i.deleteRenderbuffer(A.__webglDepthbuffer[te])}else{if(Array.isArray(A.__webglFramebuffer))for(let te=0;te<A.__webglFramebuffer.length;te++)i.deleteFramebuffer(A.__webglFramebuffer[te]);else i.deleteFramebuffer(A.__webglFramebuffer);if(A.__webglDepthbuffer&&i.deleteRenderbuffer(A.__webglDepthbuffer),A.__webglMultisampledFramebuffer&&i.deleteFramebuffer(A.__webglMultisampledFramebuffer),A.__webglColorRenderbuffer)for(let te=0;te<A.__webglColorRenderbuffer.length;te++)A.__webglColorRenderbuffer[te]&&i.deleteRenderbuffer(A.__webglColorRenderbuffer[te]);A.__webglDepthRenderbuffer&&i.deleteRenderbuffer(A.__webglDepthRenderbuffer)}let re=k.textures;for(let te=0,ge=re.length;te<ge;te++){let ve=a.get(re[te]);ve.__webglTexture&&(i.deleteTexture(ve.__webglTexture),r.memory.textures--),a.remove(re[te])}a.remove(k)}let G=0;function V(){G=0}function $(){return G}function ne(k){G=k}function Ie(){let k=G;return k>=n.maxTextures&&We("WebGLTextures: Trying to use "+(k+1)+" texture units while this GPU supports only "+n.maxTextures),G+=1,k}function P(k){let A=[];return A.push(k.wrapS),A.push(k.wrapT),A.push(k.wrapR||0),A.push(k.magFilter),A.push(k.minFilter),A.push(k.anisotropy),A.push(k.internalFormat),A.push(k.format),A.push(k.type),A.push(k.generateMipmaps),A.push(k.mipmapsAutoUpdate),A.push(k.premultiplyAlpha),A.push(k.flipY),A.push(k.unpackAlignment),A.push(k.colorSpace),A.join()}function X(k,A){let W=a.get(k);if(k.isVideoTexture&&Rt(k),k.isRenderTargetTexture===!1&&k.isExternalTexture!==!0&&k.version>0&&W.__version!==k.version){let re=k.image;if(re===null)We("WebGLRenderer: Texture marked for update but no image data found.");else if(re.complete===!1)We("WebGLRenderer: Texture marked for update but image is incomplete");else{he(W,k,A);return}}else k.isExternalTexture&&(W.__webglTexture=k.sourceTexture?k.sourceTexture:null);t.bindTexture(i.TEXTURE_2D,W.__webglTexture,i.TEXTURE0+A)}function ae(k,A){let W=a.get(k);if(k.isRenderTargetTexture===!1&&k.version>0&&W.__version!==k.version){he(W,k,A);return}else k.isExternalTexture&&(W.__webglTexture=k.sourceTexture?k.sourceTexture:null);t.bindTexture(i.TEXTURE_2D_ARRAY,W.__webglTexture,i.TEXTURE0+A)}function be(k,A){let W=a.get(k);if(k.isRenderTargetTexture===!1&&k.version>0&&W.__version!==k.version){he(W,k,A);return}t.bindTexture(i.TEXTURE_3D,W.__webglTexture,i.TEXTURE0+A)}function ie(k,A){let W=a.get(k);if(k.version>0&&W.__version!==k.version){Te(W,k,A);return}t.bindTexture(i.TEXTURE_CUBE_MAP,W.__webglTexture,i.TEXTURE0+A)}let Ee={[Va]:i.REPEAT,[Ha]:i.CLAMP_TO_EDGE,[Ai]:i.MIRRORED_REPEAT},Je={[vt]:i.NEAREST,[fo]:i.NEAREST_MIPMAP_NEAREST,[Ch]:i.NEAREST_MIPMAP_LINEAR,[At]:i.LINEAR,[wd]:i.LINEAR_MIPMAP_NEAREST,[ga]:i.LINEAR_MIPMAP_LINEAR},de={[Td]:i.NEVER,[Uh]:i.ALWAYS,[Rd]:i.LESS,[Us]:i.LEQUAL,[Id]:i.EQUAL,[zh]:i.GEQUAL,[Cd]:i.GREATER,[kd]:i.NOTEQUAL};function Be(k,A){let W=A.magFilter,re=A.minFilter;if(A.type===va&&A.format!==Wa&&A.format!==$a&&e.has("OES_texture_float_linear")===!1&&((W!==vt||re!==vt&&re!==fo)&&wa("WebGLRenderer: Unable to use linear filtering with floating point textures. OES_texture_float_linear not supported on this device. Falling back to nearest filtering."),W=vt,re=re!==vt&&re!==At&&A.mipmaps.length>0?fo:vt),i.texParameteri(k,i.TEXTURE_WRAP_S,Ee[A.wrapS]),i.texParameteri(k,i.TEXTURE_WRAP_T,Ee[A.wrapT]),(k===i.TEXTURE_3D||k===i.TEXTURE_2D_ARRAY)&&i.texParameteri(k,i.TEXTURE_WRAP_R,Ee[A.wrapR]),i.texParameteri(k,i.TEXTURE_MAG_FILTER,Je[W]),i.texParameteri(k,i.TEXTURE_MIN_FILTER,Je[re]),A.compareFunction&&(i.texParameteri(k,i.TEXTURE_COMPARE_MODE,i.COMPARE_REF_TO_TEXTURE),i.texParameteri(k,i.TEXTURE_COMPARE_FUNC,de[A.compareFunction])),e.has("EXT_texture_filter_anisotropic")===!0){if(A.magFilter===vt||A.minFilter!==Ch&&A.minFilter!==ga||A.type===va&&e.has("OES_texture_float_linear")===!1)return;if(A.anisotropy>1||a.get(A).__currentAnisotropy){let te=e.get("EXT_texture_filter_anisotropic");i.texParameterf(k,te.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(A.anisotropy,n.getMaxAnisotropy())),a.get(A).__currentAnisotropy=A.anisotropy}}}function Ze(k,A){let W=!1;k.__webglInit===void 0&&(k.__webglInit=!0,A.addEventListener("dispose",I),E(A));let re=A.source,te=u.get(re);te===void 0&&(te={},u.set(re,te));let ge=P(A);if(ge!==k.__cacheKey){te[ge]===void 0&&(te[ge]={texture:i.createTexture(),usedTimes:0},r.memory.textures++,W=!0),te[ge].usedTimes++;let ve=te[k.__cacheKey];ve!==void 0&&(te[k.__cacheKey].usedTimes--,ve.usedTimes===0&&D(A)),k.__cacheKey=ge,k.__webglTexture=te[ge].texture}return W}function ee(k,A,W){return Math.floor(Math.floor(k/W)/A)}function fe(k,A,W,re){let ge=k.updateRanges;if(ge.length===0)t.texSubImage2D(i.TEXTURE_2D,0,0,0,A.width,A.height,W,re,A.data);else{ge.sort((Ce,z)=>Ce.start-z.start);let ve=0;for(let Ce=1;Ce<ge.length;Ce++){let z=ge[ve],Y=ge[Ce],oe=z.start+z.count,ue=ee(Y.start,A.width,4),_e=ee(z.start,A.width,4);Y.start<=oe+1&&ue===_e&&ee(Y.start+Y.count-1,A.width,4)===ue?z.count=Math.max(z.count,Y.start+Y.count-z.start):(++ve,ge[ve]=Y)}ge.length=ve+1;let Z=t.getParameter(i.UNPACK_ROW_LENGTH),Q=t.getParameter(i.UNPACK_SKIP_PIXELS),xe=t.getParameter(i.UNPACK_SKIP_ROWS);t.pixelStorei(i.UNPACK_ROW_LENGTH,A.width);for(let Ce=0,z=ge.length;Ce<z;Ce++){let Y=ge[Ce],oe=Math.floor(Y.start/4),ue=Math.ceil(Y.count/4),_e=oe%A.width,we=Math.floor(oe/A.width),Ve=ue,ce=1;t.pixelStorei(i.UNPACK_SKIP_PIXELS,_e),t.pixelStorei(i.UNPACK_SKIP_ROWS,we),t.texSubImage2D(i.TEXTURE_2D,0,_e,we,Ve,ce,W,re,A.data)}k.clearUpdateRanges(),t.pixelStorei(i.UNPACK_ROW_LENGTH,Z),t.pixelStorei(i.UNPACK_SKIP_PIXELS,Q),t.pixelStorei(i.UNPACK_SKIP_ROWS,xe)}}function he(k,A,W){let re=i.TEXTURE_2D;(A.isDataArrayTexture||A.isCompressedArrayTexture)&&(re=i.TEXTURE_2D_ARRAY),A.isData3DTexture&&(re=i.TEXTURE_3D);let te=Ze(k,A),ge=A.source;t.bindTexture(re,k.__webglTexture,i.TEXTURE0+W);let ve=a.get(ge);if(ge.version!==ve.__version||te===!0){if(t.activeTexture(i.TEXTURE0+W),(typeof ImageBitmap<"u"&&A.image instanceof ImageBitmap)===!1){let ce=ct.getPrimaries(ct.workingColorSpace),$e=A.colorSpace===Kt?null:ct.getPrimaries(A.colorSpace),Fe=A.colorSpace===Kt||ce===$e?i.NONE:i.BROWSER_DEFAULT_WEBGL;t.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,A.flipY),t.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,A.premultiplyAlpha),t.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,Fe)}t.pixelStorei(i.UNPACK_ALIGNMENT,A.unpackAlignment);let Q=y(A.image,!1,n.maxTextureSize);Q=je(A,Q);let xe=s.convert(A.format,A.colorSpace),Ce=s.convert(A.type),z=w(A.internalFormat,xe,Ce,A.normalized,A.colorSpace,A.isVideoTexture);Be(re,A);let Y,oe=A.mipmaps,ue=A.isVideoTexture!==!0,_e=ve.__version===void 0||te===!0,we=ge.dataReady,Ve=S(A,Q);if(A.isDepthTexture)z=v(A.format===$a,A.type),_e&&(ue?t.texStorage2D(i.TEXTURE_2D,1,z,Q.width,Q.height):t.texImage2D(i.TEXTURE_2D,0,z,Q.width,Q.height,0,xe,Ce,null));else if(A.isDataTexture)if(oe.length>0){ue&&_e&&t.texStorage2D(i.TEXTURE_2D,Ve,z,oe[0].width,oe[0].height);for(let ce=0,$e=oe.length;ce<$e;ce++)Y=oe[ce],ue?we&&t.texSubImage2D(i.TEXTURE_2D,ce,0,0,Y.width,Y.height,xe,Ce,Y.data):t.texImage2D(i.TEXTURE_2D,ce,z,Y.width,Y.height,0,xe,Ce,Y.data);A.generateMipmaps=!1}else ue?(_e&&t.texStorage2D(i.TEXTURE_2D,Ve,z,Q.width,Q.height),we&&fe(A,Q,xe,Ce)):t.texImage2D(i.TEXTURE_2D,0,z,Q.width,Q.height,0,xe,Ce,Q.data);else if(A.isCompressedTexture)if(A.isCompressedArrayTexture){ue&&_e&&t.texStorage3D(i.TEXTURE_2D_ARRAY,Ve,z,oe[0].width,oe[0].height,Q.depth);for(let ce=0,$e=oe.length;ce<$e;ce++)if(Y=oe[ce],A.format!==la)if(xe!==null)if(ue){if(we)if(A.layerUpdates.size>0){let Fe=Wh(Y.width,Y.height,A.format,A.type);for(let Se of A.layerUpdates){let et=Y.data.subarray(Se*Fe/Y.data.BYTES_PER_ELEMENT,(Se+1)*Fe/Y.data.BYTES_PER_ELEMENT);t.compressedTexSubImage3D(i.TEXTURE_2D_ARRAY,ce,0,0,Se,Y.width,Y.height,1,xe,et)}}else t.compressedTexSubImage3D(i.TEXTURE_2D_ARRAY,ce,0,0,0,Y.width,Y.height,Q.depth,xe,Y.data)}else t.compressedTexImage3D(i.TEXTURE_2D_ARRAY,ce,z,Y.width,Y.height,Q.depth,0,Y.data,0,0);else We("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()");else ue?we&&t.texSubImage3D(i.TEXTURE_2D_ARRAY,ce,0,0,0,Y.width,Y.height,Q.depth,xe,Ce,Y.data):t.texImage3D(i.TEXTURE_2D_ARRAY,ce,z,Y.width,Y.height,Q.depth,0,xe,Ce,Y.data);A.layerUpdates.size>0&&A.clearLayerUpdates()}else{ue&&_e&&t.texStorage2D(i.TEXTURE_2D,Ve,z,oe[0].width,oe[0].height);for(let ce=0,$e=oe.length;ce<$e;ce++)Y=oe[ce],A.format!==la?xe!==null?ue?we&&t.compressedTexSubImage2D(i.TEXTURE_2D,ce,0,0,Y.width,Y.height,xe,Y.data):t.compressedTexImage2D(i.TEXTURE_2D,ce,z,Y.width,Y.height,0,Y.data):We("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()"):ue?we&&t.texSubImage2D(i.TEXTURE_2D,ce,0,0,Y.width,Y.height,xe,Ce,Y.data):t.texImage2D(i.TEXTURE_2D,ce,z,Y.width,Y.height,0,xe,Ce,Y.data)}else if(A.isDataArrayTexture)if(ue){if(_e&&t.texStorage3D(i.TEXTURE_2D_ARRAY,Ve,z,Q.width,Q.height,Q.depth),we)if(A.layerUpdates.size>0){let ce=Wh(Q.width,Q.height,A.format,A.type);for(let $e of A.layerUpdates){let Fe=Q.data.subarray($e*ce/Q.data.BYTES_PER_ELEMENT,($e+1)*ce/Q.data.BYTES_PER_ELEMENT);t.texSubImage3D(i.TEXTURE_2D_ARRAY,0,0,0,$e,Q.width,Q.height,1,xe,Ce,Fe)}A.clearLayerUpdates()}else t.texSubImage3D(i.TEXTURE_2D_ARRAY,0,0,0,0,Q.width,Q.height,Q.depth,xe,Ce,Q.data)}else t.texImage3D(i.TEXTURE_2D_ARRAY,0,z,Q.width,Q.height,Q.depth,0,xe,Ce,Q.data);else if(A.isData3DTexture)ue?(_e&&t.texStorage3D(i.TEXTURE_3D,Ve,z,Q.width,Q.height,Q.depth),we&&t.texSubImage3D(i.TEXTURE_3D,0,0,0,0,Q.width,Q.height,Q.depth,xe,Ce,Q.data)):t.texImage3D(i.TEXTURE_3D,0,z,Q.width,Q.height,Q.depth,0,xe,Ce,Q.data);else if(A.isFramebufferTexture){if(_e)if(ue)t.texStorage2D(i.TEXTURE_2D,Ve,z,Q.width,Q.height);else{let ce=Q.width,$e=Q.height;for(let Fe=0;Fe<Ve;Fe++)t.texImage2D(i.TEXTURE_2D,Fe,z,ce,$e,0,xe,Ce,null),ce>>=1,$e>>=1}}else if(A.isHTMLTexture){if(typeof i.texElementSubImage2D=="function"){let ce=i.canvas;if(ce.getAttribute("content")!=="drawable"&&ce.setAttribute("content","drawable"),Q.hasAttribute("drawable")||Q.setAttribute("drawable",""),Q.parentNode!==ce){ce.appendChild(Q),b.add(A),ce.onpaint=et=>{let kt=et.changedElements;for(let Ra of b)kt.includes(Ra.image)&&(Ra.needsUpdate=!0)},ce.requestPaint();return}let $e;try{$e=ce.getElementImageDefaultSize(Q)}catch(et){if(et.name!=="InvalidStateError")throw et;ce.requestPaint();return}let Fe=Math.ceil($e.width),Se=Math.ceil($e.height);if(Fe===0||Se===0)return;(_e||k.__width!==Fe||k.__height!==Se)&&(t.texImage2D(i.TEXTURE_2D,0,i.RGBA8,Fe,Se,0,i.RGBA,i.UNSIGNED_BYTE,null),k.__width=Fe,k.__height=Se),i.texElementSubImage2D(i.TEXTURE_2D,0,0,0,Q,{width:Fe,height:Se}),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_MIN_FILTER,i.LINEAR),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_WRAP_S,i.CLAMP_TO_EDGE),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_WRAP_T,i.CLAMP_TO_EDGE)}}else if(oe.length>0){if(ue&&_e){let ce=Xe(oe[0]);t.texStorage2D(i.TEXTURE_2D,Ve,z,ce.width,ce.height)}for(let ce=0,$e=oe.length;ce<$e;ce++)Y=oe[ce],ue?we&&t.texSubImage2D(i.TEXTURE_2D,ce,0,0,xe,Ce,Y):t.texImage2D(i.TEXTURE_2D,ce,z,xe,Ce,Y);A.generateMipmaps=!1}else if(ue){if(_e){let ce=Xe(Q);t.texStorage2D(i.TEXTURE_2D,Ve,z,ce.width,ce.height)}we&&t.texSubImage2D(i.TEXTURE_2D,0,0,0,xe,Ce,Q)}else t.texImage2D(i.TEXTURE_2D,0,z,xe,Ce,Q);_(A)&&A.mipmapsAutoUpdate===!0&&x(re),ve.__version=ge.version,A.onUpdate&&A.onUpdate(A)}k.__version=A.version}function Te(k,A,W){if(A.image.length!==6)return;let re=Ze(k,A),te=A.source;t.bindTexture(i.TEXTURE_CUBE_MAP,k.__webglTexture,i.TEXTURE0+W);let ge=a.get(te);if(te.version!==ge.__version||re===!0){t.activeTexture(i.TEXTURE0+W);let ve=ct.getPrimaries(ct.workingColorSpace),Z=A.colorSpace===Kt?null:ct.getPrimaries(A.colorSpace),Q=A.colorSpace===Kt||ve===Z?i.NONE:i.BROWSER_DEFAULT_WEBGL;t.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,A.flipY),t.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,A.premultiplyAlpha),t.pixelStorei(i.UNPACK_ALIGNMENT,A.unpackAlignment),t.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,Q);let xe=A.isCompressedTexture||A.image[0].isCompressedTexture,Ce=A.image[0]&&A.image[0].isDataTexture,z=[];for(let Se=0;Se<6;Se++)!xe&&!Ce?z[Se]=y(A.image[Se],!0,n.maxCubemapSize):z[Se]=Ce?A.image[Se].image:A.image[Se],z[Se]=je(A,z[Se]);let Y=z[0],oe=s.convert(A.format,A.colorSpace),ue=s.convert(A.type),_e=w(A.internalFormat,oe,ue,A.normalized,A.colorSpace),we=A.isVideoTexture!==!0,Ve=ge.__version===void 0||re===!0,ce=te.dataReady,$e=S(A,Y);Be(i.TEXTURE_CUBE_MAP,A);let Fe;if(A.isDepthTexture){if(_e=v(A.format===$a,A.type),Ve)if(we)t.texStorage2D(i.TEXTURE_CUBE_MAP,1,_e,Y.width,Y.height);else for(let Se=0;Se<6;Se++)t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Se,0,_e,Y.width,Y.height,0,oe,ue,null)}else if(xe){we&&Ve&&t.texStorage2D(i.TEXTURE_CUBE_MAP,$e,_e,Y.width,Y.height);for(let Se=0;Se<6;Se++){Fe=z[Se].mipmaps;for(let et=0;et<Fe.length;et++){let kt=Fe[et];A.format!==la?oe!==null?we?ce&&t.compressedTexSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Se,et,0,0,kt.width,kt.height,oe,kt.data):t.compressedTexImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Se,et,_e,kt.width,kt.height,0,kt.data):We("WebGLRenderer: Attempt to load unsupported compressed texture format in .setTextureCube()"):we?ce&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Se,et,0,0,kt.width,kt.height,oe,ue,kt.data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Se,et,_e,kt.width,kt.height,0,oe,ue,kt.data)}}}else{if(Fe=A.mipmaps,we&&Ve){Fe.length>0&&$e++;let Se=Xe(z[0]);t.texStorage2D(i.TEXTURE_CUBE_MAP,$e,_e,Se.width,Se.height)}for(let Se=0;Se<6;Se++)if(Ce){we?ce&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Se,0,0,0,z[Se].width,z[Se].height,oe,ue,z[Se].data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Se,0,_e,z[Se].width,z[Se].height,0,oe,ue,z[Se].data);for(let et=0;et<Fe.length;et++){let Ra=Fe[et].image[Se].image;we?ce&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Se,et+1,0,0,Ra.width,Ra.height,oe,ue,Ra.data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Se,et+1,_e,Ra.width,Ra.height,0,oe,ue,Ra.data)}}else{we?ce&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Se,0,0,0,oe,ue,z[Se]):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Se,0,_e,oe,ue,z[Se]);for(let et=0;et<Fe.length;et++){let kt=Fe[et];we?ce&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Se,et+1,0,0,oe,ue,kt.image[Se]):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Se,et+1,_e,oe,ue,kt.image[Se])}}}_(A)&&A.mipmapsAutoUpdate===!0&&x(i.TEXTURE_CUBE_MAP),ge.__version=te.version,A.onUpdate&&A.onUpdate(A)}k.__version=A.version}function le(k,A,W,re,te,ge){let ve=s.convert(W.format,W.colorSpace),Z=s.convert(W.type),Q=w(W.internalFormat,ve,Z,W.normalized,W.colorSpace),xe=a.get(A),Ce=a.get(W);if(Ce.__renderTarget=A,!xe.__hasExternalTextures){let z=Math.max(1,A.width>>ge),Y=Math.max(1,A.height>>ge);te===i.TEXTURE_3D||te===i.TEXTURE_2D_ARRAY?t.texImage3D(te,ge,Q,z,Y,A.depth,0,ve,Z,null):t.texImage2D(te,ge,Q,z,Y,0,ve,Z,null)}t.bindFramebuffer(i.FRAMEBUFFER,k),me(A)?c.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,re,te,Ce.__webglTexture,0,mt(A)):(te===i.TEXTURE_2D||te>=i.TEXTURE_CUBE_MAP_POSITIVE_X&&te<=i.TEXTURE_CUBE_MAP_NEGATIVE_Z)&&i.framebufferTexture2D(i.FRAMEBUFFER,re,te,Ce.__webglTexture,ge),t.bindFramebuffer(i.FRAMEBUFFER,null)}function Ge(k,A,W){if(i.bindRenderbuffer(i.RENDERBUFFER,k),A.depthBuffer){let re=A.depthTexture,te=re&&re.isDepthTexture?re.type:null,ge=v(A.stencilBuffer,te),ve=A.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;me(A)?c.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,mt(A),ge,A.width,A.height):W?i.renderbufferStorageMultisample(i.RENDERBUFFER,mt(A),ge,A.width,A.height):i.renderbufferStorage(i.RENDERBUFFER,ge,A.width,A.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,ve,i.RENDERBUFFER,k)}else{let re=A.textures;for(let te=0;te<re.length;te++){let ge=re[te],ve=s.convert(ge.format,ge.colorSpace),Z=s.convert(ge.type),Q=w(ge.internalFormat,ve,Z,ge.normalized,ge.colorSpace);me(A)?c.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,mt(A),Q,A.width,A.height):W?i.renderbufferStorageMultisample(i.RENDERBUFFER,mt(A),Q,A.width,A.height):i.renderbufferStorage(i.RENDERBUFFER,Q,A.width,A.height)}}i.bindRenderbuffer(i.RENDERBUFFER,null)}function De(k,A,W){let re=A.isWebGLCubeRenderTarget===!0;if(t.bindFramebuffer(i.FRAMEBUFFER,k),!(A.depthTexture&&A.depthTexture.isDepthTexture))throw new Error("THREE.WebGLTextures: renderTarget.depthTexture must be an instance of THREE.DepthTexture.");let te=a.get(A.depthTexture);te.__renderTarget=A;let ge=re?A.depthTexture.image[0]:A.depthTexture.image;(!te.__webglTexture||ge.width!==A.width||ge.height!==A.height)&&(ge.width=A.width,ge.height=A.height,A.depthTexture.needsUpdate=!0),re?ie(A.depthTexture,0):X(A.depthTexture,0);let ve=te.__webglTexture,Z=mt(A),Q=re?i.TEXTURE_CUBE_MAP_POSITIVE_X+W:i.TEXTURE_2D,xe=A.depthTexture.format===$a?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;if(A.depthTexture.format===Wa)me(A)?c.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,xe,Q,ve,0,Z):i.framebufferTexture2D(i.FRAMEBUFFER,xe,Q,ve,0);else if(A.depthTexture.format===$a)me(A)?c.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,xe,Q,ve,0,Z):i.framebufferTexture2D(i.FRAMEBUFFER,xe,Q,ve,0);else throw new Error("THREE.WebGLTextures: Unknown depthTexture format.")}function nt(k){let A=a.get(k),W=k.isWebGLCubeRenderTarget===!0;if(A.__boundDepthTexture!==k.depthTexture){let re=k.depthTexture;if(A.__depthDisposeCallback&&A.__depthDisposeCallback(),re){let te=()=>{delete A.__boundDepthTexture,delete A.__depthDisposeCallback,re.removeEventListener("dispose",te)};re.addEventListener("dispose",te),A.__depthDisposeCallback=te}A.__boundDepthTexture=re}if(k.depthTexture&&!A.__autoAllocateDepthBuffer)if(W)for(let re=0;re<6;re++)De(A.__webglFramebuffer[re],k,re);else k.texture.mipmaps.length>0?De(A.__webglFramebuffer[0],k,0):De(A.__webglFramebuffer,k,0);else if(W){A.__webglDepthbuffer=[];for(let re=0;re<6;re++)if(t.bindFramebuffer(i.FRAMEBUFFER,A.__webglFramebuffer[re]),A.__webglDepthbuffer[re]===void 0)A.__webglDepthbuffer[re]=i.createRenderbuffer(),Ge(A.__webglDepthbuffer[re],k,!1);else{let te=k.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,ge=A.__webglDepthbuffer[re];i.bindRenderbuffer(i.RENDERBUFFER,ge),i.framebufferRenderbuffer(i.FRAMEBUFFER,te,i.RENDERBUFFER,ge)}}else if(k.texture.mipmaps.length>0?t.bindFramebuffer(i.FRAMEBUFFER,A.__webglFramebuffer[0]):t.bindFramebuffer(i.FRAMEBUFFER,A.__webglFramebuffer),A.__webglDepthbuffer===void 0)A.__webglDepthbuffer=i.createRenderbuffer(),Ge(A.__webglDepthbuffer,k,!1);else{let te=k.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,ge=A.__webglDepthbuffer;i.bindRenderbuffer(i.RENDERBUFFER,ge),i.framebufferRenderbuffer(i.FRAMEBUFFER,te,i.RENDERBUFFER,ge)}t.bindFramebuffer(i.FRAMEBUFFER,null)}function rt(k,A,W){let re=a.get(k);A!==void 0&&le(re.__webglFramebuffer,k,k.texture,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,0),W!==void 0&&nt(k)}function ft(k){let A=k.texture,W=a.get(k),re=a.get(A);k.addEventListener("dispose",N),E(k);let te=k.textures,ge=k.isWebGLCubeRenderTarget===!0,ve=te.length>1;if(ve||(re.__webglTexture===void 0&&(re.__webglTexture=i.createTexture()),re.__version=A.version,r.memory.textures++),ge){W.__webglFramebuffer=[];for(let Z=0;Z<6;Z++)if(A.mipmaps.length>0){W.__webglFramebuffer[Z]=[];for(let Q=0;Q<A.mipmaps.length;Q++)W.__webglFramebuffer[Z][Q]=i.createFramebuffer()}else W.__webglFramebuffer[Z]=i.createFramebuffer()}else{if(A.mipmaps.length>0){W.__webglFramebuffer=[];for(let Z=0;Z<A.mipmaps.length;Z++)W.__webglFramebuffer[Z]=i.createFramebuffer()}else W.__webglFramebuffer=i.createFramebuffer();if(ve)for(let Z=0,Q=te.length;Z<Q;Z++){let xe=a.get(te[Z]);xe.__webglTexture===void 0&&(xe.__webglTexture=i.createTexture(),r.memory.textures++)}if(k.samples>0&&me(k)===!1){W.__webglMultisampledFramebuffer=i.createFramebuffer(),W.__webglColorRenderbuffer=[],t.bindFramebuffer(i.FRAMEBUFFER,W.__webglMultisampledFramebuffer);for(let Z=0;Z<te.length;Z++){let Q=te[Z];W.__webglColorRenderbuffer[Z]=i.createRenderbuffer(),i.bindRenderbuffer(i.RENDERBUFFER,W.__webglColorRenderbuffer[Z]);let xe=s.convert(Q.format,Q.colorSpace),Ce=s.convert(Q.type),z=w(Q.internalFormat,xe,Ce,Q.normalized,Q.colorSpace,k.isXRRenderTarget===!0),Y=mt(k);i.renderbufferStorageMultisample(i.RENDERBUFFER,Y,z,k.width,k.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+Z,i.RENDERBUFFER,W.__webglColorRenderbuffer[Z])}i.bindRenderbuffer(i.RENDERBUFFER,null),k.depthBuffer&&(W.__webglDepthRenderbuffer=i.createRenderbuffer(),Ge(W.__webglDepthRenderbuffer,k,!0)),t.bindFramebuffer(i.FRAMEBUFFER,null)}}if(ge){t.bindTexture(i.TEXTURE_CUBE_MAP,re.__webglTexture),Be(i.TEXTURE_CUBE_MAP,A);for(let Z=0;Z<6;Z++)if(A.mipmaps.length>0)for(let Q=0;Q<A.mipmaps.length;Q++)le(W.__webglFramebuffer[Z][Q],k,A,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+Z,Q);else le(W.__webglFramebuffer[Z],k,A,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+Z,0);_(A)?x(i.TEXTURE_CUBE_MAP):A.mipmaps.length>0&&i.texParameteri(i.TEXTURE_CUBE_MAP,i.TEXTURE_MAX_LEVEL,A.mipmaps.length-1),t.unbindTexture()}else if(ve){for(let Z=0,Q=te.length;Z<Q;Z++){let xe=te[Z],Ce=a.get(xe),z=i.TEXTURE_2D;(k.isWebGL3DRenderTarget||k.isWebGLArrayRenderTarget)&&(z=k.isWebGL3DRenderTarget?i.TEXTURE_3D:i.TEXTURE_2D_ARRAY),t.bindTexture(z,Ce.__webglTexture),Be(z,xe),le(W.__webglFramebuffer,k,xe,i.COLOR_ATTACHMENT0+Z,z,0),_(xe)&&x(z)}t.unbindTexture()}else{let Z=i.TEXTURE_2D;if((k.isWebGL3DRenderTarget||k.isWebGLArrayRenderTarget)&&(Z=k.isWebGL3DRenderTarget?i.TEXTURE_3D:i.TEXTURE_2D_ARRAY),t.bindTexture(Z,re.__webglTexture),Be(Z,A),A.mipmaps.length>0)for(let Q=0;Q<A.mipmaps.length;Q++)le(W.__webglFramebuffer[Q],k,A,i.COLOR_ATTACHMENT0,Z,Q);else le(W.__webglFramebuffer,k,A,i.COLOR_ATTACHMENT0,Z,0);_(A)?x(Z):A.mipmaps.length>0&&i.texParameteri(Z,i.TEXTURE_MAX_LEVEL,A.mipmaps.length-1),t.unbindTexture()}k.depthBuffer&&nt(k)}function j(k){let A=k.textures;for(let W=0,re=A.length;W<re;W++){let te=A[W];if(_(te)&&te.mipmapsAutoUpdate===!0){let ge=M(k),ve=a.get(te).__webglTexture;t.bindTexture(ge,ve),x(ge),t.unbindTexture()}}}let Ct=[];function it(k){if(k.samples>0){if(me(k)===!1){let A=k.textures,W=k.width,re=k.height,te=i.COLOR_BUFFER_BIT,ge=k.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,ve=a.get(k),Z=A.length>1;if(Z)for(let xe=0;xe<A.length;xe++)t.bindFramebuffer(i.FRAMEBUFFER,ve.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+xe,i.RENDERBUFFER,null),t.bindFramebuffer(i.FRAMEBUFFER,ve.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+xe,i.TEXTURE_2D,null,0);t.bindFramebuffer(i.READ_FRAMEBUFFER,ve.__webglMultisampledFramebuffer),k.texture.mipmaps.length>0?t.bindFramebuffer(i.DRAW_FRAMEBUFFER,ve.__webglFramebuffer[0]):t.bindFramebuffer(i.DRAW_FRAMEBUFFER,ve.__webglFramebuffer);for(let xe=0;xe<A.length;xe++){if(k.resolveDepthBuffer&&(k.depthBuffer&&(te|=i.DEPTH_BUFFER_BIT),k.stencilBuffer&&k.resolveStencilBuffer&&(te|=i.STENCIL_BUFFER_BIT)),Z){i.framebufferRenderbuffer(i.READ_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.RENDERBUFFER,ve.__webglColorRenderbuffer[xe]);let Ce=a.get(A[xe]).__webglTexture;i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,Ce,0)}i.blitFramebuffer(0,0,W,re,0,0,W,re,te,i.NEAREST),o===!0&&(Ct.length=0,Ct.push(i.COLOR_ATTACHMENT0+xe),k.depthBuffer&&k.storeMultisampledDepthBuffer===!1&&Ct.push(ge),i.invalidateFramebuffer(i.READ_FRAMEBUFFER,Ct))}if(t.bindFramebuffer(i.READ_FRAMEBUFFER,null),t.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),Z)for(let xe=0;xe<A.length;xe++){t.bindFramebuffer(i.FRAMEBUFFER,ve.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+xe,i.RENDERBUFFER,ve.__webglColorRenderbuffer[xe]);let Ce=a.get(A[xe]).__webglTexture;t.bindFramebuffer(i.FRAMEBUFFER,ve.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+xe,i.TEXTURE_2D,Ce,0)}t.bindFramebuffer(i.DRAW_FRAMEBUFFER,ve.__webglMultisampledFramebuffer)}else if(k.depthBuffer&&k.storeMultisampledDepthBuffer===!1&&o){let A=k.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;i.invalidateFramebuffer(i.DRAW_FRAMEBUFFER,[A])}}}function mt(k){return Math.min(n.maxSamples,k.samples)}function me(k){let A=a.get(k);return k.samples>0&&e.has("WEBGL_multisampled_render_to_texture")===!0&&A.__useRenderToTexture!==!1}function Rt(k){let A=r.render.frame;d.get(k)!==A&&(d.set(k,A),k.update())}function je(k,A){let W=k.colorSpace,re=k.format,te=k.type;return k.isCompressedTexture===!0||k.isVideoTexture===!0||W!==Xn&&W!==Kt&&(ct.getTransfer(W)===bt?(re!==la||te!==ca)&&We("WebGLTextures: sRGB encoded textures have to use RGBAFormat and UnsignedByteType."):He("WebGLTextures: Unsupported texture color space:",W)),A}function Xe(k){return typeof HTMLImageElement<"u"&&k instanceof HTMLImageElement?(h.width=k.naturalWidth||k.width,h.height=k.naturalHeight||k.height):typeof VideoFrame<"u"&&k instanceof VideoFrame?(h.width=k.displayWidth,h.height=k.displayHeight):(h.width=k.width,h.height=k.height),h}this.allocateTextureUnit=Ie,this.resetTextureUnits=V,this.getTextureUnits=$,this.setTextureUnits=ne,this.setTexture2D=X,this.setTexture2DArray=ae,this.setTexture3D=be,this.setTextureCube=ie,this.rebindTextures=rt,this.setupRenderTarget=ft,this.updateRenderTargetMipmap=j,this.updateMultisampleRenderTarget=it,this.setupDepthRenderbuffer=nt,this.setupFrameBufferTexture=le,this.useMultisampledRTT=me,this.dispose=F}function Q0(i,e){function t(a,n=Kt){let s,r=ct.getTransfer(n);if(a===ca)return i.UNSIGNED_BYTE;if(a===bo)return i.UNSIGNED_SHORT_4_4_4_4;if(a===po)return i.UNSIGNED_SHORT_5_5_5_1;if(a===Nh)return i.UNSIGNED_INT_5_9_9_9_REV;if(a===Fh)return i.UNSIGNED_INT_10F_11F_11F_REV;if(a===kh)return i.BYTE;if(a===Ph)return i.SHORT;if(a===Ui)return i.UNSIGNED_SHORT;if(a===uo)return i.INT;if(a===xa)return i.UNSIGNED_INT;if(a===va)return i.FLOAT;if(a===ha)return i.HALF_FLOAT;if(a===Dh)return i.ALPHA;if(a===Lh)return i.RGB;if(a===la)return i.RGBA;if(a===Wa)return i.DEPTH_COMPONENT;if(a===$a)return i.DEPTH_STENCIL;if(a===mo)return i.RED;if(a===go)return i.RED_INTEGER;if(a===Fn)return i.RG;if(a===xo)return i.RG_INTEGER;if(a===vo)return i.RGBA_INTEGER;if(a===Ps||a===Ns||a===Fs||a===Ds)if(r===bt)if(s=e.get("WEBGL_compressed_texture_s3tc_srgb"),s!==null){if(a===Ps)return s.COMPRESSED_SRGB_S3TC_DXT1_EXT;if(a===Ns)return s.COMPRESSED_SRGB_ALPHA_S3TC_DXT1_EXT;if(a===Fs)return s.COMPRESSED_SRGB_ALPHA_S3TC_DXT3_EXT;if(a===Ds)return s.COMPRESSED_SRGB_ALPHA_S3TC_DXT5_EXT}else return null;else if(s=e.get("WEBGL_compressed_texture_s3tc"),s!==null){if(a===Ps)return s.COMPRESSED_RGB_S3TC_DXT1_EXT;if(a===Ns)return s.COMPRESSED_RGBA_S3TC_DXT1_EXT;if(a===Fs)return s.COMPRESSED_RGBA_S3TC_DXT3_EXT;if(a===Ds)return s.COMPRESSED_RGBA_S3TC_DXT5_EXT}else return null;if(a===yo||a===Mo||a===_o||a===wo)if(s=e.get("WEBGL_compressed_texture_pvrtc"),s!==null){if(a===yo)return s.COMPRESSED_RGB_PVRTC_4BPPV1_IMG;if(a===Mo)return s.COMPRESSED_RGB_PVRTC_2BPPV1_IMG;if(a===_o)return s.COMPRESSED_RGBA_PVRTC_4BPPV1_IMG;if(a===wo)return s.COMPRESSED_RGBA_PVRTC_2BPPV1_IMG}else return null;if(a===So||a===Ao||a===Eo||a===To||a===Ro||a===Ls||a===Io)if(s=e.get("WEBGL_compressed_texture_etc"),s!==null){if(a===So||a===Ao)return r===bt?s.COMPRESSED_SRGB8_ETC2:s.COMPRESSED_RGB8_ETC2;if(a===Eo)return r===bt?s.COMPRESSED_SRGB8_ALPHA8_ETC2_EAC:s.COMPRESSED_RGBA8_ETC2_EAC;if(a===To)return s.COMPRESSED_R11_EAC;if(a===Ro)return s.COMPRESSED_SIGNED_R11_EAC;if(a===Ls)return s.COMPRESSED_RG11_EAC;if(a===Io)return s.COMPRESSED_SIGNED_RG11_EAC}else return null;if(a===Co||a===ko||a===Po||a===No||a===Fo||a===Do||a===Lo||a===zo||a===Uo||a===Oo||a===Bo||a===jo||a===Go||a===Ho)if(s=e.get("WEBGL_compressed_texture_astc"),s!==null){if(a===Co)return r===bt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_4x4_KHR:s.COMPRESSED_RGBA_ASTC_4x4_KHR;if(a===ko)return r===bt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_5x4_KHR:s.COMPRESSED_RGBA_ASTC_5x4_KHR;if(a===Po)return r===bt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_5x5_KHR:s.COMPRESSED_RGBA_ASTC_5x5_KHR;if(a===No)return r===bt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_6x5_KHR:s.COMPRESSED_RGBA_ASTC_6x5_KHR;if(a===Fo)return r===bt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_6x6_KHR:s.COMPRESSED_RGBA_ASTC_6x6_KHR;if(a===Do)return r===bt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_8x5_KHR:s.COMPRESSED_RGBA_ASTC_8x5_KHR;if(a===Lo)return r===bt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_8x6_KHR:s.COMPRESSED_RGBA_ASTC_8x6_KHR;if(a===zo)return r===bt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_8x8_KHR:s.COMPRESSED_RGBA_ASTC_8x8_KHR;if(a===Uo)return r===bt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_10x5_KHR:s.COMPRESSED_RGBA_ASTC_10x5_KHR;if(a===Oo)return r===bt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_10x6_KHR:s.COMPRESSED_RGBA_ASTC_10x6_KHR;if(a===Bo)return r===bt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_10x8_KHR:s.COMPRESSED_RGBA_ASTC_10x8_KHR;if(a===jo)return r===bt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_10x10_KHR:s.COMPRESSED_RGBA_ASTC_10x10_KHR;if(a===Go)return r===bt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_12x10_KHR:s.COMPRESSED_RGBA_ASTC_12x10_KHR;if(a===Ho)return r===bt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_12x12_KHR:s.COMPRESSED_RGBA_ASTC_12x12_KHR}else return null;if(a===Vo||a===Wo||a===qo)if(s=e.get("EXT_texture_compression_bptc"),s!==null){if(a===Vo)return r===bt?s.COMPRESSED_SRGB_ALPHA_BPTC_UNORM_EXT:s.COMPRESSED_RGBA_BPTC_UNORM_EXT;if(a===Wo)return s.COMPRESSED_RGB_BPTC_SIGNED_FLOAT_EXT;if(a===qo)return s.COMPRESSED_RGB_BPTC_UNSIGNED_FLOAT_EXT}else return null;if(a===Xo||a===Jo||a===zs||a===Ko)if(s=e.get("EXT_texture_compression_rgtc"),s!==null){if(a===Xo)return s.COMPRESSED_RED_RGTC1_EXT;if(a===Jo)return s.COMPRESSED_SIGNED_RED_RGTC1_EXT;if(a===zs)return s.COMPRESSED_RED_GREEN_RGTC2_EXT;if(a===Ko)return s.COMPRESSED_SIGNED_RED_GREEN_RGTC2_EXT}else return null;return a===ei?i.UNSIGNED_INT_24_8:i[a]!==void 0?i[a]:null}return{convert:t}}var $0=`
void main() {

	gl_Position = vec4( position, 1.0 );

}`,ex=`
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

}`,tl=class{constructor(){this.texture=null,this.mesh=null,this.depthNear=0,this.depthFar=0}init(e,t){if(this.texture===null){let a=new ms(e.texture);(e.depthNear!==t.depthNear||e.depthFar!==t.depthFar)&&(this.depthNear=e.depthNear,this.depthFar=e.depthFar),this.texture=a}}getMesh(e){if(this.texture!==null&&this.mesh===null){let t=e.cameras[0].viewport,a=new Ft({vertexShader:$0,fragmentShader:ex,uniforms:{depthColor:{value:this.texture},depthWidth:{value:t.z},depthHeight:{value:t.w}}});this.mesh=new lt(new Aa(20,20),a)}return this.mesh}reset(){this.texture=null,this.mesh=null}getDepthTexture(){return this.texture}},al=class extends qa{constructor(e,t){super();let a=this,n=null,s=1,r=null,c="local-floor",o=1,h=null,d=null,b=null,m=null,u=null,p=null,g=typeof XRWebGLBinding<"u",f=new tl,l={},y=t.getContextAttributes(),_=null,x=null,M=[],w=[],v=new se,S=null,E=null,R=new aa;R.viewport=new at;let I=new aa;I.viewport=new at;let N=[R,I],C=new ho,L=null,F=null;this.cameraAutoUpdate=!0,this.enabled=!1,this.isPresenting=!1,this.getController=function(P){let X=M[P];return X===void 0&&(X=new Ii,M[P]=X),X.getTargetRaySpace()},this.getControllerGrip=function(P){let X=M[P];return X===void 0&&(X=new Ii,M[P]=X),X.getGripSpace()},this.getHand=function(P){let X=M[P];return X===void 0&&(X=new Ii,M[P]=X),X.getHandSpace()};function U(P){let X=w.indexOf(P.inputSource);if(X===-1)return;let ae=M[X];ae!==void 0&&(ae.update(P.inputSource,P.frame,h||r),ae.dispatchEvent({type:P.type,data:P.inputSource}))}function D(){n.removeEventListener("select",U),n.removeEventListener("selectstart",U),n.removeEventListener("selectend",U),n.removeEventListener("squeeze",U),n.removeEventListener("squeezestart",U),n.removeEventListener("squeezeend",U),n.removeEventListener("end",D),n.removeEventListener("inputsourceschange",H);for(let P=0;P<M.length;P++){let X=w[P];X!==null&&(w[P]=null,M[P].disconnect(X))}L=null,F=null,f.reset();for(let P in l)delete l[P];if(e.setRenderTarget(_),u=null,m=null,b=null,n=null,x=null,Ie.stop(),a.isPresenting=!1,e.setPixelRatio(S),e.setSize(v.width,v.height,!1),E!==null){let P=E.camera;P.fov=E.fov,P.zoom=E.zoom,P.updateProjectionMatrix(),E=null}a.dispatchEvent({type:"sessionend"})}this.setFramebufferScaleFactor=function(P){s=P,a.isPresenting===!0&&We("WebXRManager: Cannot change framebuffer scale while presenting.")},this.setReferenceSpaceType=function(P){c=P,a.isPresenting===!0&&We("WebXRManager: Cannot change reference space type while presenting.")},this.getReferenceSpace=function(){return h||r},this.setReferenceSpace=function(P){h=P},this.getBaseLayer=function(){return m!==null?m:u},this.getBinding=function(){return b===null&&g&&(b=new XRWebGLBinding(n,t)),b},this.getFrame=function(){return p},this.getSession=function(){return n},this.setSession=async function(P){if(n=P,n!==null){if(_=e.getRenderTarget(),n.addEventListener("select",U),n.addEventListener("selectstart",U),n.addEventListener("selectend",U),n.addEventListener("squeeze",U),n.addEventListener("squeezestart",U),n.addEventListener("squeezeend",U),n.addEventListener("end",D),n.addEventListener("inputsourceschange",H),y.xrCompatible!==!0&&await t.makeXRCompatible(),S=e.getPixelRatio(),e.getSize(v),g&&"createProjectionLayer"in XRWebGLBinding.prototype){let ae=null,be=null,ie=null;y.depth&&(ie=y.stencil?t.DEPTH24_STENCIL8:t.DEPTH_COMPONENT24,ae=y.stencil?$a:Wa,be=y.stencil?ei:xa);let Ee={colorFormat:t.RGBA8,depthFormat:ie,scaleFactor:s};b=this.getBinding(),m=b.createProjectionLayer(Ee),n.updateRenderState({layers:[m]}),e.setPixelRatio(1),e.setSize(m.textureWidth,m.textureHeight,!1),x=new Jt(m.textureWidth,m.textureHeight,{format:la,type:ca,depthTexture:new La(m.textureWidth,m.textureHeight,be,void 0,void 0,void 0,void 0,void 0,void 0,ae),stencilBuffer:y.stencil,colorSpace:e.outputColorSpace,samples:y.antialias?4:0,resolveDepthBuffer:m.ignoreDepthValues===!1,resolveStencilBuffer:m.ignoreDepthValues===!1,storeMultisampledDepthBuffer:m.ignoreDepthValues===!1,storeMultisampledStencilBuffer:m.ignoreDepthValues===!1})}else{let ae={antialias:y.antialias,alpha:!0,depth:y.depth,stencil:y.stencil,framebufferScaleFactor:s};u=new XRWebGLLayer(n,t,ae),n.updateRenderState({baseLayer:u}),e.setPixelRatio(1),e.setSize(u.framebufferWidth,u.framebufferHeight,!1),x=new Jt(u.framebufferWidth,u.framebufferHeight,{format:la,type:ca,colorSpace:e.outputColorSpace,stencilBuffer:y.stencil,resolveDepthBuffer:u.ignoreDepthValues===!1,resolveStencilBuffer:u.ignoreDepthValues===!1,storeMultisampledDepthBuffer:u.ignoreDepthValues===!1,storeMultisampledStencilBuffer:u.ignoreDepthValues===!1})}x.isXRRenderTarget=!0,this.setFoveation(o),h=null,r=await n.requestReferenceSpace(c),Ie.setContext(n),Ie.start(),a.isPresenting=!0,a.dispatchEvent({type:"sessionstart"})}},this.getEnvironmentBlendMode=function(){if(n!==null)return n.environmentBlendMode},this.getDepthTexture=function(){return f.getDepthTexture()};function H(P){for(let X=0;X<P.removed.length;X++){let ae=P.removed[X],be=w.indexOf(ae);be>=0&&(w[be]=null,M[be].disconnect(ae))}for(let X=0;X<P.added.length;X++){let ae=P.added[X],be=w.indexOf(ae);if(be===-1){for(let Ee=0;Ee<M.length;Ee++)if(Ee>=w.length){w.push(ae),be=Ee;break}else if(w[Ee]===null){w[Ee]=ae,be=Ee;break}if(be===-1)break}let ie=M[be];ie&&ie.connect(ae)}}function G(P,X){X===null?P.matrixWorld.copy(P.matrix):P.matrixWorld.multiplyMatrices(X.matrixWorld,P.matrix),P.matrixWorldInverse.copy(P.matrixWorld).invert()}this.updateCamera=function(P){if(n===null)return;let X=P.near,ae=P.far;f.texture!==null&&(f.depthNear>0&&(X=f.depthNear),f.depthFar>0&&(ae=f.depthFar)),C.near=I.near=R.near=X,C.far=I.far=R.far=ae,(L!==C.near||F!==C.far)&&(n.updateRenderState({depthNear:C.near,depthFar:C.far}),L=C.near,F=C.far),C.layers.mask=P.layers.mask|6,R.layers.mask=C.layers.mask&-5,I.layers.mask=C.layers.mask&-3;let be=P.parent,ie=C.cameras;G(C,be);for(let Ee=0;Ee<ie.length;Ee++)G(ie[Ee],be);C.projectionMatrix.copy(R.projectionMatrix),C.projectionMatrixInverse.copy(R.projectionMatrixInverse),E===null&&P.isPerspectiveCamera&&(E={camera:P,fov:P.fov,zoom:P.zoom}),V(P,C,be)};function V(P,X,ae){ae===null?P.matrix.copy(X.matrixWorld):(P.matrix.copy(ae.matrixWorld),P.matrix.invert(),P.matrix.multiply(X.matrixWorld)),P.matrix.decompose(P.position,P.quaternion,P.scale),P.updateMatrixWorld(!0),P.projectionMatrix.copy(X.projectionMatrix),P.projectionMatrixInverse.copy(X.projectionMatrixInverse),P.isPerspectiveCamera&&(P.fov=Fr*2*Math.atan(1/P.projectionMatrix.elements[5]),P.zoom=1)}this.getCamera=function(){return C},this.getFoveation=function(){if(!(m===null&&u===null))return o},this.setFoveation=function(P){o=P,m!==null&&(m.fixedFoveation=P),u!==null&&u.fixedFoveation!==void 0&&(u.fixedFoveation=P)},this.hasDepthSensing=function(){return f.texture!==null},this.getDepthSensingMesh=function(){return f.getMesh(C)},this.getCameraTexture=function(P){return l[P]};let $=null;function ne(P,X){if(d=X.getViewerPose(h||r),p=X,d!==null){let ae=d.views;u!==null&&(e.setRenderTargetFramebuffer(x,u.framebuffer),e.setRenderTarget(x));let be=!1;ae.length!==C.cameras.length&&(C.cameras.length=0,be=!0);for(let de=0;de<ae.length;de++){let Be=ae[de],Ze=null;if(u!==null)Ze=u.getViewport(Be);else{let fe=b.getViewSubImage(m,Be);Ze=fe.viewport,de===0&&(e.setRenderTargetTextures(x,fe.colorTexture,fe.depthStencilTexture),e.setRenderTarget(x))}let ee=N[de];ee===void 0&&(ee=new aa,ee.layers.enable(de),ee.viewport=new at,N[de]=ee),ee.matrix.fromArray(Be.transform.matrix),ee.matrix.decompose(ee.position,ee.quaternion,ee.scale),ee.projectionMatrix.fromArray(Be.projectionMatrix),ee.projectionMatrixInverse.copy(ee.projectionMatrix).invert(),ee.viewport.set(Ze.x,Ze.y,Ze.width,Ze.height),de===0&&(C.matrix.copy(ee.matrix),C.matrix.decompose(C.position,C.quaternion,C.scale)),be===!0&&C.cameras.push(ee)}let ie=n.enabledFeatures;if(ie&&ie.includes("depth-sensing")&&n.depthUsage=="gpu-optimized"&&g){b=a.getBinding();let de=b.getDepthInformation(ae[0]);de&&de.isValid&&de.texture&&f.init(de,n.renderState)}if(ie&&ie.includes("camera-access")&&g){e.state.unbindTexture(),b=a.getBinding();for(let de=0;de<ae.length;de++){let Be=ae[de].camera;if(Be){let Ze=l[Be];Ze||(Ze=new ms,l[Be]=Ze);let ee=b.getCameraImage(Be);Ze.sourceTexture=ee}}}}for(let ae=0;ae<M.length;ae++){let be=w[ae],ie=M[ae];be!==null&&ie!==void 0&&ie.update(be,X,h||r)}$&&$(P,X),X.detectedPlanes&&a.dispatchEvent({type:"planesdetected",data:X}),p=null}let Ie=new uf;Ie.setAnimationLoop(ne),this.setAnimationLoop=function(P){$=P},this.dispose=function(){}}},tx=new ht,wf=new Ye;wf.set(-1,0,0,0,1,0,0,0,1);function ax(i,e){function t(f,l){f.matrixAutoUpdate===!0&&f.updateMatrix(),l.value.copy(f.matrix)}function a(f,l){l.color.getRGB(f.fogColor.value,Gh(i)),l.isFog?(f.fogNear.value=l.near,f.fogFar.value=l.far):l.isFogExp2&&(f.fogDensity.value=l.density)}function n(f,l,y,_,x){l.isNodeMaterial?l.uniformsNeedUpdate=!1:l.isMeshBasicMaterial?s(f,l):l.isMeshLambertMaterial?(s(f,l),l.envMap&&(f.envMapIntensity.value=l.envMapIntensity)):l.isMeshToonMaterial?(s(f,l),b(f,l)):l.isMeshPhongMaterial?(s(f,l),d(f,l),l.envMap&&(f.envMapIntensity.value=l.envMapIntensity)):l.isMeshStandardMaterial?(s(f,l),m(f,l),l.isMeshPhysicalMaterial&&u(f,l,x)):l.isMeshMatcapMaterial?(s(f,l),p(f,l)):l.isMeshDepthMaterial?s(f,l):l.isMeshDistanceMaterial?(s(f,l),g(f,l)):l.isMeshNormalMaterial?s(f,l):l.isLineBasicMaterial?(r(f,l),l.isLineDashedMaterial&&c(f,l)):l.isPointsMaterial?o(f,l,y,_):l.isSpriteMaterial?h(f,l):l.isShadowMaterial?(f.color.value.copy(l.color),f.opacity.value=l.opacity):l.isShaderMaterial&&(l.uniformsNeedUpdate=!1)}function s(f,l){f.opacity.value=l.opacity,l.color&&f.diffuse.value.copy(l.color),l.emissive&&f.emissive.value.copy(l.emissive).multiplyScalar(l.emissiveIntensity),l.map&&(f.map.value=l.map,t(l.map,f.mapTransform)),l.alphaMap&&(f.alphaMap.value=l.alphaMap,t(l.alphaMap,f.alphaMapTransform)),l.bumpMap&&(f.bumpMap.value=l.bumpMap,t(l.bumpMap,f.bumpMapTransform),f.bumpScale.value=l.bumpScale,l.side===na&&(f.bumpScale.value*=-1)),l.normalMap&&(f.normalMap.value=l.normalMap,t(l.normalMap,f.normalMapTransform),f.normalScale.value.copy(l.normalScale),l.side===na&&f.normalScale.value.negate()),l.displacementMap&&(f.displacementMap.value=l.displacementMap,t(l.displacementMap,f.displacementMapTransform),f.displacementScale.value=l.displacementScale,f.displacementBias.value=l.displacementBias),l.emissiveMap&&(f.emissiveMap.value=l.emissiveMap,t(l.emissiveMap,f.emissiveMapTransform)),l.specularMap&&(f.specularMap.value=l.specularMap,t(l.specularMap,f.specularMapTransform)),l.alphaTest>0&&(f.alphaTest.value=l.alphaTest);let y=e.get(l),_=y.envMap,x=y.envMapRotation;_&&(f.envMap.value=_,f.envMapRotation.value.setFromMatrix4(tx.makeRotationFromEuler(x)).transpose(),_.isCubeTexture&&_.isRenderTargetTexture===!1&&f.envMapRotation.value.premultiply(wf),f.reflectivity.value=l.reflectivity,f.ior.value=l.ior,f.refractionRatio.value=l.refractionRatio),l.lightMap&&(f.lightMap.value=l.lightMap,f.lightMapIntensity.value=l.lightMapIntensity,t(l.lightMap,f.lightMapTransform)),l.aoMap&&(f.aoMap.value=l.aoMap,f.aoMapIntensity.value=l.aoMapIntensity,t(l.aoMap,f.aoMapTransform))}function r(f,l){f.diffuse.value.copy(l.color),f.opacity.value=l.opacity,l.map&&(f.map.value=l.map,t(l.map,f.mapTransform))}function c(f,l){f.dashSize.value=l.dashSize,f.totalSize.value=l.dashSize+l.gapSize,f.scale.value=l.scale}function o(f,l,y,_){f.diffuse.value.copy(l.color),f.opacity.value=l.opacity,f.size.value=l.size*y,f.scale.value=_*.5,l.map&&(f.map.value=l.map,t(l.map,f.uvTransform)),l.alphaMap&&(f.alphaMap.value=l.alphaMap,t(l.alphaMap,f.alphaMapTransform)),l.alphaTest>0&&(f.alphaTest.value=l.alphaTest)}function h(f,l){f.diffuse.value.copy(l.color),f.opacity.value=l.opacity,f.rotation.value=l.rotation,l.map&&(f.map.value=l.map,t(l.map,f.mapTransform)),l.alphaMap&&(f.alphaMap.value=l.alphaMap,t(l.alphaMap,f.alphaMapTransform)),l.alphaTest>0&&(f.alphaTest.value=l.alphaTest)}function d(f,l){f.specular.value.copy(l.specular),f.shininess.value=Math.max(l.shininess,1e-4)}function b(f,l){l.gradientMap&&(f.gradientMap.value=l.gradientMap)}function m(f,l){f.metalness.value=l.metalness,l.metalnessMap&&(f.metalnessMap.value=l.metalnessMap,t(l.metalnessMap,f.metalnessMapTransform)),f.roughness.value=l.roughness,l.roughnessMap&&(f.roughnessMap.value=l.roughnessMap,t(l.roughnessMap,f.roughnessMapTransform)),l.envMap&&(f.envMapIntensity.value=l.envMapIntensity)}function u(f,l,y){f.ior.value=l.ior,l.diffuseRoughness>0&&(f.diffuseRoughness.value=l.diffuseRoughness,l.diffuseRoughnessMap&&(f.diffuseRoughnessMap.value=l.diffuseRoughnessMap,t(l.diffuseRoughnessMap,f.diffuseRoughnessMapTransform))),l.sheen>0&&(f.sheenColor.value.copy(l.sheenColor).multiplyScalar(l.sheen),f.sheenRoughness.value=l.sheenRoughness,l.sheenColorMap&&(f.sheenColorMap.value=l.sheenColorMap,t(l.sheenColorMap,f.sheenColorMapTransform)),l.sheenRoughnessMap&&(f.sheenRoughnessMap.value=l.sheenRoughnessMap,t(l.sheenRoughnessMap,f.sheenRoughnessMapTransform))),l.clearcoat>0&&(f.clearcoat.value=l.clearcoat,f.clearcoatRoughness.value=l.clearcoatRoughness,l.clearcoatMap&&(f.clearcoatMap.value=l.clearcoatMap,t(l.clearcoatMap,f.clearcoatMapTransform)),l.clearcoatRoughnessMap&&(f.clearcoatRoughnessMap.value=l.clearcoatRoughnessMap,t(l.clearcoatRoughnessMap,f.clearcoatRoughnessMapTransform)),l.clearcoatNormalMap&&(f.clearcoatNormalMap.value=l.clearcoatNormalMap,t(l.clearcoatNormalMap,f.clearcoatNormalMapTransform),f.clearcoatNormalScale.value.copy(l.clearcoatNormalScale),l.side===na&&f.clearcoatNormalScale.value.negate())),l.dispersion>0&&(f.dispersion.value=l.dispersion),l.retroreflectivity>0&&(f.retroreflectivity.value=l.retroreflectivity),l.iridescence>0&&(f.iridescence.value=l.iridescence,f.iridescenceIOR.value=l.iridescenceIOR,f.iridescenceThicknessMinimum.value=l.iridescenceThicknessMinimum,f.iridescenceThicknessMaximum.value=l.iridescenceThicknessMaximum,l.iridescenceMap&&(f.iridescenceMap.value=l.iridescenceMap,t(l.iridescenceMap,f.iridescenceMapTransform)),l.iridescenceThicknessMap&&(f.iridescenceThicknessMap.value=l.iridescenceThicknessMap,t(l.iridescenceThicknessMap,f.iridescenceThicknessMapTransform))),l.transmission>0&&(f.transmission.value=l.transmission,f.transmissionSamplerMap.value=y.texture,f.transmissionSamplerSize.value.set(y.width,y.height),l.transmissionMap&&(f.transmissionMap.value=l.transmissionMap,t(l.transmissionMap,f.transmissionMapTransform)),f.thickness.value=l.thickness,l.thicknessMap&&(f.thicknessMap.value=l.thicknessMap,t(l.thicknessMap,f.thicknessMapTransform)),f.attenuationDistance.value=l.attenuationDistance,f.attenuationColor.value.copy(l.attenuationColor)),l.anisotropy>0&&(f.anisotropyVector.value.set(l.anisotropy*Math.cos(l.anisotropyRotation),l.anisotropy*Math.sin(l.anisotropyRotation)),l.anisotropyMap&&(f.anisotropyMap.value=l.anisotropyMap,t(l.anisotropyMap,f.anisotropyMapTransform))),f.specularIntensity.value=l.specularIntensity,f.specularColor.value.copy(l.specularColor),l.specularColorMap&&(f.specularColorMap.value=l.specularColorMap,t(l.specularColorMap,f.specularColorMapTransform)),l.specularIntensityMap&&(f.specularIntensityMap.value=l.specularIntensityMap,t(l.specularIntensityMap,f.specularIntensityMapTransform))}function p(f,l){l.matcap&&(f.matcap.value=l.matcap)}function g(f,l){let y=e.get(l).light;f.referencePosition.value.setFromMatrixPosition(y.matrixWorld),f.nearDistance.value=y.shadow.camera.near,f.farDistance.value=y.shadow.camera.far}return{refreshFogUniforms:a,refreshMaterialUniforms:n}}function nx(i,e,t,a){let n={},s={};function r(y,_){let x=_.program;a.uniformBlockBinding(y,x,n[y.id])}function c(y,_){let x=n[y.id];x===void 0&&(p(y),x=o(y),n[y.id]=x,y.addEventListener("dispose",f));let M=_.program;a.updateUBOMapping(y,M);let w=e.render.frame;s[y.id]!==w&&(h(y),s[y.id]=w)}function o(y){let _=i.createBuffer(),x=y.__size,M=y.usage;return i.bindBuffer(i.UNIFORM_BUFFER,_),i.bufferData(i.UNIFORM_BUFFER,x,M),i.bindBuffer(i.UNIFORM_BUFFER,null),_}function h(y){let _=n[y.id],x=y.uniforms,M=y.__cache;i.bindBuffer(i.UNIFORM_BUFFER,_);for(let w=0,v=x.length;w<v;w++){let S=x[w];if(Array.isArray(S))for(let E=0,R=S.length;E<R;E++)d(S[E],w,E,M);else d(S,w,0,M)}i.bindBuffer(i.UNIFORM_BUFFER,null)}function d(y,_,x,M){if(m(y,_,x,M)===!0){let w=y.__offset,v=y.value;if(Array.isArray(v)){let S=0;for(let E=0;E<v.length;E++){let R=v[E],I=g(R,!0);b(R,y.__data,S),S+=I.storage/Float32Array.BYTES_PER_ELEMENT}}else b(v,y.__data,0);i.bufferSubData(i.UNIFORM_BUFFER,w,y.__data)}}function b(y,_,x){typeof y=="number"||typeof y=="boolean"?_[x]=y:y.isMatrix3?(_[x]=y.elements[0],_[x+1]=y.elements[1],_[x+2]=y.elements[2],_[x+3]=0,_[x+4]=y.elements[3],_[x+5]=y.elements[4],_[x+6]=y.elements[5],_[x+7]=0,_[x+8]=y.elements[6],_[x+9]=y.elements[7],_[x+10]=y.elements[8],_[x+11]=0):ArrayBuffer.isView(y)?_.set(y.subarray(0,_.length-x),x):y.toArray(_,x)}function m(y,_,x,M){let w=y.value,v=_+"_"+x;if(Array.isArray(w)){M[v]===void 0&&(M[v]=[]);let S=M[v],E=!1;for(let R=0;R<w.length;R++)u(w[R],S,R)===!0&&(E=!0);return E}return u(w,M,v)}function u(y,_,x){if(_[x]===void 0)return typeof y=="number"||typeof y=="boolean"?_[x]=y:ArrayBuffer.isView(y)?_[x]=y.slice():_[x]=y.clone(),!0;{let M=_[x];if(typeof y=="number"||typeof y=="boolean"){if(M!==y)return _[x]=y,!0}else{if(ArrayBuffer.isView(y))return!0;if(M.equals(y)===!1)return M.copy(y),!0}}return!1}function p(y){let _=y.uniforms,x=0,M=16;for(let v=0,S=_.length;v<S;v++){let E=Array.isArray(_[v])?_[v]:[_[v]];for(let R=0,I=E.length;R<I;R++){let N=E[R],C=Array.isArray(N.value)?N.value:[N.value],L=Array.isArray(_[v])||Array.isArray(N.value),F=x;for(let D=0,H=C.length;D<H;D++){let G=C[D],V=g(G,L),$=x%M,ne=$%V.boundary,Ie=$+ne;x+=ne,Ie!==0&&M-Ie<V.storage&&(x+=M-Ie),D===0&&(F=x),x+=V.storage}let U=N.type==="int"?Int32Array:N.type==="uint"?Uint32Array:Float32Array;N.__data=new U((x-F)/Float32Array.BYTES_PER_ELEMENT),N.__offset=F}}let w=x%M;return w>0&&(x+=M-w),y.__size=x,y.__cache={},this}function g(y,_){let x={boundary:0,storage:0};return typeof y=="number"||typeof y=="boolean"?(x.boundary=4,x.storage=4):y.isVector2?(x.boundary=8,x.storage=8):y.isVector3||y.isColor?(x.boundary=16,x.storage=12):y.isVector4?(x.boundary=16,x.storage=16):y.isMatrix3?(x.boundary=16,x.storage=48):y.isMatrix4?(x.boundary=16,x.storage=64):y.isTexture?We("WebGLRenderer: Texture samplers can not be part of an uniforms group."):ArrayBuffer.isView(y)?(x.boundary=16,x.storage=y.byteLength):We("WebGLRenderer: Unsupported uniform value type.",y),_===!0&&(x.boundary=16,x.storage=Math.ceil(x.storage/16)*16),x}function f(y){let _=y.target;_.removeEventListener("dispose",f),i.deleteBuffer(n[_.id]),delete n[_.id],delete s[_.id]}function l(){for(let y in n)i.deleteBuffer(n[y]);n={},s={}}return{bind:r,update:c,dispose:l}}var ix=new Uint16Array([12469,15057,12620,14925,13266,14620,13807,14376,14323,13990,14545,13625,14713,13328,14840,12882,14931,12528,14996,12233,15039,11829,15066,11525,15080,11295,15085,10976,15082,10705,15073,10495,13880,14564,13898,14542,13977,14430,14158,14124,14393,13732,14556,13410,14702,12996,14814,12596,14891,12291,14937,11834,14957,11489,14958,11194,14943,10803,14921,10506,14893,10278,14858,9960,14484,14039,14487,14025,14499,13941,14524,13740,14574,13468,14654,13106,14743,12678,14818,12344,14867,11893,14889,11509,14893,11180,14881,10751,14852,10428,14812,10128,14765,9754,14712,9466,14764,13480,14764,13475,14766,13440,14766,13347,14769,13070,14786,12713,14816,12387,14844,11957,14860,11549,14868,11215,14855,10751,14825,10403,14782,10044,14729,9651,14666,9352,14599,9029,14967,12835,14966,12831,14963,12804,14954,12723,14936,12564,14917,12347,14900,11958,14886,11569,14878,11247,14859,10765,14828,10401,14784,10011,14727,9600,14660,9289,14586,8893,14508,8533,15111,12234,15110,12234,15104,12216,15092,12156,15067,12010,15028,11776,14981,11500,14942,11205,14902,10752,14861,10393,14812,9991,14752,9570,14682,9252,14603,8808,14519,8445,14431,8145,15209,11449,15208,11451,15202,11451,15190,11438,15163,11384,15117,11274,15055,10979,14994,10648,14932,10343,14871,9936,14803,9532,14729,9218,14645,8742,14556,8381,14461,8020,14365,7603,15273,10603,15272,10607,15267,10619,15256,10631,15231,10614,15182,10535,15118,10389,15042,10167,14963,9787,14883,9447,14800,9115,14710,8665,14615,8318,14514,7911,14411,7507,14279,7198,15314,9675,15313,9683,15309,9712,15298,9759,15277,9797,15229,9773,15166,9668,15084,9487,14995,9274,14898,8910,14800,8539,14697,8234,14590,7790,14479,7409,14367,7067,14178,6621,15337,8619,15337,8631,15333,8677,15325,8769,15305,8871,15264,8940,15202,8909,15119,8775,15022,8565,14916,8328,14804,8009,14688,7614,14569,7287,14448,6888,14321,6483,14088,6171,15350,7402,15350,7419,15347,7480,15340,7613,15322,7804,15287,7973,15229,8057,15148,8012,15046,7846,14933,7611,14810,7357,14682,7069,14552,6656,14421,6316,14251,5948,14007,5528,15356,5942,15356,5977,15353,6119,15348,6294,15332,6551,15302,6824,15249,7044,15171,7122,15070,7050,14949,6861,14818,6611,14679,6349,14538,6067,14398,5651,14189,5311,13935,4958,15359,4123,15359,4153,15356,4296,15353,4646,15338,5160,15311,5508,15263,5829,15188,6042,15088,6094,14966,6001,14826,5796,14678,5543,14527,5287,14377,4985,14133,4586,13869,4257,15360,1563,15360,1642,15358,2076,15354,2636,15341,3350,15317,4019,15273,4429,15203,4732,15105,4911,14981,4932,14836,4818,14679,4621,14517,4386,14359,4156,14083,3795,13808,3437,15360,122,15360,137,15358,285,15355,636,15344,1274,15322,2177,15281,2765,15215,3223,15120,3451,14995,3569,14846,3567,14681,3466,14511,3305,14344,3121,14037,2800,13753,2467,15360,0,15360,1,15359,21,15355,89,15346,253,15325,479,15287,796,15225,1148,15133,1492,15008,1749,14856,1882,14685,1886,14506,1783,14324,1608,13996,1398,13702,1183]),en=null;function sx(){return en===null&&(en=new us(ix,16,16,Fn,ha),en.name="DFG_LUT",en.minFilter=At,en.magFilter=At,en.wrapS=Ha,en.wrapT=Ha,en.generateMipmaps=!1,en.needsUpdate=!0),en}var ac=class{constructor(e={}){let{canvas:t=Nd(),context:a=null,depth:n=!0,stencil:s=!1,alpha:r=!1,antialias:c=!1,premultipliedAlpha:o=!0,preserveDrawingBuffer:h=!1,powerPreference:d="default",failIfMajorPerformanceCaveat:b=!1,reversedDepthBuffer:m=!1,outputBufferType:u=ca}=e;this.isWebGLRenderer=!0;let p;if(a!==null){if(typeof WebGLRenderingContext<"u"&&a instanceof WebGLRenderingContext)throw new Error("THREE.WebGLRenderer: WebGL 1 is not supported since r163.");p=a.getContextAttributes().alpha}else p=r;let g=u,f=new Set([vo,xo,go]),l=new Set([ca,xa,Ui,ei,bo,po]),y=new Uint32Array(4),_=new Int32Array(4),x={textures:[],min:[],max:[],resolution:[],intensity:[]},M=null,w=null,v=[],S=[],E=null;this.domElement=t,this.debug={checkShaderErrors:!0,diagnostics:{keywords:!1},onShaderError:null},this.autoClear=!0,this.autoClearColor=!0,this.autoClearDepth=!0,this.autoClearStencil=!0,this.sortObjects=!0,this.clippingPlanes=[],this.localClippingEnabled=!1,this.toneMapping=Ea,this.toneMappingExposure=1,this.transmissionResolutionScale=1;let R=this,I=!1,N=null,C=null,L=null,F=null;this._outputColorSpace=Xt;let U=0,D=0,H=null,G=-1,V=null,$=new at,ne=new at,Ie=null,P=new Ke(0),X=0,ae=t.width,be=t.height,ie=1,Ee=null,Je=null,de=new at(0,0,ae,be),Be=new at(0,0,ae,be),Ze=!1,ee=new Rn,fe=new Br,he=!1,Te=!1,le=new ht,Ge=new O,De=new at,nt={background:null,fog:null,environment:null,overrideMaterial:null,isScene:!0},rt=!1;function ft(){return H===null?ie:1}let j=a;function Ct(T,B){return t.getContext(T,B)}let it,mt,me,Rt,je,Xe,k,A,W,re,te,ge,ve,Z,Q,xe,Ce,z,Y,oe,ue,_e,we;try{let T={alpha:!0,depth:n,stencil:s,antialias:c,premultipliedAlpha:o,preserveDrawingBuffer:h,powerPreference:d,failIfMajorPerformanceCaveat:b};if("setAttribute"in t&&t.setAttribute("data-engine",`three.js r${"188"}`),t.addEventListener("webglcontextlost",$e,!1),t.addEventListener("webglcontextrestored",Fe,!1),t.addEventListener("webglcontextcreationerror",Se,!1),j===null){let B="webgl2";if(j=Ct(B,T),j===null)throw Ct(B)?new Error("THREE.WebGLRenderer: Error creating WebGL context with your selected attributes."):new Error("THREE.WebGLRenderer: Error creating WebGL context.")}Ve()}catch(T){throw t.removeEventListener("webglcontextlost",$e,!1),t.removeEventListener("webglcontextrestored",Fe,!1),t.removeEventListener("webglcontextcreationerror",Se,!1),He("WebGLRenderer: "+T.message),T}function Ve(){it=new mg(j),it.init(),ue=new Q0(j,it),mt=new sg(j,it,e,ue),me=new Y0(j,it),mt.reversedDepthBuffer&&m&&me.buffers.depth.setReversed(!0),C=j.createFramebuffer(),L=j.createFramebuffer(),F=j.createFramebuffer(),Rt=new vg(j),je=new L0,Xe=new Z0(j,it,me,je,mt,ue,Rt),k=new pg(R),A=new xb(j),_e=new ng(j,A),W=new gg(j,A,Rt,_e),re=new Mg(j,W,A,_e,Rt),z=new yg(j,mt,Xe),Q=new rg(je),te=new D0(R,k,it,mt,_e,Q),ge=new ax(R,je),ve=new U0,Z=new V0(it),Ce=new ag(R,k,me,re,p,o),xe=new K0(R,re,mt),we=new nx(j,Rt,mt,me),Y=new ig(j,it,Rt),oe=new xg(j,it,Rt),Rt.programs=te.programs,R.capabilities=mt,R.extensions=it,R.properties=je,R.renderLists=ve,R.shadowMap=xe,R.state=me,R.info=Rt}g!==ca&&(E=new wg(g,t.width,t.height,c,n,s));let ce=new al(R,j);this.xr=ce,this.getContext=function(){return j},this.getContextAttributes=function(){return j.getContextAttributes()},this.forceContextLoss=function(){let T=it.get("WEBGL_lose_context");T&&T.loseContext()},this.forceContextRestore=function(){let T=it.get("WEBGL_lose_context");T&&T.restoreContext()},this.getPixelRatio=function(){return ie},this.setPixelRatio=function(T){T===void 0||T===ie||(ie=T,this.setSize(ae,be,!1))},this.getSize=function(T){return T.set(ae,be)},this.setSize=function(T,B,K=!0){if(ce.isPresenting){We("WebGLRenderer: Can't change size while VR device is presenting.");return}ae=T,be=B,t.width=Math.floor(T*ie),t.height=Math.floor(B*ie),K===!0&&(t.style.width=T+"px",t.style.height=B+"px"),E!==null&&E.setSize(t.width,t.height),this.setViewport(0,0,T,B)},this.getDrawingBufferSize=function(T){return T.set(ae*ie,be*ie).floor()},this.setDrawingBufferSize=function(T,B,K){ae=T,be=B,ie=K,t.width=Math.floor(T*K),t.height=Math.floor(B*K),E!==null&&E.setSize(t.width,t.height),this.setViewport(0,0,T,B)},this.setEffects=function(T){if(g===ca){He("WebGLRenderer: setEffects() requires outputBufferType set to HalfFloatType or FloatType.");return}if(T){for(let B=0;B<T.length;B++)if(T[B].isOutputPass===!0){We("WebGLRenderer: OutputPass is not needed in setEffects(). Tone mapping and color space conversion are applied automatically.");break}}E.setEffects(T||[])},this.getCurrentViewport=function(T){return T.copy($)},this.getViewport=function(T){return T.copy(de)},this.setViewport=function(T,B,K,q){T.isVector4?de.set(T.x,T.y,T.z,T.w):de.set(T,B,K,q),me.viewport($.copy(de).multiplyScalar(ft()).round())},this.getScissor=function(T){return T.copy(Be)},this.setScissor=function(T,B,K,q){T.isVector4?Be.set(T.x,T.y,T.z,T.w):Be.set(T,B,K,q),me.scissor(ne.copy(Be).multiplyScalar(ft()).round())},this.getScissorTest=function(){return Ze},this.setScissorTest=function(T){me.setScissorTest(Ze=T)},this.setOpaqueSort=function(T){Ee=T},this.setTransparentSort=function(T){Je=T},this.getClearColor=function(T){return T.copy(Ce.getClearColor())},this.setClearColor=function(){Ce.setClearColor(...arguments)},this.getClearAlpha=function(){return Ce.getClearAlpha()},this.setClearAlpha=function(){Ce.setClearAlpha(...arguments)},this.clear=function(T=!0,B=!0,K=!0){let q=0;if(T){let J=!1;if(H!==null){let ye=H.texture.format;J=f.has(ye)}if(J){let ye=H.texture.type,ke=l.has(ye),Me=Ce.getClearColor(),Re=Ce.getClearAlpha(),ze=Me.r,qe=Me.g,ot=Me.b;ke?(y[0]=ze,y[1]=qe,y[2]=ot,y[3]=Re,j.clearBufferuiv(j.COLOR,0,y)):(_[0]=ze,_[1]=qe,_[2]=ot,_[3]=Re,j.clearBufferiv(j.COLOR,0,_))}else q|=j.COLOR_BUFFER_BIT}B&&(q|=j.DEPTH_BUFFER_BIT,this.state.buffers.depth.setMask(!0)),K&&(q|=j.STENCIL_BUFFER_BIT,this.state.buffers.stencil.setMask(4294967295)),q!==0&&j.clear(q)},this.clearColor=function(){this.clear(!0,!1,!1)},this.clearDepth=function(){this.clear(!1,!0,!1)},this.clearStencil=function(){this.clear(!1,!1,!0)},this.setNodesHandler=function(T){T.setRenderer(this),N=T},this.dispose=function(){t.removeEventListener("webglcontextlost",$e,!1),t.removeEventListener("webglcontextrestored",Fe,!1),t.removeEventListener("webglcontextcreationerror",Se,!1),E!==null&&E.dispose(),Ce.dispose(),ve.dispose(),Z.dispose(),Xe.dispose(),je.dispose(),k.dispose(),re.dispose(),W.dispose(),_e.dispose(),we.dispose(),te.dispose(),ce.dispose(),ce.removeEventListener("sessionstart",ml),ce.removeEventListener("sessionend",gl),Un.stop()};function $e(T){T.preventDefault(),Oh("WebGLRenderer: Context Lost."),I=!0}function Fe(){Oh("WebGLRenderer: Context Restored."),I=!1;let T=Rt.autoReset,B=xe.enabled,K=xe.autoUpdate,q=xe.needsUpdate,J=xe.type;Ve(),Rt.autoReset=T,xe.enabled=B,xe.autoUpdate=K,xe.needsUpdate=q,xe.type=J}function Se(T){He("WebGLRenderer: A WebGL context could not be created. Reason: ",T.statusMessage)}function et(T){let B=T.target;B.removeEventListener("dispose",et),kt(B)}function kt(T){Ra(T),je.remove(T)}function Ra(T){let B=je.get(T).programs;B!==void 0&&(B.forEach(function(K){te.releaseProgram(K)}),(T.isShaderMaterial||T.isNodeMaterial)&&te.releaseShaderCache(T))}this.renderBufferDirect=function(T,B,K,q,J,ye){B===null&&(B=nt);let ke=J.isMesh&&J.matrixWorld.determinantAffine()<0,Me=au(T,B,K,q,J);me.setMaterial(q,ke);let Re=K.index,ze=1;if(q.wireframe===!0){if(Re=W.getWireframeAttribute(K),Re===void 0)return;ze=2}let qe=K.drawRange,ot=K.attributes.position,Ne=qe.start*ze,st=(qe.start+qe.count)*ze;ye!==null&&(Ne=Math.max(Ne,ye.start*ze),st=Math.min(st,(ye.start+ye.count)*ze)),Re!==null?(Ne=Math.max(Ne,0),st=Math.min(st,Re.count)):ot!=null&&(Ne=Math.max(Ne,0),st=Math.min(st,ot.count));let It=st-Ne;if(It<0||It===1/0)return;_e.setup(J,q,Me,K,Re);let xt,gt=Y;if(Re!==null&&(xt=A.get(Re),gt=oe,gt.setIndex(xt)),J.isMesh)q.wireframe===!0?(me.setLineWidth(q.wireframeLinewidth*ft()),gt.setMode(j.LINES)):gt.setMode(j.TRIANGLES);else if(J.isLine){let Yt=q.linewidth;Yt===void 0&&(Yt=1),me.setLineWidth(Yt*ft()),J.isLineSegments?gt.setMode(j.LINES):J.isLineLoop?gt.setMode(j.LINE_LOOP):gt.setMode(j.LINE_STRIP)}else J.isPoints?gt.setMode(j.POINTS):J.isSprite&&gt.setMode(j.TRIANGLES);if(J.isBatchedMesh)if(it.get("WEBGL_multi_draw"))gt.renderMultiDraw(J._multiDrawStarts,J._multiDrawCounts,J._multiDrawCount);else{let Yt=J._multiDrawStarts,Pe=J._multiDrawCounts,ta=J._multiDrawCount,ut=Re?A.get(Re).bytesPerElement:1,On=je.get(q).currentProgram.getUniforms();for(let Zt=0;Zt<ta;Zt++)On.setValue(j,"_gl_DrawID",Zt),gt.render(Yt[Zt]/ut,Pe[Zt])}else if(J.isInstancedMesh)gt.renderInstances(Ne,It,J.count);else if(K.isInstancedBufferGeometry){let Yt=K._maxInstanceCount!==void 0?K._maxInstanceCount:1/0,Pe=Math.min(K.instanceCount,Yt);gt.renderInstances(Ne,It,Pe)}else gt.render(Ne,It)};function pl(T,B,K,q){N!==null&&T.isNodeMaterial&&N.setObject(q,T),he===!0&&Q.setState(T,K,!1),T.transparent===!0&&T.side===Dt&&T.forceSinglePass===!1?(T.side=na,T.needsUpdate=!0,Ki(T,B,q),T.side=Qa,T.needsUpdate=!0,Ki(T,B,q),T.side=Dt):Ki(T,B,q)}this.compile=function(T,B,K=null){K===null&&(K=T),N!==null&&N.renderStart(T,B,K),w=Z.get(K),w.init(B),S.push(w),K.traverseVisible(function(J){J.isLight&&J.layers.test(B.layers)&&(w.pushLight(J),J.castShadow&&w.pushShadow(J))}),T!==K&&T.traverseVisible(function(J){J.isLight&&J.layers.test(B.layers)&&(w.pushLight(J),J.castShadow&&w.pushShadow(J))}),w.setupLights(),N!==null&&N.updateLights(w.state.lightsArray),Te=this.localClippingEnabled,he=Q.init(this.clippingPlanes,Te),he===!0&&Q.setGlobalState(this.clippingPlanes,B),N!==null&&xe.render(w.state.shadowsArray,K,B);let q=new Set;return T.traverse(function(J){if(!(J.isMesh||J.isPoints||J.isLine||J.isSprite))return;let ye=J.material;if(ye)if(Array.isArray(ye))for(let ke=0;ke<ye.length;ke++){let Me=ye[ke];pl(Me,K,B,J),q.add(Me)}else pl(ye,K,B,J),q.add(ye)}),w=S.pop(),N!==null&&N.renderEnd(),q},this.compileAsync=function(T,B,K=null){let q=this.compile(T,B,K);return new Promise(J=>{function ye(){if(q.forEach(function(ke){let Re=je.get(ke).currentProgram;(Re===void 0||Re.isReady())&&q.delete(ke)}),q.size===0){J(T);return}setTimeout(ye,10)}it.get("KHR_parallel_shader_compile")!==null?ye():setTimeout(ye,10)})};let Cc=null;function eu(T){Cc&&Cc(T)}function ml(){Un.stop()}function gl(){Un.start()}let Un=new uf;Un.setAnimationLoop(eu),typeof self<"u"&&Un.setContext(self),this.setAnimationLoop=function(T){Cc=T,ce.setAnimationLoop(T),T===null?Un.stop():Un.start()},ce.addEventListener("sessionstart",ml),ce.addEventListener("sessionend",gl),this.render=function(T,B){if(B!==void 0&&B.isCamera!==!0){He("WebGLRenderer.render: camera is not an instance of THREE.Camera.");return}if(I===!0)return;N!==null&&N.renderStart(T,B);let K=ce.enabled===!0&&ce.isPresenting===!0,q=E!==null&&(H===null||K)&&E.begin(R,H);if(T.matrixWorldAutoUpdate===!0&&T.updateMatrixWorld(),B.parent===null&&B.matrixWorldAutoUpdate===!0&&B.updateMatrixWorld(),ce.enabled===!0&&ce.isPresenting===!0&&(E===null||E.isCompositing()===!1)&&(ce.cameraAutoUpdate===!0&&ce.updateCamera(B),B=ce.getCamera()),T.isScene===!0&&T.onBeforeRender(R,T,B,H),w=Z.get(T,S.length),w.init(B),w.state.textureUnits=Xe.getTextureUnits(),S.push(w),le.multiplyMatrices(B.projectionMatrix,B.matrixWorldInverse),B.isArrayCamera?fe.setFromArrayCamera(B):ee.setFromProjectionMatrix(le,_a,B.reversedDepth),Te=this.localClippingEnabled,he=Q.init(this.clippingPlanes,Te),M=ve.get(T,v.length),M.init(),v.push(M),this.info.render.frame++,ce.enabled===!0&&ce.isPresenting===!0){let ke=R.xr.getDepthSensingMesh();ke!==null&&kc(ke,B,-1/0,R.sortObjects)}kc(T,B,0,R.sortObjects),M.finish(),N!==null&&N.updateLights(w.state.lightsArray),R.sortObjects===!0&&M.sort(Ee,Je),rt=ce.enabled===!1||ce.isPresenting===!1||ce.hasDepthSensing()===!1,rt&&Ce.addToRenderList(M,T),this.info.autoReset===!0&&this.info.reset(),he===!0&&Q.beginShadows();let J=w.state.shadowsArray;if(xe.render(J,T,B),he===!0&&Q.endShadows(),(q&&E.hasRenderPass())===!1){let ke=M.opaque,Me=M.transmissive;if(w.setupLights(),B.isArrayCamera){let Re=B.cameras;if(Me.length>0)for(let ze=0,qe=Re.length;ze<qe;ze++){let ot=Re[ze];vl(ke,Me,T,ot)}rt&&Ce.render(T);for(let ze=0,qe=Re.length;ze<qe;ze++){let ot=Re[ze];xl(M,T,ot,ot.viewport)}}else Me.length>0&&vl(ke,Me,T,B),rt&&Ce.render(T),xl(M,T,B)}H!==null&&D===0&&(Xe.updateMultisampleRenderTarget(H),Xe.updateRenderTargetMipmap(H)),q&&E.end(R),T.isScene===!0&&T.onAfterRender(R,T,B),_e.resetDefaultState(),G=-1,V=null,S.pop(),S.length>0?(w=S[S.length-1],Xe.setTextureUnits(w.state.textureUnits),he===!0&&Q.setGlobalState(R.clippingPlanes,w.state.camera)):w=null,v.pop(),v.length>0?M=v[v.length-1]:M=null,N!==null&&N.renderEnd()};function kc(T,B,K,q){if(T.visible===!1)return;if(T.layers.test(B.layers)){if(T.isGroup)K=T.renderOrder;else if(T.isLOD)T.autoUpdate===!0&&T.update(B);else if(T.isLight)w.pushLight(T),T.castShadow&&w.pushShadow(T);else if(T.isSprite){let ke=B.isArrayCamera?fe:ee;if(!T.frustumCulled||T.intersectsFrustum(ke)){q&&De.setFromMatrixPosition(T.matrixWorld).applyMatrix4(le);let Me=re.update(T),Re=T.material;Re.visible&&M.push(T,Me,Re,K,De.z,null,B)}}else if(T.isMesh||T.isLine||T.isPoints){let ke=B.isArrayCamera?fe:ee;if(!T.frustumCulled||T.intersectsFrustum(ke)){let Me=re.update(T),Re=T.material;if(q&&(T.boundingSphere!==void 0?(T.boundingSphere===null&&T.computeBoundingSphere(),De.copy(T.boundingSphere.center)):(Me.boundingSphere===null&&Me.computeBoundingSphere(),De.copy(Me.boundingSphere.center)),De.applyMatrix4(T.matrixWorld).applyMatrix4(le)),Array.isArray(Re)){let ze=Me.groups;for(let qe=0,ot=ze.length;qe<ot;qe++){let Ne=ze[qe],st=Re[Ne.materialIndex];st&&st.visible&&M.push(T,Me,st,K,De.z,Ne,B)}}else Re.visible&&M.push(T,Me,Re,K,De.z,null,B)}}}let ye=T.children;for(let ke=0,Me=ye.length;ke<Me;ke++)kc(ye[ke],B,K,q)}function xl(T,B,K,q){let{opaque:J,transmissive:ye,transparent:ke}=T;w.setupLightsView(K),he===!0&&Q.setGlobalState(R.clippingPlanes,K),q&&me.viewport($.copy(q)),J.length>0&&Js(J,B,K),ye.length>0&&Js(ye,B,K),ke.length>0&&Js(ke,B,K),me.buffers.depth.setTest(!0),me.buffers.depth.setMask(!0),me.buffers.color.setMask(!0),me.setPolygonOffset(!1)}function vl(T,B,K,q){if((K.isScene===!0?K.overrideMaterial:null)!==null)return;if(w.state.transmissionRenderTarget[q.id]===void 0){let Ne=it.has("EXT_color_buffer_half_float")||it.has("EXT_color_buffer_float");w.state.transmissionRenderTarget[q.id]=new Jt(1,1,{generateMipmaps:!0,type:Ne?ha:ca,minFilter:ga,samples:Math.max(4,mt.samples),stencilBuffer:s,resolveDepthBuffer:!1,resolveStencilBuffer:!1,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,colorSpace:ct.workingColorSpace})}let ye=w.state.transmissionRenderTarget[q.id],ke=q.viewport||$;ye.setSize(ke.z*R.transmissionResolutionScale,ke.w*R.transmissionResolutionScale);let Me=R.getRenderTarget(),Re=R.getActiveCubeFace(),ze=R.getActiveMipmapLevel();R.setRenderTarget(ye),R.getClearColor(P),X=R.getClearAlpha(),X<1&&R.setClearColor(16777215,.5),R.clear(),rt&&Ce.render(K);let qe=R.toneMapping;R.toneMapping=Ea;let ot=q.viewport;if(q.viewport!==void 0&&(q.viewport=void 0),w.setupLightsView(q),he===!0&&Q.setGlobalState(R.clippingPlanes,q),Js(T,K,q),Xe.updateMultisampleRenderTarget(ye),Xe.updateRenderTargetMipmap(ye),it.has("WEBGL_multisampled_render_to_texture")===!1){let Ne=!1;for(let st=0,It=B.length;st<It;st++){let xt=B[st],{object:gt,geometry:Yt,material:Pe,group:ta}=xt;if(Pe.side===Dt&&gt.layers.test(q.layers)){let ut=Pe.side;Pe.side=na,Pe.needsUpdate=!0,yl(gt,K,q,Yt,Pe,ta),Pe.side=ut,Pe.needsUpdate=!0,Ne=!0}}Ne===!0&&(Xe.updateMultisampleRenderTarget(ye),Xe.updateRenderTargetMipmap(ye))}R.setRenderTarget(Me,Re,ze),R.setClearColor(P,X),ot!==void 0&&(q.viewport=ot),R.toneMapping=qe}function Js(T,B,K){let q=B.isScene===!0?B.overrideMaterial:null;for(let J=0,ye=T.length;J<ye;J++){let ke=T[J],{object:Me,geometry:Re,group:ze}=ke,qe=ke.material;qe.allowOverride===!0&&q!==null&&(qe=q),Me.layers.test(K.layers)&&yl(Me,B,K,Re,qe,ze)}}function yl(T,B,K,q,J,ye){N!==null&&J.isNodeMaterial&&N.setObject(T,J),T.onBeforeRender(R,B,K,q,J,ye),T.modelViewMatrix.multiplyMatrices(K.matrixWorldInverse,T.matrixWorld),T.normalMatrix.getNormalMatrix(T.modelViewMatrix),J.onBeforeRender(R,B,K,q,T,ye),J.transparent===!0&&J.side===Dt&&J.forceSinglePass===!1?(J.side=na,J.needsUpdate=!0,R.renderBufferDirect(K,B,q,J,T,ye),J.side=Qa,J.needsUpdate=!0,R.renderBufferDirect(K,B,q,J,T,ye),J.side=Dt):R.renderBufferDirect(K,B,q,J,T,ye),T.onAfterRender(R,B,K,q,J,ye)}function Ml(T){let B=0;for(let K of T)K.texture!==null&&B++;return B}function Ki(T,B,K){B.isScene!==!0&&(B=nt);let q=je.get(T),J=w.state.lights,ye=w.state.shadowsArray,ke=J.state.version,Me=te.getParameters(T,J.state,ye,B,K,w.state.lightProbeGridArray),Re=te.getProgramCacheKey(Me),ze=q.programs;q.environment=T.isMeshStandardMaterial||T.isMeshLambertMaterial||T.isMeshPhongMaterial?B.environment:null,q.fog=B.fog;let qe=T.isMeshStandardMaterial||T.isMeshLambertMaterial&&!T.envMap||T.isMeshPhongMaterial&&!T.envMap;q.envMap=k.get(T.envMap||q.environment,qe),q.envMapRotation=q.environment!==null&&T.envMap===null?B.environmentRotation:T.envMapRotation,ze===void 0&&(T.addEventListener("dispose",et),ze=new Map,q.programs=ze,q.programVariants=new Map);let ot=ze.get(Re);if(ot!==void 0){if(q.currentProgram===ot&&q.lightsStateVersion===ke)return wl(T,Me),ot}else Me.uniforms=te.getUniforms(T),N!==null&&T.isNodeMaterial&&N.build(T,K,Me),T.onBeforeCompile(Me,R),ot=te.acquireProgram(Me,Re),ze.set(Re,ot),q.uniforms=Me.uniforms;let Ne=q.uniforms;return(!T.isShaderMaterial&&!T.isRawShaderMaterial||T.clipping===!0)&&(Ne.clippingPlanes=Q.uniform),wl(T,Me),q.needsLights=iu(T),q.lightsStateVersion=ke,q.needsLights&&(Ne.ambientLightColor.value=J.state.ambient,Ne.sunLights.value=J.state.sun,Ne.sunLightShadows.value=J.state.sunShadow,Ne.directionalLights.value=J.state.directional,Ne.directionalLightShadows.value=J.state.directionalShadow,Ne.spotLights.value=J.state.spot,Ne.spotLightShadows.value=J.state.spotShadow,Ne.rectAreaLights.value=J.state.rectArea,Ne.ltc_1.value=J.state.rectAreaLTC1,Ne.ltc_2.value=J.state.rectAreaLTC2,Ne.pointLights.value=J.state.point,Ne.pointLightShadows.value=J.state.pointShadow,Ne.hemisphereLights.value=J.state.hemi,Ne.sunShadowMatrix.value=J.state.sunShadowMatrix,Ne.sunShadowCascade.value=J.state.sunShadowCascade,Ne.directionalShadowMatrix.value=J.state.directionalShadowMatrix,Ne.spotLightMatrix.value=J.state.spotLightMatrix,Ne.spotLightMap.value=J.state.spotLightMap,Ne.pointShadowMatrix.value=J.state.pointShadowMatrix),q.numLightProbeGrids=Ml(w.state.lightProbeGridArray),q.currentProgram=ot,q.uniformsList=null,ot}function tu(T,B,K,q,J){let ye=je.get(T),ke=ye.currentProgram.id+","+q+","+J,Me=ye.programVariants.get(ke);return Me===void 0?(Me=Ki(T,B,K),ye.programVariants.set(ke,Me)):(ye.currentProgram=Me,ye.uniformsList=null,ye.outputColorSpace=q,ye.toneMapping=J),Me}function _l(T){if(T.uniformsList===null){let B=T.currentProgram.getUniforms();T.uniformsList=Bi.seqWithValue(B.seq,T.uniforms)}return T.uniformsList}function wl(T,B){let K=je.get(T);K.outputColorSpace=B.outputColorSpace,K.batching=B.batching,K.batchingColor=B.batchingColor,K.instancing=B.instancing,K.instancingColor=B.instancingColor,K.instancingMorph=B.instancingMorph,K.skinning=B.skinning,K.morphTargets=B.morphTargets,K.morphNormals=B.morphNormals,K.morphColors=B.morphColors,K.morphTargetsCount=B.morphTargetsCount,K.numClippingPlanes=B.numClippingPlanes,K.numIntersection=B.numClipIntersection,K.vertexAlphas=B.vertexAlphas,K.vertexTangents=B.vertexTangents,K.toneMapping=B.toneMapping}function au(T,B,K,q,J){B.isScene!==!0&&(B=nt),Xe.resetTextureUnits();let ye=B.fog,ke=q.isMeshStandardMaterial||q.isMeshLambertMaterial||q.isMeshPhongMaterial?B.environment:null,Me=H===null?R.outputColorSpace:H.isXRRenderTarget===!0?H.texture.colorSpace:ct.workingColorSpace,Re=q.isMeshStandardMaterial||q.isMeshLambertMaterial&&!q.envMap||q.isMeshPhongMaterial&&!q.envMap,ze=k.get(q.envMap||ke,Re),qe=q.vertexColors===!0&&!!K.attributes.color&&K.attributes.color.itemSize===4,ot=!!K.attributes.tangent&&(!!q.normalMap||q.anisotropy>0),Ne=!!K.morphAttributes.position,st=!!K.morphAttributes.normal,It=!!K.morphAttributes.color,xt=Ea;q.toneMapped&&(H===null||H.isXRRenderTarget===!0)&&(xt=R.toneMapping);let gt=K.morphAttributes.position||K.morphAttributes.normal||K.morphAttributes.color,Yt=gt!==void 0?gt.length:0,Pe=je.get(q),ta=w.state.lights;if(he===!0&&(Te===!0||T!==V)){let _t=T===V&&q.id===G;Q.setState(q,T,_t)}let ut=!1,On=!1;q.version===Pe.__version?Pe.needsLights&&Pe.lightsStateVersion!==ta.state.version||J.isBatchedMesh&&Pe.batching===!1||!J.isBatchedMesh&&Pe.batching===!0||J.isBatchedMesh&&Pe.batchingColor===!0&&J._colorsTexture===null||J.isBatchedMesh&&Pe.batchingColor===!1&&J._colorsTexture!==null||J.isInstancedMesh&&Pe.instancing===!1||!J.isInstancedMesh&&Pe.instancing===!0||J.isSkinnedMesh&&Pe.skinning===!1||!J.isSkinnedMesh&&Pe.skinning===!0||J.isInstancedMesh&&Pe.instancingColor===!0&&J.instanceColor===null||J.isInstancedMesh&&Pe.instancingColor===!1&&J.instanceColor!==null||J.isInstancedMesh&&Pe.instancingMorph===!0&&J.morphTexture===null||J.isInstancedMesh&&Pe.instancingMorph===!1&&J.morphTexture!==null||Pe.envMap!==ze||q.fog===!0&&Pe.fog!==ye||Pe.numClippingPlanes!==void 0&&(Pe.numClippingPlanes!==Q.numPlanes||Pe.numIntersection!==Q.numIntersection)||Pe.vertexAlphas!==qe||Pe.vertexTangents!==ot||Pe.morphTargets!==Ne||Pe.morphNormals!==st||Pe.morphColors!==It||Pe.morphTargetsCount!==Yt||Pe.numLightProbeGrids!==Ml(w.state.lightProbeGridArray)?ut=!0:(Pe.outputColorSpace!==Me||Pe.toneMapping!==xt)&&(On=!0):(ut=!0,Pe.__version=q.version);let Zt=Pe.currentProgram;(ut===!0||On===!0)&&(Zt=On===!0?tu(q,B,J,Me,xt):Ki(q,B,J),N&&q.isNodeMaterial&&N.onUpdateProgram(q,Zt,Pe));let Ks=!1,_n=!1,Bn=!1,dt=Zt.getUniforms(),Vt=Pe.uniforms;if(me.useProgram(Zt.program)&&(Ks=!0,_n=!0,Bn=!0),q.id!==G&&(G=q.id,_n=!0),Ks||V!==T){me.buffers.depth.getReversed()&&T.reversedDepth!==!0&&(T._reversedDepth=!0,T.updateProjectionMatrix()),dt.setValue(j,"projectionMatrix",T.projectionMatrix),dt.setValue(j,"viewMatrix",T.matrixWorldInverse);let zt=dt.map.cameraPosition;zt!==void 0&&zt.setValue(j,Ge.setFromMatrixPosition(T.matrixWorld)),mt.logarithmicDepthBuffer&&dt.setValue(j,"logDepthBufFC",2/(Math.log(T.far+1)/Math.LN2)),(q.isMeshPhongMaterial||q.isMeshToonMaterial||q.isMeshLambertMaterial||q.isMeshBasicMaterial||q.isMeshStandardMaterial||q.isShaderMaterial)&&dt.setValue(j,"isOrthographic",T.isOrthographicCamera===!0),V!==T&&(V=T,_n=!0,Bn=!0)}if(Pe.needsLights&&(ta.state.sunShadowMap.length>0&&dt.setValue(j,"sunShadowMap",ta.state.sunShadowMap,Xe),ta.state.directionalShadowMap.length>0&&dt.setValue(j,"directionalShadowMap",ta.state.directionalShadowMap,Xe),ta.state.spotShadowMap.length>0&&dt.setValue(j,"spotShadowMap",ta.state.spotShadowMap,Xe),ta.state.pointShadowMap.length>0&&dt.setValue(j,"pointShadowMap",ta.state.pointShadowMap,Xe)),J.isSkinnedMesh){dt.setOptional(j,J,"bindMatrix"),dt.setOptional(j,J,"bindMatrixInverse");let _t=J.skeleton;_t&&(_t.boneTexture===null&&_t.computeBoneTexture(),dt.setValue(j,"boneTexture",_t.boneTexture,Xe))}J.isBatchedMesh&&(dt.setOptional(j,J,"batchingTexture"),dt.setValue(j,"batchingTexture",J._matricesTexture,Xe),dt.setOptional(j,J,"batchingIdTexture"),dt.setValue(j,"batchingIdTexture",J._indirectTexture,Xe),dt.setOptional(j,J,"batchingColorTexture"),J._colorsTexture!==null&&dt.setValue(j,"batchingColorTexture",J._colorsTexture,Xe));let Ia=K.morphAttributes;if((Ia.position!==void 0||Ia.normal!==void 0||Ia.color!==void 0)&&z.update(J,K,Zt),(_n||Pe.receiveShadow!==J.receiveShadow)&&(Pe.receiveShadow=J.receiveShadow,dt.setValue(j,"receiveShadow",J.receiveShadow)),(q.isMeshStandardMaterial||q.isMeshLambertMaterial||q.isMeshPhongMaterial)&&q.envMap===null&&B.environment!==null&&(Vt.envMapIntensity.value=B.environmentIntensity),Vt.dfgLUT!==void 0&&(Vt.dfgLUT.value=sx()),_n){if(dt.setValue(j,"toneMappingExposure",R.toneMappingExposure),Pe.needsLights&&nu(Vt,Bn),ye&&q.fog===!0&&ge.refreshFogUniforms(Vt,ye),ge.refreshMaterialUniforms(Vt,q,ie,be,w.state.transmissionRenderTarget[T.id]),Pe.needsLights&&Pe.numLightProbeGrids>0){let _t=x,zt=0;for(let Ba of w.state.lightProbeGridArray)Ba.texture!==null&&(_t.textures[zt]=Ba.texture,_t.min[zt]=Ba.boundingBox.min,_t.max[zt]=Ba.boundingBox.max,_t.resolution[zt]=Ba.resolution,_t.intensity[zt]=Ba.intensity,zt++);for(let Ba in _t)_t[Ba].length=zt;Vt.probesSH.value=_t.textures,Vt.probesMin.value=_t.min,Vt.probesMax.value=_t.max,Vt.probesResolution.value=_t.resolution,Vt.probesIntensity.value=_t.intensity}Bi.upload(j,_l(Pe),Vt,Xe)}if(q.isShaderMaterial&&q.uniformsNeedUpdate===!0&&(Bi.upload(j,_l(Pe),Vt,Xe),q.uniformsNeedUpdate=!1),q.isSpriteMaterial&&dt.setValue(j,"center",J.center),dt.setValue(j,"modelViewMatrix",J.modelViewMatrix),dt.setValue(j,"normalMatrix",J.normalMatrix),dt.setValue(j,"modelMatrix",J.matrixWorld),q.uniformsGroups!==void 0){let _t=q.uniformsGroups;for(let zt=0,Ba=_t.length;zt<Ba;zt++){let Al=_t[zt];we.update(Al,Zt),we.bind(Al,Zt)}}return Zt}function nu(T,B){T.ambientLightColor.needsUpdate=B,T.sunLights.needsUpdate=B,T.sunLightShadows.needsUpdate=B,T.directionalLights.needsUpdate=B,T.directionalLightShadows.needsUpdate=B,T.pointLights.needsUpdate=B,T.pointLightShadows.needsUpdate=B,T.spotLights.needsUpdate=B,T.spotLightShadows.needsUpdate=B,T.rectAreaLights.needsUpdate=B,T.hemisphereLights.needsUpdate=B}function iu(T){return T.isMeshLambertMaterial||T.isMeshToonMaterial||T.isMeshPhongMaterial||T.isMeshStandardMaterial||T.isShadowMaterial||T.isShaderMaterial&&T.lights===!0}this.getActiveCubeFace=function(){return U},this.getActiveMipmapLevel=function(){return D},this.getRenderTarget=function(){return H},this.setRenderTargetTextures=function(T,B,K){let q=je.get(T);q.__autoAllocateDepthBuffer=T.resolveDepthBuffer===!1,q.__autoAllocateDepthBuffer===!1&&(q.__useRenderToTexture=!1),je.get(T.texture).__webglTexture=B,je.get(T.depthTexture).__webglTexture=q.__autoAllocateDepthBuffer?void 0:K,q.__hasExternalTextures=!0},this.setRenderTargetFramebuffer=function(T,B){let K=je.get(T);K.__webglFramebuffer=B,K.__useDefaultFramebuffer=B===void 0},this.setRenderTarget=function(T,B=0,K=0){H=T,U=B,D=K;let q=null,J=!1,ye=!1;if(T){let Me=je.get(T);if(Me.__useDefaultFramebuffer!==void 0){me.bindFramebuffer(j.FRAMEBUFFER,Me.__webglFramebuffer),$.copy(T.viewport),ne.copy(T.scissor),Ie=T.scissorTest,me.viewport($),me.scissor(ne),me.setScissorTest(Ie),G=-1;return}else if(Me.__webglFramebuffer===void 0)Xe.setupRenderTarget(T);else if(Me.__hasExternalTextures)Xe.rebindTextures(T,je.get(T.texture).__webglTexture,je.get(T.depthTexture).__webglTexture);else if(T.depthBuffer){let qe=T.depthTexture;if(Me.__boundDepthTexture!==qe){if(qe!==null&&je.has(qe)&&(T.width!==qe.image.width||T.height!==qe.image.height))throw new Error("THREE.WebGLRenderer: Attached DepthTexture is initialized to the incorrect size.");Xe.setupDepthRenderbuffer(T)}}let Re=T.texture;(Re.isData3DTexture||Re.isDataArrayTexture||Re.isCompressedArrayTexture)&&(ye=!0);let ze=je.get(T).__webglFramebuffer;T.isWebGLCubeRenderTarget?(Array.isArray(ze[B])?q=ze[B][K]:q=ze[B],J=!0):T.samples>0&&Xe.useMultisampledRTT(T)===!1?q=je.get(T).__webglMultisampledFramebuffer:Array.isArray(ze)?q=ze[K]:q=ze,$.copy(T.viewport),ne.copy(T.scissor),Ie=T.scissorTest}else $.copy(de).multiplyScalar(ie).round(),ne.copy(Be).multiplyScalar(ie).round(),Ie=Ze;if(K!==0&&(q=C),me.bindFramebuffer(j.FRAMEBUFFER,q)&&me.drawBuffers(T,q),me.viewport($),me.scissor(ne),me.setScissorTest(Ie),J){let Me=je.get(T.texture);j.framebufferTexture2D(j.FRAMEBUFFER,j.COLOR_ATTACHMENT0,j.TEXTURE_CUBE_MAP_POSITIVE_X+B,Me.__webglTexture,K)}else if(ye){let Me=B;for(let Re=0;Re<T.textures.length;Re++){let ze=je.get(T.textures[Re]);j.framebufferTextureLayer(j.FRAMEBUFFER,j.COLOR_ATTACHMENT0+Re,ze.__webglTexture,K,Me)}}else if(T!==null&&K!==0){let Me=je.get(T.texture);j.framebufferTexture2D(j.FRAMEBUFFER,j.COLOR_ATTACHMENT0,j.TEXTURE_2D,Me.__webglTexture,K)}G=-1};function Sl(T){let B=je.get(T);return(B.__readFormat!==T.format||B.__readType!==T.type)&&(B.__readFormat=T.format,B.__readType=T.type,B.__formatReadable=mt.textureFormatReadable(T.format),B.__typeReadable=mt.textureTypeReadable(T.type)),B}this.readRenderTargetPixels=function(T,B,K,q,J,ye,ke,Me=0){if(!(T&&T.isWebGLRenderTarget)){He("WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");return}let Re=je.get(T).__webglFramebuffer;if(T.isWebGLCubeRenderTarget&&ke!==void 0&&(Re=Re[ke]),Array.isArray(Re)&&(Re=Re[0]),Re){let ze=me.getBoundFramebuffer(j.READ_FRAMEBUFFER);me.bindFramebuffer(j.READ_FRAMEBUFFER,Re);try{let qe=T.textures[Me],ot=qe.format,Ne=qe.type;T.textures.length>1&&j.readBuffer(j.COLOR_ATTACHMENT0+Me);let st=Sl(qe);if(st.__formatReadable===!1){He("WebGLRenderer.readRenderTargetPixels: renderTarget is not in RGBA or implementation defined format.");return}if(st.__typeReadable===!1){He("WebGLRenderer.readRenderTargetPixels: renderTarget is not in UnsignedByteType or implementation defined type.");return}B>=0&&B<=T.width-q&&K>=0&&K<=T.height-J&&j.readPixels(B,K,q,J,ue.convert(ot),ue.convert(Ne),ye)}finally{me.bindFramebuffer(j.READ_FRAMEBUFFER,ze)}}},this.readRenderTargetPixelsAsync=async function(T,B,K,q,J,ye,ke,Me=0){if(!(T&&T.isWebGLRenderTarget))throw new Error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");let Re=je.get(T).__webglFramebuffer;if(T.isWebGLCubeRenderTarget&&ke!==void 0&&(Re=Re[ke]),Array.isArray(Re)&&(Re=Re[0]),Re)if(B>=0&&B<=T.width-q&&K>=0&&K<=T.height-J){let ze=me.getBoundFramebuffer(j.READ_FRAMEBUFFER);me.bindFramebuffer(j.READ_FRAMEBUFFER,Re);let qe=T.textures[Me],ot=qe.format,Ne=qe.type;T.textures.length>1&&j.readBuffer(j.COLOR_ATTACHMENT0+Me);let st=Sl(qe);if(st.__formatReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in RGBA or implementation defined format.");if(st.__typeReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in UnsignedByteType or implementation defined type.");let It=j.createBuffer();j.bindBuffer(j.PIXEL_PACK_BUFFER,It),j.bufferData(j.PIXEL_PACK_BUFFER,ye.byteLength,j.STREAM_READ),j.readPixels(B,K,q,J,ue.convert(ot),ue.convert(Ne),0),j.bindBuffer(j.PIXEL_PACK_BUFFER,null),me.bindFramebuffer(j.READ_FRAMEBUFFER,ze);let xt=j.fenceSync(j.SYNC_GPU_COMMANDS_COMPLETE,0);return j.flush(),await Dd(j,xt,4),j.bindBuffer(j.PIXEL_PACK_BUFFER,It),j.getBufferSubData(j.PIXEL_PACK_BUFFER,0,ye),j.bindBuffer(j.PIXEL_PACK_BUFFER,null),j.deleteBuffer(It),j.deleteSync(xt),ye}else throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: requested read bounds are out of range.")},this.copyFramebufferToTexture=function(T,B=null,K=0){let q=Math.pow(2,-K),J=Math.floor(T.image.width*q),ye=Math.floor(T.image.height*q),ke=B!==null?B.x:0,Me=B!==null?B.y:0;Xe.setTexture2D(T,0),me.activeTexture(j.TEXTURE0),j.copyTexSubImage2D(j.TEXTURE_2D,K,0,0,ke,Me,J,ye),me.unbindTexture()},this.copyTextureToTexture=function(T,B,K=null,q=null,J=0,ye=0){let ke,Me,Re,ze,qe,ot,Ne,st,It,xt=T.isCompressedTexture?T.mipmaps[ye]:T.image;if(K!==null)ke=K.max.x-K.min.x,Me=K.max.y-K.min.y,Re=K.isBox3?K.max.z-K.min.z:1,ze=K.min.x,qe=K.min.y,ot=K.isBox3?K.min.z:0;else{let dt=Math.pow(2,-J);ke=Math.floor(T.width*dt),Me=Math.floor(T.height*dt),T.isDataArrayTexture?Re=xt.depth:T.isData3DTexture?Re=Math.floor(xt.depth*dt):Re=1,ze=0,qe=0,ot=0}q!==null?(Ne=q.x,st=q.y,It=q.z):(Ne=0,st=0,It=0);let gt=ue.convert(B.format),Yt=ue.convert(B.type),Pe;B.isData3DTexture?(Xe.setTexture3D(B,0),Pe=j.TEXTURE_3D):B.isDataArrayTexture||B.isCompressedArrayTexture?(Xe.setTexture2DArray(B,0),Pe=j.TEXTURE_2D_ARRAY):(Xe.setTexture2D(B,0),Pe=j.TEXTURE_2D),me.activeTexture(j.TEXTURE0),me.pixelStorei(j.UNPACK_FLIP_Y_WEBGL,B.flipY),me.pixelStorei(j.UNPACK_PREMULTIPLY_ALPHA_WEBGL,B.premultiplyAlpha),me.pixelStorei(j.UNPACK_ALIGNMENT,B.unpackAlignment);let ta=me.getParameter(j.UNPACK_ROW_LENGTH),ut=me.getParameter(j.UNPACK_IMAGE_HEIGHT),On=me.getParameter(j.UNPACK_SKIP_PIXELS),Zt=me.getParameter(j.UNPACK_SKIP_ROWS),Ks=me.getParameter(j.UNPACK_SKIP_IMAGES);me.pixelStorei(j.UNPACK_ROW_LENGTH,xt.width),me.pixelStorei(j.UNPACK_IMAGE_HEIGHT,xt.height),me.pixelStorei(j.UNPACK_SKIP_PIXELS,ze),me.pixelStorei(j.UNPACK_SKIP_ROWS,qe),me.pixelStorei(j.UNPACK_SKIP_IMAGES,ot);let _n=T.isDataArrayTexture||T.isData3DTexture,Bn=B.isDataArrayTexture||B.isData3DTexture;if(T.isDepthTexture){let dt=je.get(T),Vt=je.get(B),Ia=je.get(dt.__renderTarget),_t=je.get(Vt.__renderTarget);me.bindFramebuffer(j.READ_FRAMEBUFFER,Ia.__webglFramebuffer),me.bindFramebuffer(j.DRAW_FRAMEBUFFER,_t.__webglFramebuffer);for(let zt=0;zt<Re;zt++)_n&&(j.framebufferTextureLayer(j.READ_FRAMEBUFFER,j.COLOR_ATTACHMENT0,je.get(T).__webglTexture,J,ot+zt),j.framebufferTextureLayer(j.DRAW_FRAMEBUFFER,j.COLOR_ATTACHMENT0,je.get(B).__webglTexture,ye,It+zt)),j.blitFramebuffer(ze,qe,ze+ke,qe+Me,Ne,st,Ne+ke,st+Me,j.DEPTH_BUFFER_BIT,j.NEAREST);me.bindFramebuffer(j.READ_FRAMEBUFFER,null),me.bindFramebuffer(j.DRAW_FRAMEBUFFER,null)}else if(J!==0||T.isRenderTargetTexture||je.has(T)){let dt=je.get(T),Vt=je.get(B);me.bindFramebuffer(j.READ_FRAMEBUFFER,L),me.bindFramebuffer(j.DRAW_FRAMEBUFFER,F);for(let Ia=0;Ia<Re;Ia++)_n?j.framebufferTextureLayer(j.READ_FRAMEBUFFER,j.COLOR_ATTACHMENT0,dt.__webglTexture,J,ot+Ia):j.framebufferTexture2D(j.READ_FRAMEBUFFER,j.COLOR_ATTACHMENT0,j.TEXTURE_2D,dt.__webglTexture,J),Bn?j.framebufferTextureLayer(j.DRAW_FRAMEBUFFER,j.COLOR_ATTACHMENT0,Vt.__webglTexture,ye,It+Ia):j.framebufferTexture2D(j.DRAW_FRAMEBUFFER,j.COLOR_ATTACHMENT0,j.TEXTURE_2D,Vt.__webglTexture,ye),J!==0?j.blitFramebuffer(ze,qe,ze+ke,qe+Me,Ne,st,Ne+ke,st+Me,j.COLOR_BUFFER_BIT,j.NEAREST):Bn?j.copyTexSubImage3D(Pe,ye,Ne,st,It+Ia,ze,qe,ke,Me):j.copyTexSubImage2D(Pe,ye,Ne,st,ze,qe,ke,Me);me.bindFramebuffer(j.READ_FRAMEBUFFER,null),me.bindFramebuffer(j.DRAW_FRAMEBUFFER,null)}else Bn?T.isDataTexture||T.isData3DTexture?j.texSubImage3D(Pe,ye,Ne,st,It,ke,Me,Re,gt,Yt,xt.data):B.isCompressedArrayTexture?j.compressedTexSubImage3D(Pe,ye,Ne,st,It,xt.width,xt.height,Re,gt,xt.data):j.texSubImage3D(Pe,ye,Ne,st,It,ke,Me,Re,gt,Yt,xt):T.isDataTexture?j.texSubImage2D(j.TEXTURE_2D,ye,Ne,st,ke,Me,gt,Yt,xt.data):T.isCompressedTexture?j.compressedTexSubImage2D(j.TEXTURE_2D,ye,Ne,st,xt.width,xt.height,gt,xt.data):j.texSubImage2D(j.TEXTURE_2D,ye,Ne,st,ke,Me,gt,Yt,xt);me.pixelStorei(j.UNPACK_ROW_LENGTH,ta),me.pixelStorei(j.UNPACK_IMAGE_HEIGHT,ut),me.pixelStorei(j.UNPACK_SKIP_PIXELS,On),me.pixelStorei(j.UNPACK_SKIP_ROWS,Zt),me.pixelStorei(j.UNPACK_SKIP_IMAGES,Ks),ye===0&&B.generateMipmaps===!0&&B.mipmapsAutoUpdate===!0&&j.generateMipmap(Pe),me.unbindTexture()},this.initRenderTarget=function(T){je.get(T).__webglFramebuffer===void 0&&Xe.setupRenderTarget(T)},this.initTexture=function(T){T.isCubeTexture?Xe.setTextureCube(T,0):T.isData3DTexture?Xe.setTexture3D(T,0):T.isDataArrayTexture||T.isCompressedArrayTexture?Xe.setTexture2DArray(T,0):Xe.setTexture2D(T,0),me.unbindTexture()},this.resetState=function(){U=0,D=0,H=null,me.reset(),_e.reset()},typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}get coordinateSystem(){return _a}get outputColorSpace(){return this._outputColorSpace}set outputColorSpace(e){this._outputColorSpace=e;let t=this.getContext();t.drawingBufferColorSpace=ct._getDrawingBufferColorSpace(e),t.unpackColorSpace=ct._getUnpackColorSpace()}};var sc={g:[1.025,.9776,1.0359],d:[[-.684,.067,.727,.78],[-.915,.273,.296,1.3],[.105,-.422,.9,.67],[-.275,.509,.816,.72],[-.92,-.116,.374,1.16],[-.649,.165,.743,.77],[-.315,-.55,.773,.75],[-.637,.711,.297,1.3],[.444,-.006,.896,.68],[-.693,.225,.685,.81],[-.498,-.488,.717,.79],[-.212,.331,.919,.66],[-.69,-.284,.665,.83],[-.959,.116,.259,1.38],[-.232,-.62,.749,.77],[-.214,.835,.507,.98],[-.985,.043,.165,1.64],[-.148,.237,.96,.64],[-.114,-.466,.877,.69],[-.679,.411,.608,.88],[-.588,-.201,.783,.74],[-.88,.153,.45,1.05],[-.579,-.581,.572,.91],[.082,.61,.788,.74],[-.866,-.055,.497,.99],[-.957,.201,.209,1.51],[.593,-.519,.615,.87],[-.856,.296,.424,1.09],[-.883,-.343,.322,1.25],[-.608,.092,.789,.74],[-.254,-.72,.646,.85],[-.314,.907,.281,1.33],[-.638,.055,.768,.75],[-.883,.249,.398,1.13],[-.834,-.444,.328,1.24],[.727,.466,.505,.98],[-.686,-.153,.712,.79],[-.931,.165,.327,1.24],[.116,-.561,.82,.72],[-.223,.658,.719,.79],[-.955,-.031,.296,1.3],[-.661,.213,.72,.79],[-.373,-.509,.776,.75],[-.94,.32,.122,1.78],[-.076,-.32,.945,.65],[-.733,.104,.672,.82],[-.375,-.639,.671,.82],[.318,.769,.554,.93],[-.761,.018,.648,.84],[-.949,.225,.219,1.48],[-.049,-.477,.878,.69],[-.568,.366,.737,.77],[-.967,-.237,.089,1.92],[.419,.128,.899,.67],[-.19,-.601,.777,.75],[-.56,.561,.61,.88],[.248,-.08,.965,.64],[-.709,.177,.683,.81],[-.55,-.53,.646,.85],[-.831,.284,.478,1.02],[-.618,-.377,.69,.81],[-.981,.08,.176,1.6],[.493,-.835,.244,1.42],[.049,.948,.316,1.26],[-.938,.055,.342,1.22],[-.678,.261,.687,.81],[-.35,-.433,.831,.71],[-.773,.488,.407,1.11],[-.634,-.128,.763,.76],[-.899,.165,.405,1.11],[-.765,-.55,.334,1.23],[.543,.685,.486,1.01],[-.703,-.018,.711,.79],[-.93,.213,.301,1.29],[.048,-.498,.866,.69],[-.886,.32,.336,1.23],[-.916,-.296,.272,1.35],[-.689,.116,.715,.79],[-.362,-.63,.687,.81],[-.597,.8,.063,2.04],[.968,.031,.249,1.41],[-.691,.237,.683,.82],[-.469,-.466,.75,.77],[.562,.388,.73,.78],[-.685,-.225,.693,.81],[-.956,.141,.258,1.38],[-.084,-.591,.802,.73],[-.379,.581,.72,.79],[-.969,-.067,.236,1.44],[.291,.189,.938,.65],[-.14,-.53,.837,.71],[-.919,.296,.26,1.38],[-.244,-.354,.903,.67],[-.811,.092,.578,.91],[-.554,-.769,.318,1.26],[.199,.867,.457,1.04],[-.89,.043,.455,1.05],[-.959,.249,.136,1.73],[.168,-.455,.874,.69],[-.307,.444,.842,.71],[-.929,-.177,.326,1.25],[-.632,.153,.76,.76],[-.272,-.571,.775,.75],[-.678,.63,.379,1.16],[-.619,-.043,.784,.74],[-.872,.201,.446,1.06],[-.816,-.509,.275,1.35],[.836,.308,.454,1.05],[-.377,-.331,.865,.69],[-.921,.104,.375,1.16],[.281,-.667,.69,.81],[-.12,.737,.665,.83],[-.873,.006,.488,1.01],[-.65,.225,.726,.78],[-.349,-.488,.8,.73],[-.932,.343,.121,1.79],[.229,-.261,.938,.65],[-.755,.128,.643,.85],[-.428,-.61,.667,.83],[.339,.53,.777,.75],[-.691,-.092,.717,.79],[-.956,.177,.233,1.44],[.026,-.54,.841,.71],[-.908,.273,.319,1.26],[-.8,-.4,.447,1.06],[.043,.08,.996,.63],[.003,-.901,.433,1.08],[-.164,.969,.187,1.57],[-.628,.067,.775,.75],[-.885,.261,.386,1.14],[-.822,-.433,.37,1.17],[-.058,.498,.865,.69],[-.866,-.128,.484,1.01],[-.98,.165,.115,1.81],[.434,-.55,.713,.79],[.013,.694,.72,.79],[-.907,-.006,.422,1.09],[-.615,.213,.759,.76],[-.257,-.498,.828,.71],[-.927,.331,.178,1.59],[-.273,-.284,.919,.66],[-.9,.116,.419,1.09],[-.615,-.63,.474,1.02],[.514,.814,.271,1.36],[-.694,.031,.72,.79],[-.921,.237,.31,1.27],[.071,-.466,.882,.68],[-.407,.4,.821,.72],[-.933,-.213,.289,1.32],[-.669,.141,.729,.78],[-.388,-.581,.716,.79],[-.788,.591,.172,1.61],[.26,-.055,.964,.64],[-.673,.189,.715,.79],[-.53,-.519,.67,.82],[-.671,.296,.68,.82],[-.875,-.354,.331,1.24],[-.973,.092,.212,1.5],[.012,-.745,.667,.83],[-.232,.885,.404,1.12],[-.996,.043,.08,1.96],[.893,.249,.376,1.16],[-.158,-.455,.876,.69],[-.641,.455,.618,.87],[-.246,-.165,.955,.64],[-.79,.153,.594,.89],[-.548,-.571,.612,.88],[.234,.649,.724,.78],[-.769,-.031,.639,.85],[-.936,.201,.29,1.32],[.275,-.509,.816,.72],[-.858,.308,.412,1.1],[-.838,-.32,.442,1.06],[-.626,.104,.773,.75],[-.214,-.658,.722,.79],[-.535,.753,.382,1.15],[-.639,.018,.769,.75],[-.883,.225,.411,1.11],[-.829,-.477,.291,1.31],[.606,.354,.712,.79],[-.664,-.249,.706,.8],[-.947,.128,.294,1.31],[-.083,-.601,.795,.74],[-.364,.54,.759,.76],[-.951,-.092,.295,1.31],[-.665,.177,.725,.78],[-.392,-.54,.745,.77],[-.953,.284,.1,1.87],[.763,-.388,.517,.97],[-.692,.08,.718,.79],[-.299,-.867,.398,1.12],[.296,.926,.234,1.44],[-.736,.055,.675,.82],[-.935,.261,.24,1.43],[-.093,-.444,.891,.68],[-.502,.477,.722,.79],[-.977,-.141,.163,1.64],[-.269,.165,.949,.65],[-.086,-.561,.824,.72],[-.51,.667,.543,.94],[-.273,-.018,.962,.64],[-.853,.213,.476,1.02],[-.632,-.498,.594,.89],[-.838,.32,.442,1.06],[-.643,-.308,.701,.8],[-.983,.116,.14,1.72],[.118,-.639,.76,.76],[-.042,.785,.619,.87],[-.943,.031,.331,1.24],[-.648,.237,.724,.78],[-.25,-.477,.843,.71],[-.803,.377,.461,1.04],[-.621,-.237,.747,.77],[-.93,.141,.339,1.22],[-.786,-.591,.182,1.58],[.753,.571,.328,1.24],[-.638,-.067,.767,.75],[-.845,.189,.5,.99],[.16,-.53,.833,.71],[-.879,.284,.383,1.15],[-.916,-.366,.165,1.64],[-.646,.08,.759,.76],[-.293,-.8,.524,.96],[-.498,.848,.182,1.58],[.261,.043,.965,.64],[-.815,.249,.523,.96],[-.552,-.455,.699,.8],[.246,.433,.867,.69],[-.715,-.189,.673,.82],[-.96,.153,.234,1.44],[-.115,-.581,.806,.73],[-.432,.62,.655,.84],[-.991,-.043,.128,1.76],[-.588,.201,.783,.74],[-.213,-.519,.828,.71],[-.924,.308,.226,1.46],[-.301,-.331,.894,.68],[-.887,.092,.453,1.05],[-.688,-.694,.213,1.49],[.088,.728,.679,.82],[-.745,.006,.667,.83],[-.971,.225,.078,1.97],[.859,-.488,.155,1.67],[-.635,.343,.692,.81],[-.828,-.273,.49,1],[-.615,.128,.778,.75],[-.308,-.61,.73,.78],[-.689,.519,.505,.98],[-.558,-.104,.824,.72],[-.794,.177,.581,.9],[-.685,-.54,.489,1],[.587,.273,.762,.76],[-.05,-.411,.91,.67],[-.924,.067,.376,1.16],[.241,-.948,.21,1.5],[-.003,.982,.189,1.56]],k:[[-.159,-.618,.77,.227],[-.668,.229,.708,.243],[.32,.728,.607,.126],[-.955,.069,.29,.405]]};var Dn=14,da=i=>{let e=new Ke(i);return new O(e.r,e.g,e.b)},gn=new O(-.56,.52,.645).normalize(),Oe={uV:{value:0},uRes:{value:new se(1,1)},uDpr:{value:1},uD:{value:1900},uSun:{value:gn},uS:{value:1},uSunC:{value:new O(.47,.435,.375)},uAmb:{value:new O(.555,.568,.592)},uEnvG:{value:new O(1,1,1)},uSlope:{value:.56},uDim:{value:0},uEye:{value:new se},uSky:{value:null},uSkM:{value:[0,1,2,3].map(()=>new ht)},uSkD:{value:[0,1,2,3].map(()=>new at(0,0,1,1))},uSkP:{value:new at(0,1,2.4,0)},uShA:{value:null},uShW:{value:0},uAmT:{value:null},uEnvT:{value:null},uTurn:{value:new at(-1,0,63,0)},uPour:{value:new at(-1,0,0,0)},uRoll:{value:new at(-1,0,0,0)},uPl:{value:null},uSh:{value:null},uAo:{value:null},uPc:{value:Array.from({length:Dn},()=>new at(1,1,1,1e9))},uPg:{value:Array.from({length:Dn},()=>new at(1,.5,0,0))},uSM:{value:new ht},uSMap:{value:null},uSTx:{value:1/3072},uOpen:{value:0},uFlr:{value:-1e9},uJit:{value:new se}},Vi=`
uniform float uV,uDpr,uD,uOpen,uS,uSlope; uniform vec2 uRes,uEye; uniform vec4 uPour,uRoll,uTurn; uniform vec3 uSun,uSunC,uAmb; uniform vec4 uPc[${Dn}],uPg[${Dn}]; uniform sampler2D uPl;
// paint: colour blocks down the page (rgb, start y) with a taped edge
int band(float y){ int k=0; for(int i=1;i<${Dn};i++){ if(y>=uPc[i].w) k=i; } if(k==int(uRoll.x)&&y>uRoll.y) k-=1; return k; }
// daylight through a tall side window: slanted bands, two uprights, olive leaves outside
// the last wall: a window with slats, uOpen turns them from shut to open
float slats(vec2 p,float soft,int k){
  float s=uS; vec2 q=vec2(p.x,p.y-uPc[k].w)/s; float t=q.y-q.x*.34+452.; t=t>873.?t-888.:t; float w=15.*soft; float win=smoothstep(-w,w,t-14.)*(1.-smoothstep(-w,w,t-846.)); float X=q.x+q.y*.10; float mu=min(abs(X-478.),abs(X-1004.)); win*=smoothstep(9.-w*.4,9.+w*.8,mu); win*=smoothstep(6.-w*.4,6.+w*.8,abs(t-430.));
  float P=37.; float f=fract(t/P); float d=mix(.0,1.10,uOpen); float e=4.2*soft/P; float c=.5; float h=d*.5; float lit=smoothstep(c-h-e,c-h+e,f)*(1.-smoothstep(c+h-e,c+h+e,f)); lit=mix(lit,1.,smoothstep(.86,1.,uOpen))*smoothstep(0.,.06,uOpen);
  return win*lit*mix(1.55,2.35,smoothstep(.80,1.,uOpen)); }
float turnAt(float x){ float i=(floor(x/(uTurn.z*uS))+.5)*uTurn.z*uS/(uRes.x/uDpr); return clamp((uTurn.y-.60*clamp(i,-.05,1.05))/.40,0.,1.); }
float gob(vec2 p,float soft,int k){
  vec4 g=uPg[k]; float tn=1.; if(g.x>1.5){ tn=k==int(uTurn.x)?turnAt(p.x):1.; tn=smoothstep(.35,.65,tn); if(tn>=1.) return slats(p,soft,k); g=uPg[k-1]; } float s=uS; vec2 q=vec2(p.x,p.y-uV*g.z)/s; float t=q.y-q.x*uSlope+g.w; float w=30.*soft;
  float P=840.; float a=mod(t,P); float b1=smoothstep(-w,w,a)*(1.-smoothstep(330.-w,330.+w,a)),b2=smoothstep(376.-w,376.+w,a)*(1.-smoothstep(706.-w,706.+w,a)),b3=smoothstep(P-w,P+w,a);
  float band=max(max(b1,b2),b3); float X=mod(q.x+q.y*.05+250.,430.); band*=1.-(1.-smoothstep(13.-w*.6,13.+w*.9,abs(X-215.)))*.82;
  float r=mix(1.,band,g.x); return tn<1.&&tn>0.?mix(r,slats(p,soft,k),tn):r;
}
vec3 toOut(vec3 c){ // Khronos PBR Neutral, so brand colours stay themselves
  float x=min(c.r,min(c.g,c.b)); float o=x<.08?x-6.25*x*x:.04; c-=o; float p=max(c.r,max(c.g,c.b)); const float s=.76,d=.24;
  if(p>=s){ float n=1.-d*d/(p+d-s); c*=n/p; float g=1.-1./(.15*(p-n)+1.); c=mix(c,vec3(n),g); }
  c=clamp(c,0.,1.); return mix(c*12.92,1.055*pow(c,vec3(1./2.4))-.055,step(.0031308,c)); }
`,Ef=`
vec3 wallOut(vec3 c){ c=mix(c,.90+.10*(1.-exp(-(c-.90)/.10)),step(.90,c)); c=clamp(c,0.,1.); c=mix(c*12.92,1.055*pow(c,vec3(1./2.4))-.055,step(.0031308,c)); return c+(fract(52.9829189*fract(dot(floor(gl_FragCoord.xy),vec2(.06711056,.00583715))))-.5)/255.; }
`,Sf="void main(){ gl_Position=vec4(position.xy,0.,1.); }",Tf=`
vec3 shadeWall(vec2 p,vec3 alb,float thick){
  vec2 u=p/512.; vec3 n1=texture(uPl,u).rgb,n2=texture(uPl,vec2(u.y,-u.x)*.193+.31).rgb; vec2 g=(n1.xy-.5)*.13+(n2.xy-.5)*.20; float hgt=(n1.z-.5)*.6+(n2.z-.5);
  vec2 fu=gl_FragCoord.xy/uRes; vec2 L=mix(texture(uSh,fu).rg,texture(uShA,fu).rg,uShW); vec3 n=normalize(vec3(g+vec2(0.,thick),1.)); float nl=max(dot(n,uSun),0.)/uSun.z;
  float sun=L.r*1.6*nl; float amb=L.g*(1.+.18*dot(g,vec2(-.4,.9))); float lu=dot(alb,vec3(.3,.6,.1)); alb*=1.+hgt*.022;
  vec3 c=alb*(uSunC*sun+uAmb*amb); c+=.012*sun*pow(max(nl-.62,0.),2.)*(1.-lu); return c; }
`,Rf=`
struct Slat{ float face,x,shade,gap; vec3 n; };
Slat slat(vec2 p,float t){ float w=uTurn.z*uS, i=floor(p.x/w), c=(i+.5)*w, xi=p.x-c, R=w/1.7320508; float ph=smoothstep(0.,1.,t)*2.0943951; vec3 th=vec3(-1.0471976,1.0471976,3.1415927)-ph; vec3 X=R*sin(th), Z=R*cos(th); Slat s; s.gap=0.; float b;
  if(xi>=X.x&&xi<X.y&&cos(-ph)>0.){ float u=(xi-X.x)/max(X.y-X.x,1e-3); s.face=0.; s.x=i*w+u*w; b=-ph; s.shade=mix(Z.x,Z.y,u); } else if(xi>=X.y&&xi<=X.z){ float u=(xi-X.y)/max(X.z-X.y,1e-3); s.face=1.; s.x=i*w+u*w; b=2.0943951-ph; s.shade=mix(Z.y,Z.z,u); } else { s.face=ph>1.05?1.:0.; s.x=p.x; s.gap=1.; s.shade=-R; b=0.; }
  s.n=vec3(sin(b),0.,cos(b)); s.shade=smoothstep(-.95*R,.5*R,s.shade); return s; }
vec3 slatLit(Slat s,vec3 alb,vec2 L){ float nl=max(dot(s.n,uSun),0.)/uSun.z; float a=(.60+.40*s.n.z)*(.42+.58*s.shade)*(1.-.10*s.n.x); return s.gap>.5?vec3(.010,.017,.021)*(.4+L.g):alb*(uSunC*L.r*1.6*min(nl,1.45)*mix(.35,1.,s.shade)+uAmb*L.g*a); }
`,ox=`
uniform sampler2D uEnvT; uniform vec3 uEnvG;
float hs(float n){ return fract(sin(n*91.345)*43758.5453); }
float smin(float a,float b,float k){ float h=max(k-abs(a-b),0.)/k; return min(a,b)-h*h*k*.25; }
// paint that runs down the wall: a wavy front with drips of different length; q in design units from the band's top, below zero is inside the paint
float pour(vec2 q){ float d=q.y-(uPour.y+uPour.z*(.30*sin(q.x*.0052+1.3)+.16*sin(q.x*.0141+.4))); const float W=47.; float c=floor(q.x/W);
  for(int i=-1;i<=1;i++){ float id=c+float(i),h=hs(id),h2=hs(id+57.),h3=hs(id+113.); if(h<.20) continue; float cx=(id+.5+(h2-.5)*.55)*W, r=5.4+h3*8.6; float b=uPour.y+uPour.z*(.30*sin(cx*.0052+1.3)+.16*sin(cx*.0141+.4)), e=b+uPour.z*(.10+1.35*h*h); float y=clamp(q.y,b-12.,e); float u=clamp((q.y-b)/max(e-b,1.),0.,1.); float w=r*(1.-.42*smoothstep(0.,.6,u)+.44*smoothstep(.62,1.,u)); d=smin(d,length(vec2(q.x-cx,q.y-y))-w,20.); }
  return d; }
float bead(float d,vec2 q){ if(d>0.) return 0.; float f=.13*sin(q.x*.013+1.4*sin(q.y*.0032+.7))+.08*sin(q.x*.031+2.+1.1*sin(q.y*.0045+q.x*.002))+.05*sin(q.x*.067+.8*sin(q.y*.0071)); return 6.2*(1.-exp(d/6.5))+f*11.*smoothstep(0.,-80.,d)*exp(min(d+120.,0.)/150.); }
vec3 roomAt(vec3 r,float l){ return textureLod(uEnvT,vec2(atan(r.z,r.x)/6.2831853+.5,asin(clamp(r.y,-1.,1.))/3.1415927+.5),l).rgb*uEnvG; }
vec3 wetWall(vec2 p,vec3 old,vec3 alb,vec2 L){ vec2 q=vec2(p.x-uRes.x/uDpr*.5,p.y-uPc[int(uPour.x)].w)/uS; float d=pour(q); float cov=clamp(.5-d*uS*uDpr*.8,0.,1.);
  vec2 so=vec2(uSun.x,-uSun.y)/uSun.z*5.; float sh=d>0.?smoothstep(2.2,-2.2,pour(q+so)):0.; vec3 c0=old*(uSunC*L.r*1.6*(1.-sh)+uAmb*L.g*(1.-.35*exp(-max(d,0.)/7.))); if(cov<=0.) return c0;
  float e=1.1,h0=bead(d,q),hx=bead(pour(q+vec2(e,0.)),q+vec2(e,0.)),hy=bead(pour(q+vec2(0.,e)),q+vec2(0.,e)); vec3 n=normalize(vec3(-(hx-h0)/e,(hy-h0)/e,1.)); vec3 vd=normalize(vec3(p.x-uRes.x/uDpr*.5-uEye.x,-(p.y-uV-uRes.y/uDpr*.5)-uEye.y,-uD));
  float nl=max(dot(n,uSun),0.)/uSun.z; vec3 c=alb*(uSunC*L.r*1.6*nl+uAmb*L.g*(.86+.14*n.y)*(1.-.18*smoothstep(-9.,0.,d))); vec3 r=reflect(vd,n); float wt=(1.-uPour.w)*exp(-max(-d-30.,0.)/520.); float F=.045+.955*pow(1.-max(dot(n,-vd),0.),5.); c+=roomAt(r,1.8)*F*wt*mix(.34,1.15,exp(min(d+16.,0.)/46.))+uSunC*L.r*1.6*pow(max(dot(r,uSun),0.),340.)*9.*wt; return mix(c0,c,cov); }
`,cx=Vi+Ef+"uniform sampler2D uSh,uShA; uniform float uShW; layout(location=0) out highp vec4 o;"+Tf+Rf+ox+`
void main(){ vec2 f=gl_FragCoord.xy/uDpr; vec2 p=vec2(f.x,uRes.y/uDpr-f.y+uV);
  int k=band(p.y); float e=1e9; vec3 a=uPc[k].rgb; float d0=p.y-uPc[k].w; float wob=(texture(uPl,vec2(p.x/900.,.37)).z-.5)*2.4+(texture(uPl,vec2(p.x/170.,.71)).z-.5)*.7;
  float aa=.55; if(k>0){ float t=clamp((d0+wob*.5)/aa+.5,0.,1.); a=mix(uPc[k-1].rgb,a,t); e=d0+wob*.5; }
  if(k<${Dn-1}){ float d1=p.y-uPc[k+1].w; if(d1>-4.&&(k+1!=int(uRoll.x)||(d1<1.&&uRoll.y>uPc[k+1].w+3.))&&(k+1!=int(uPour.x)||uPour.y>6.)){ float t=clamp((d1+wob*.5)/aa+.5,0.,1.); a=mix(a,uPc[k+1].rgb,t); if(-d1<abs(e)) e=d1+wob*.5; } }
  if(k==int(uPour.x)&&uPour.y<4000.){ vec2 fu=gl_FragCoord.xy/uRes; vec2 L=mix(texture(uSh,fu).rg,texture(uShA,fu).rg,uShW); o=vec4(wallOut(wetWall(p,uPc[k-1].rgb,a,L)),1.); return; }
  if(k==int(uTurn.x)){ float t=turnAt(p.x); if(t<=0.){ a=uPc[k-1].rgb; e=1e9; } else if(t<1.){ vec2 fu=gl_FragCoord.xy/uRes; vec2 L=mix(texture(uSh,fu).rg,texture(uShA,fu).rg,uShW); Slat s=slat(p,t); vec3 al=s.face<.5?uPc[k-1].rgb:uPc[k].rgb; al*=1.+(texture(uPl,vec2(s.x,p.y)/512.).z-.5)*.05; o=vec4(wallOut(slatLit(s,al,L)),1.); return; } }
  if(k+1==int(uTurn.x)&&-(p.y-uPc[k+1].w)<abs(e)+1.) { if(turnAt(p.x)<=.5){ a=uPc[k].rgb; e=1e9; } }
  if(k+1==int(uRoll.x)&&p.y>uRoll.y) e=1e9;
  float lip=exp(-e*e/1.6)*.22; o=vec4(wallOut(shadeWall(p,a,lip)),1.); }`,hx="out vec2 vP; out vec2 vT; uniform vec4 uBox; uniform float uV; uniform vec2 uRes; uniform float uDpr; void main(){ vT=uv; vP=vec2(uBox.x+uv.x*uBox.z,uBox.y+(1.-uv.y)*uBox.w); vec2 s=uRes/uDpr; gl_Position=vec4(vP.x/s.x*2.-1.,1.-(vP.y-uV)/s.y*2.,0.,1.); }",lx=Vi+Ef+"uniform sampler2D uSh,uShA,uMask; uniform vec3 uInk,uInk2; uniform float uAl,uShW,uLit,uDim; in vec2 vP; in vec2 vT; uniform vec4 uBox; layout(location=0) out highp vec4 o;"+Tf+Rf+`
void main(){ vec2 vt=vT; Slat s; float t=1.; if(uLit<-1.5){ t=turnAt(vP.x); if(t<=0.) discard; if(t<1.){ s=slat(vP,t); if(s.face<.5||s.gap>.5) discard; vt.x=(s.x-uBox.x)/uBox.z; } } vec2 m=texture(uMask,vt).rg; float a=m.r; if(a<.004) discard; if(uRoll.x>0.&&vP.y>uRoll.y&&uLit<-.5&&uLit>-1.5) discard; vec3 ink=mix(uInk,uInk2,m.g/max(m.r,.001)); vec3 c; if(t<1.){ vec2 fu=gl_FragCoord.xy/uRes; c=wallOut(slatLit(s,ink,mix(texture(uSh,fu).rg,texture(uShA,fu).rg,uShW))); } else c=wallOut(shadeWall(vP,ink,0.)); if(uLit>.5) c=mix(c,vec3(1.,.972,.925),uDim); o=vec4(c*a*uAl,a*uAl); }`,If=`uniform highp sampler2DShadow uSky; uniform mat4 uSkM[4]; uniform vec4 uSkD[4]; uniform vec4 uSkP; const float AMK=.86;
`,dx=Vi+`uniform sampler2D tM,uAo,uAmT; const float AMK=.86; uniform vec2 uT; uniform float uZ; out vec4 o; const int N=26;
void main(){ vec2 uv=gl_FragCoord.xy*uT; vec2 p=vec2(uv.x*uRes.x,(1.-uv.y)*uRes.y)/uDpr; p.y+=uV; int k=band(p.y); vec2 lo=texture(uAo,uv).rg; float sh=0.;
  if(lo.r>.0015){ float s=0.,t=0.; const float R=9.; float zA=lo.g/max(lo.r,.002)*uZ, pA=clamp(zA*.019,1.9,R);
    for(int i=0;i<N;i++){ float fi=float(i)+.5; float r=R*sqrt(fi/float(N)); float a=fi*2.399963; vec2 q=texture(tM,uv+vec2(cos(a),sin(a))*r*uT).rg; float pr=q.r<.01?pA:clamp(q.g/q.r*uZ*.019,1.9,R); float w=smoothstep(pr+1.1,pr-1.1,r)/(pr*pr); s+=q.r*w; t+=w; }
    sh=s/max(t,1e-4); float fr=smoothstep(200.,330.,zA); sh=mix(sh,smoothstep(0.,1.,lo.r)*.74,fr); }
  float amb=mix(1.,texture(uAmT,uv).r,AMK); if(uPg[k].x>1.5) amb*=mix(1.,mix(.62,.92,uOpen),k==int(uTurn.x)?smoothstep(.35,.65,turnAt(p.x)):1.);
  o=vec4(gob(p,1.,k)*(1.-sh)/1.6,amb,0.,1.); }`,fx=Vi+If+"uniform vec2 uT; out vec4 o; void main(){ vec2 uv=gl_FragCoord.xy*uT; vec2 s=uRes/uDpr; vec3 P=vec3((uv.x-.5)*s.x,-(uV+(1.-uv.y)*s.y),0.); float a=0.,t=1e-4; for(int j=0;j<4;j++){ float c=uSkD[j].z*uSkD[j].w; vec3 q=(uSkM[j]*vec4(P,1.)).xyz; float v=0.; for(int i=0;i<14;i++){ float r=sqrt((float(i)+.5)/14.),g=float(i)*2.399963+float(j); v+=texture(uSky,vec3(q.xy+vec2(cos(g),sin(g))*r*.0135,q.z)); } a+=c*v/14.; t+=c; } o=vec4(a/t,a/t,0.,1.); }",ux=Vi+If+"uniform mat4 uSM; uniform highp sampler2DShadow uSMap; uniform vec2 uT; out vec4 o; void main(){ vec2 uv=gl_FragCoord.xy*uT; vec2 s=uRes/uDpr; vec2 p=vec2(uv.x*s.x,uV+(1.-uv.y)*s.y); vec3 P=vec3(p.x-s.x*.5,-p.y,0.); int k=band(p.y); vec3 q=(uSM*vec4(P,1.)).xyz*.5+.5; float sun=texture(uSMap,q); float a=0.,t=1e-4; for(int j=0;j<4;j++){ float c=uSkD[j].z*uSkD[j].w; a+=c*texture(uSky,(uSkM[j]*vec4(P,1.)).xyz); t+=c; } float amb=mix(1.,a/t,AMK); if(uPg[k].x>1.5) amb*=mix(1.,mix(.62,.92,uOpen),k==int(uTurn.x)?smoothstep(.35,.65,turnAt(p.x)):1.); o=vec4(gob(p,1.,k)*sun/1.6,amb,0.,1.); }",bx="precision highp float; uniform sampler2D tM; uniform vec2 uT; uniform vec3 uG; out vec4 o; void main(){ o=vec4((exp2(texture(tM,gl_FragCoord.xy*uT).rgb*14.5-9.)-.00195)*uG,1.); }",px="precision highp float; uniform sampler2D tM; uniform vec2 uT,uDir; out vec4 o; void main(){ vec2 uv=gl_FragCoord.xy*uT; vec2 s=vec2(0.); float w=0.; for(int i=-7;i<=7;i++){ float k=exp(-float(i*i)/22.); s+=texture(tM,uv+uDir*uT*float(i)).rg*k; w+=k; } o=vec4(s/w,0.,1.); }",mx="precision highp float; uniform sampler2D tM; uniform vec2 uT; out vec4 o; void main(){ vec2 s=vec2(0.); for(int i=0;i<4;i++) for(int j=0;j<4;j++) s+=texture(tM,(gl_FragCoord.xy+(vec2(i,j)-1.5)*.25)*uT).rg; o=vec4(s/16.,0.,1.); }",gx="precision highp float; uniform sampler2D tM,tN; uniform vec2 uT,uT2; uniform float uW; out vec4 o; void main(){ o=texture(tM,gl_FragCoord.xy*uT); if(uW>0.) o=mix(o,texture(tN,gl_FragCoord.xy*uT2),uW); }",Af="precision highp float; uniform sampler2D tM; uniform vec2 uT; out vec4 o; void main(){ o=texture(tM,gl_FragCoord.xy*uT); }",xx=new O,nl=new O,Cf=new O,vx=new O(0,1,0),yx=new ht,ni=1024,rc=48,kf=()=>{nl.crossVectors(vx,gn).normalize(),Cf.crossVectors(gn,nl).normalize()},Mx=(i,e,t)=>{let a=Math.min(1,Math.max(0,(t-i)/(e-i)));return a*a*(3-2*a)};kf();var oc=class{constructor(e){this.r=new ac({canvas:e,antialias:!1,alpha:!1,depth:!1,stencil:!1,powerPreference:"high-performance",preserveDrawingBuffer:!1}),this.r.autoClear=!1,this.r.outputColorSpace=Xn,this.r.toneMapping=Ea,this.r.shadowMap.enabled=!1,this.r.info.autoReset=!1,this.scene=new Jn,this.scene.matrixWorldAutoUpdate=!0,this.cam=new aa(24,1.8,100,6e3),this.cam.updateProjectionMatrix=()=>{},this.sunCam=new Qn(-1,1,1,-1,1,3600),this.ex=this.ey=0,this.casters=new Set,this.fs=new lt(new Aa(2,2),null),this.fs.frustumCulled=!1,this.fsS=new Jn,this.fsS.add(this.fs),this.fsC=new Zn;let t=(h,d,b={})=>new Ft({glslVersion:za,vertexShader:Sf,fragmentShader:h,uniforms:d,depthTest:!1,depthWrite:!1,toneMapped:!1,...b}),a=()=>({value:new se}),n=()=>({value:null});this.mWall=t(cx,Oe),this.mAmb=t(fx,{...Oe,uT:a()}),this.mAccW=t(ux,{...Oe,uT:a()},{transparent:!0,blending:ia,blendSrc:Is,blendDst:Cs,blendEquation:sa}),this.mBlur=t(dx,{...Oe,tM:n(),uT:a(),uZ:{value:640}}),this.mGaus=t(px,{tM:n(),uT:a(),uDir:a()}),this.mBox=t(mx,{tM:n(),uT:a()}),this.mCopy=t(Af,{tM:n(),uT:a()}),this.mAcc=t(Af,{tM:n(),uT:a()},{transparent:!0,blending:ia,blendSrc:Is,blendDst:Cs,blendEquation:sa}),this.mComp=t(gx,{tM:n(),tN:n(),uT:a(),uT2:a(),uW:{value:0}},{transparent:!0,blending:ia,blendSrc:Bt,blendDst:zi,blendEquation:sa});let s=h=>new Jt(4,4,{depthBuffer:!1,minFilter:At,magFilter:At,generateMipmaps:!1,...h}),r=this.r.extensions.has("EXT_color_buffer_float")||this.r.extensions.has("EXT_color_buffer_half_float")?{type:ha}:{};this.hf=r,this.rt=s,this.tMask=s({samples:4,format:la,resolveDepthBuffer:!1}),this.tSh=s(r),this.tA=s(r),this.tB=s(r),this.tQ=s(r),this.tP=s(r),this.tAcc=this.tHold=this.tShA=null,this.nAcc=0,this.tObj=s({samples:4,depthBuffer:!0,resolveDepthBuffer:!1});let c=h=>{let d=new La(h,h,xa);return d.compareFunction=Us,d.minFilter=d.magFilter=At,new Jt(h,h,{depthTexture:d,depthBuffer:!0,minFilter:vt,magFilter:vt})},o=this.SN=3072;this.tSun=c(o),Oe.uSMap.value=this.tSun.depthTexture,Oe.uSTx.value=1/o,this.tSky=c(2*ni),this.tSky.scissorTest=!0,Oe.uSky.value=this.tSky.depthTexture,this.skM=0,this.skV=0,Oe.uSh.value=Oe.uShA.value=this.tSh.texture,Oe.uAo.value=this.tA.texture,Oe.uAmT.value=this.tQ.texture,this.sunLight=new Ts(16777215,1),this.scene.add(this.sunLight),this.scene.add(this.sunLight.target),this.sun(gn.x,gn.y,gn.z),this.texts=[],this.textS=new Jn,this.lv=0}sun(e,t,a){gn.set(e,t,a).normalize(),kf(),this.sunLight.position.copy(gn).multiplyScalar(1e3)}async env(e){let t=await createImageBitmap(await(await fetch(e)).blob(),{imageOrientation:"flipY",colorSpaceConversion:"none",premultiplyAlpha:"none"}),a=new Ut(t);a.minFilter=a.magFilter=At,a.generateMipmaps=!1,a.colorSpace=Kt,a.needsUpdate=!0;let n=new Jt(t.width,t.height,{depthBuffer:!1,type:ha,minFilter:ga,magFilter:At,generateMipmaps:!0,wrapS:Va}),s=new Ft({glslVersion:za,vertexShader:Sf,fragmentShader:bx,uniforms:{tM:{value:a},uT:{value:new se(1/t.width,1/t.height)},uG:{value:new O(...sc.g)}},depthTest:!1,depthWrite:!1});this.pass(s,n),this.r.setRenderTarget(null),a.dispose(),s.dispose(),t.close(),n.texture.mapping=$n,Oe.uEnvT.value=n.texture;let r=new ji(this.r),c=r.fromEquirectangular(n.texture).texture;return this.scene.environment=c,c}resize(e,t,a){this.w=e,this.h=t,this.dpr=a,this.r.setPixelRatio(a),this.r.setSize(e,t,!1);let n=Math.round(e*a),s=Math.round(t*a);Oe.uRes.value.set(n,s),Oe.uDpr.value=a,this.D=t*2.3,Oe.uD.value=this.D;let r=this.sd=Math.min(1,a),c=[Math.round(e*r),Math.round(t*r)],o=this.shF=[Math.round(e*Math.min(1.25,a)),Math.round(t*Math.min(1.25,a))],h=[Math.ceil(e/8),Math.ceil(t/8)],d=[Math.ceil(e/4),Math.ceil(t/4)];this.tMask.setSize(...c),this.tSh.setSize(...c),this.tA.setSize(...h),this.tB.setSize(...h),this.tQ.setSize(...d),this.tP.setSize(...d),this.cw=n,this.ch=s,this.fit(),this.tAcc&&(this.tFull.setSize(n,s),this.tAcc.setSize(n,s),this.tHold.setSize(n,s),this.tShA.setSize(...o)),this.nAcc=0,this.skM=0,this.dirty=!0}fit(){let e=[.92,.78,.66][this.lv||0];this.tObj.setSize(Math.round(this.cw*e),Math.round(this.ch*e))}cast(e){e.traverse(t=>{t.isMesh&&this.casters.add(t)})}uncast(e){e.traverse(t=>this.casters.delete(t))}pass(e,t){this.fs.material=e,this.r.setRenderTarget(t),this.r.render(this.fsS,this.fsC)}prof(e){let t=this.P;if(!t)return;let a=this.r.getContext();if(t.cur&&(a.endQuery(t.x.TIME_ELAPSED_EXT),t.cur=null),e){let n=a.createQuery();a.beginQuery(t.x.TIME_ELAPSED_EXT,n),t.cur=n,t.w.push([e,n])}else t.w=t.w.filter(([n,s])=>a.getQueryParameter(s,a.QUERY_RESULT_AVAILABLE)?((t.r[n]=t.r[n]||[]).push(a.getQueryParameter(s,a.QUERY_RESULT)/1e6),a.deleteQuery(s),!1):!0)}async prep(e){let t=[];e.traverse(n=>{n.isMesh&&t.push(n)});let a=[];for(let n of[0,1,2]){let s=t.map(c=>c.material);t.forEach(c=>{n&&(c.material=this.casters.has(c)?c.userData[n>1?"maskMat":"depthMat"]||this[(c.isInstancedMesh?"i":"")+(n>1?"maskMat":"depthMat")]:c.material)});let r=e.visible;e.visible=!0,a.push(this.r.compileAsync(e,this.cam,this.scene)),t.forEach((c,o)=>{c.material=s[o]}),e.visible=r}return Promise.all(a).catch(()=>0)}prepPage(){for(let t of[this.tSun,this.tSky,this.tObj,this.tMask,this.tSh,this.tA,this.tB,this.tQ,this.tP])this.r.setRenderTarget(t),this.r.clear();this.r.setRenderTarget(null);let e=[this.mWall,this.mBlur,this.mBox,this.mGaus,this.mAmb,this.mComp,this.mAccW,this.mAcc,this.mCopy].map(t=>(this.fs.material=t,this.r.compileAsync(this.fsS,this.fsC)));return this.textS.children.length&&e.push(this.r.compileAsync(this.textS,this.fsC)),Promise.all(e).catch(()=>0)}async warm(e,t,a){let n=this.r,s=[],r=new Set,c=this.tW=this.tW||[{samples:4,depthBuffer:!0,resolveDepthBuffer:!1},{samples:4,format:la,resolveDepthBuffer:!1},{depthBuffer:!0}].map(f=>{let l=this.rt(f);return l.setSize(8,8),l}),[o,h,d]=c;e.traverse(f=>{if(f.isMesh){s.push(f);for(let l in f.material){let y=f.material[l];y&&y.isTexture&&r.add(y)}for(let l of f.material.userData.tx||[])r.add(l)}});let b=window.__lg,m=()=>performance.now(),u=(f,l)=>b&&b.push([f,Math.round(performance.now()-l)]);if(!a)for(let f of r){let l=m();n.initTexture(f),u("tex "+(f.image?.width||0),l),await t()}let p=(f,l,y,_,x)=>{let M=f.material,w=f.geometry,v=f.frustumCulled,S=[];for(let N=f.parent;N&&N!==e;N=N.parent)S.push([N,N.visible]),N.visible=!0;f.frustumCulled=!1;let E=s.map(N=>N.visible),R=e.visible,I=this.scene.children.filter(N=>N!==e&&N.visible&&!N.isLight);for(let N of I)N.visible=!1;e.visible=!0;for(let N of s)N.visible=N===f;f.material=l||M,y&&(f.geometry=y),n.setRenderTarget(x),n.render(this.scene,_),f.material=M,f.geometry=w,f.frustumCulled=v;for(let[N,C]of S)N.visible=C;s.forEach((N,C)=>{N.visible=E[C]}),e.visible=R;for(let N of I)N.visible=!0;n.setRenderTarget(null)};if(a){for(let f of s)p(f,null,null,this.cam,d),await t();return}let g=f=>{let l=f.userData,y=f.isInstancedMesh?"i":"";return this.casters.has(f)?[l.depthMat||this[y+"depthMat"],l.maskMat||this[y+"maskMat"]]:[]};{let f=m();await this.prep(e),u("compile",f),await t()}for(let f of s){let l=m();p(f,null,null,this.cam,o),u("mesh "+(f.parent.name||"")+" "+(f.material.userData.key||""),l),await t();let[y,_]=g(f);y&&(l=m(),p(f,y,f.userData.lod,this.sunCam,this.tSun),p(f,_,f.userData.lod,this.cam,h),u("shade "+(f.parent.name||"")+" "+(f.material.userData.key||""),l),await t())}}async warmText(e){for(let t of this.textS.children.slice()){let a=t.material.uniforms.uMask.value;t.parent&&this.r.initTexture(a),await e()}}pace(e,t){let a=this.pc=this.pc||{b:1e9,e:0,n:0,q:[],wait:0};if(e>60||e<3){a.n=0;return}if(!t){a.n=0,a.q.push(e),a.q.length>21&&(a.q.sort((s,r)=>s-r),a.b=Math.min(a.b*1.02,Math.max(4,a.q[8])),a.q=[]);return}if(a.e=a.n++?a.e+(e-a.e)*.07:e,a.wait--,a.n<24||a.wait>0)return;let n=a.b<1e8?a.b:16.7;a.e>Math.max(n*1.32,10)&&this.lv<2?(this.lv++,this.fit(),a.wait=30):a.e<n*1.07&&this.lv>0&&(this.lv--,this.fit(),a.wait=a.drop&&performance.now()-a.drop<9e3?1800:420,a.drop=performance.now())}eye(e,t=0,a=0){let n=this.cam,s=60,r=s/this.D,c=this.w/2,o=this.h/2,h=t*this.w/this.cw,d=a*this.h/this.ch,b=(-c-this.ex+h)*r,m=(o-this.ey+d)*r;n.position.set(this.ex,-(e+o)+this.ey,this.D),n.projectionMatrix.makePerspective(b,b+this.w*r,m,m-this.h*r,s,this.D+60),n.projectionMatrixInverse.copy(n.projectionMatrix).invert(),n.updateMatrixWorld(),Oe.uEye.value.set(this.ex,this.ey)}still(e){let t=this.r,a=this.nAcc;if(a>=rc)return!1;let n=this.cw,s=this.ch;if(this.tAcc||(this.tAcc=this.rt(this.hf),this.tAcc.setSize(n,s),this.tHold=this.rt({}),this.tHold.setSize(n,s),this.tFull=this.rt({depthBuffer:!0}),this.tFull.setSize(n,s),this.tShA=this.rt(this.hf),this.tShA.setSize(...this.shF)),!a){let d=this.mCopy.uniforms;d.tM.value=this.tObj.texture,d.uT.value.set(1/n,1/s),this.pass(this.mCopy,this.tHold),Oe.uShA.value=this.tShA.texture}let r=(d,b)=>{let m=1,u=0;for(;d>0;)m/=b,u+=m*(d%b),d=Math.floor(d/b);return u},c=a*2.39996,o=Math.sqrt((a*19%rc+.5)/rc)*.021;this.sunJ=[Math.cos(c)*o,Math.sin(c)*o],this.things(e,!1,r(a+1,2)-.5,r(a+1,3)-.5),this.sunJ=null;let h=(d,b,m,u,p)=>{let g=d.uniforms;b&&(g.tM.value=b),g.uT.value.set(1/m,1/u),d.blendAlpha=1/(a+1),d.blending=a?ia:pn,this.pass(d,p)};if(h(this.mAccW,null,this.tShA.width,this.tShA.height,this.tShA),h(this.mAcc,this.tFull.texture,n,s,this.tAcc),this.nAcc++,this.nAcc>5){let d=Mx(5,22,this.nAcc);Oe.uShW.value=d,this.paint(d)}return this.nAcc<rc}render(e){let t=e===this.v0&&this.tAcc;this.fd=t?this.nAcc>20?8:Math.max(0,(this.fd||0)-1):0,this.v0=e,this.nAcc=0,Oe.uShW.value=this.fd/9,this.things(e,!0),this.paint(-1,this.fd/9)}tile(e,t,a){let n=this.sunCam,s=this.tSky,r=(e&1)*ni,c=(e>>1)*ni,o=-(a+this.h/2);n.position.set(t[0]*1800,o+t[1]*1800,120+t[2]*1800),n.lookAt(0,o,120),n.updateMatrixWorld(),s.viewport.set(r,c,ni,ni),s.scissor.set(r,c,ni,ni),this.r.setRenderTarget(s),this.r.clear(),this.r.render(this.scene,n),Oe.uSkM.value[e].set(.25,0,0,.25+(e&1)*.5,0,.25,0,.25+(e>>1)*.5,0,0,.5,.5-4e-4,0,0,0,1).multiply(yx.multiplyMatrices(n.projectionMatrix,n.matrixWorldInverse)),Oe.uSkD.value[e].set(...t)}things(e,t,a,n){let s=this.r,r=this.cam;s.info.reset(),Oe.uV.value=e,this.eye(e,a,n),this.scene.updateMatrixWorld();let c=this.sunCam,o=Math.hypot(this.w,this.h)*.56,h=this.sunJ,d=xx.copy(gn);h&&d.addScaledVector(nl,h[0]).addScaledVector(Cf,h[1]).normalize(),c.left=-o,c.right=o,c.top=o,c.bottom=-o;let b=-(e+this.h/2);c.updateProjectionMatrix();let m=[];for(let _ of this.casters){let x=_,M=!0;for(;x;){if(!x.visible){M=!1;break}x=x.parent}M&&m.push(_)}let u=_=>{for(let x of m){let M=x.userData;M._m=x.material,M._g=x.geometry,M.lod&&(x.geometry=M.lod),x.material=M[_]||(x.isInstancedMesh?this["i"+_]:this[_])||x.material}},p=()=>{for(let _ of m)_.material=_.userData._m,_.geometry=_.userData._g},g=[],f=m.filter(_=>_.userData.ghost),l=_=>{for(let x of f)x.visible=_};if(this.scene.traverse(_=>{_.isMesh&&_.visible&&!this.casters.has(_)&&(g.push(_),_.visible=!1)}),this.prof("sky"),s.setClearColor(16777215,1),u("depthMat"),l(!1),t){let _=this.skM!==1||Math.abs(e-this.skV)>140,x=this.odd=((this.odd||0)+1)%4;for(let M of _?[0,1,2,3]:this.lv?[x]:x&1?[0,2]:[1,3])this.tile(M,sc.k[M],e);this.skM=1,this.skV=e,Oe.uSkP.value.set(.0052,4,2.6,0)}else{for(let _=0;_<4;_++)this.tile(_,sc.d[(this.nAcc*4+_)%256],e);this.skM=2,Oe.uSkP.value.set(0,1,2.2,0)}if(l(!0),this.prof("sun"),c.position.set(d.x*1800,b+d.y*1800,90+d.z*1800),c.lookAt(0,b,90),c.updateMatrixWorld(),Oe.uSM.value.multiplyMatrices(c.projectionMatrix,c.matrixWorldInverse),s.setRenderTarget(this.tSun),s.clear(),s.render(this.scene,c),p(),t){this.prof("mask"),s.setClearColor(0,0),u("maskMat"),s.setRenderTarget(this.tMask),s.clear(),s.render(this.scene,r),p(),l(!1),this.prof("gaus");let _=[1/this.tA.width,1/this.tA.height],x=this.mBox.uniforms,M=this.mGaus.uniforms;x.uT.value.set(..._),x.tM.value=this.tMask.texture,this.pass(this.mBox,this.tA),M.uT.value.set(..._);let w=(S,E,R,I)=>{M.tM.value=R.texture,M.uDir.value.set(S,E),this.pass(this.mGaus,I)};w(1,0,this.tA,this.tB),w(0,1,this.tB,this.tA),w(.9,.5,this.tA,this.tB),w(-.5,.9,this.tB,this.tA),this.mAmb.uniforms.uT.value.set(1/this.tQ.width,1/this.tQ.height),this.pass(this.mAmb,this.tQ),M.uT.value.set(1/this.tQ.width,1/this.tQ.height),w(1,0,this.tQ,this.tP),w(0,1,this.tP,this.tQ),this.prof("blur");let v=this.mBlur.uniforms;v.tM.value=this.tMask.texture,v.uT.value.set(1/this.tMask.width,1/this.tMask.height),this.pass(this.mBlur,this.tSh)}l(!1);for(let _ of g)_.visible=!0;this.prof("obj");let y=t?this.tObj:this.tFull;s.setClearColor(0,0),s.setRenderTarget(y),s.clear(),s.render(this.scene,r),l(!0),this.tri=s.info.render.triangles}paint(e,t=0){let a=this.r;this.prof("wall"),this.pass(this.mWall,null),this.prof("text"),a.setRenderTarget(null),this.textS.children.length&&a.render(this.textS,this.fsC),this.prof("comp");let n=e<0?this.tObj:this.tHold,s=this.cw,r=this.ch,c=this.mComp.uniforms;c.tM.value=n.texture,c.uW.value=e<0?t:e,c.uT2.value.set(1/s,1/r),c.uT.value.set(1/s,1/r),this.tAcc&&(c.tN.value=this.tAcc.texture),this.pass(this.mComp,null),this.prof(null)}textMat(e,t,a,n,s){return new Ft({glslVersion:za,vertexShader:hx,fragmentShader:lx,uniforms:{...Oe,uMask:{value:e},uInk:{value:da(t)},uInk2:{value:da(a||t)},uAl:{value:1},uLit:{value:s||0},uBox:{value:n}},depthTest:!1,depthWrite:!1,transparent:!0,blending:ia,blendSrc:Bt,blendDst:zi,toneMapped:!1})}},_x=`out vec3 vWP; flat out int vK; flat out vec3 vPc;
uniform vec4 uPc[${Dn}]; uniform vec2 uRes; uniform float uDpr;
`,wx=`{ vec4 wp4=vec4(transformed,1.);
#ifdef USE_INSTANCING
 wp4=instanceMatrix*wp4;
#endif
 vWP=(modelMatrix*wp4).xyz; vK=0; for(int i=1;i<${Dn};i++) if(-vWP.y>=uPc[i].w) vK=i; vPc=uPc[vK].rgb; }`,Sx=Vi+`in vec3 vWP; flat in int vK; flat in vec3 vPc; uniform mat4 uSM; uniform highp sampler2DShadow uSMap; uniform float uSTx; uniform float uEnvK; uniform float uFlr; uniform vec3 uEnvG; uniform highp sampler2DShadow uSky; uniform mat4 uSkM[4]; uniform vec4 uSkD[4]; uniform vec4 uSkP;
const vec2 PK[4]=vec2[4](vec2(0.),vec2(.86,.30),vec2(-.69,.60),vec2(-.17,-.90));
const vec2 PT[6]=vec2[6](vec2(.0,.42),vec2(-.72,-.18),vec2(.70,-.30),vec2(-.42,.80),vec2(.62,.66),vec2(-.10,-.92));
float sunSee(vec3 w,vec3 n){ vec3 q=w+n*1.6; vec3 c=(uSM*vec4(q,1.)).xyz*.5+.5; float v=0.; for(int i=0;i<STAP;i++) v+=texture(uSMap,vec3(c.xy+PT[i]*2.2*uSTx,c.z-.00045)); v/=float(STAP); if(v<.004) return 0.; vec2 h=w.xy-uSun.xy/uSun.z*w.z; return v*min(gob(vec2(h.x+uRes.x/uDpr*.5,-h.y),1.,vK),1.3); }
// what part of the window and room light reaches this point past everything else that hangs here
float skySee(vec3 w,vec3 n){ float s=.14,t=.14; int N=min(int(uSkP.y),KTAP); for(int j=0;j<4;j++){ float c=dot(n,uSkD[j].xyz)*uSkD[j].w; if(c<.02) continue; vec3 q=(uSkM[j]*vec4(w+n*uSkP.z+uSkD[j].xyz*1.2,1.)).xyz; float v=0.; for(int i=0;i<N;i++) v+=texture(uSky,vec3(q.xy+PK[i]*uSkP.x,q.z)); s+=c*v/float(N); t+=c; } return s/t; }
vec3 wallGlow(){ return vPc*(uSunC*.60+uAmb*.86); }
`,Ax=Qe.lights_fragment_begin.replace("getDirectionalLightInfo( directionalLight, directLight );","getDirectionalLightInfo( directionalLight, directLight ); { vec3 nW=inverseTransformDirection(geometryNormal,viewMatrix); directLight.color=uSunC/uSun.z*3.14159*sunSee(vWP,nW)*.98; }"),Ex=Qe.lights_fragment_maps+`
{ vec3 nW=inverseTransformDirection(geometryNormal,viewMatrix); float so=skySee(vWP,nW); float k=smoothstep(.45,-.9,nW.z); vec3 wg=wallGlow(); vec3 A=clamp(material.diffuseColor,0.,1.), mb=max(vec3(so),((so*(2.0404*A-.3324)+(-4.7951*A+.6417))*so+(2.7552*A+.6903))*so); irradiance=mix(irradiance*uEnvK*uEnvG*mb,wg*3.14159*.86*mix(1.,so,.45),k); float hF=vWP.y-uFlr, nF=hF>-2.?exp(-max(hF,0.)/(150.*uS)):0.; const vec3 oak=vec3(.40,.262,.150); irradiance=mix(irradiance,oak*2.6*so,nF*smoothstep(.15,-.85,nW.y)*.92);
  vec3 rW=inverseTransformDirection(reflect(-geometryViewDir,geometryNormal),viewMatrix); float f=smoothstep(.04,-.10,rW.z), fF=nF*smoothstep(.02,-.22,rW.y); vec3 wr=mix(wg,oak*.82,fF); float sp=clamp(pow(clamp(dot(geometryNormal,geometryViewDir),0.,1.)+so,exp2(-16.*material.roughness-1.))-1.+so,0.,1.); sp=mix(1.,sp,.8); vec3 eg=uEnvK*uEnvG*sp; { float lu=max(dot(radiance,vec3(.3,.6,.1)),1e-3); radiance*=pow(min(lu/.52,1.6),.55*(1.-material.roughness*.8)); }
#ifdef USE_CLEARCOAT
 { float lu=max(dot(clearcoatRadiance,vec3(.3,.6,.1)),1e-3); clearcoatRadiance*=pow(min(lu/.52,1.6),.5); }
#endif
 radiance=mix(mix(radiance*eg*mix(1.,1.45,metalnessFactor),oak*.82,fF),wr,f*(1.-.35*material.roughness));
#ifdef USE_CLEARCOAT
  clearcoatRadiance=mix(mix(clearcoatRadiance*eg,oak*.82,fF),wr,f);
#endif
}`;function Mt(i,e={}){return i.toneMapped=!1,i.userData.key=e.key,i.userData.tx=Object.values(e.uniforms||{}).map(t=>t.value).filter(t=>t&&t.isTexture),i.userData.envK=i.userData.envK||{value:e.env??1},i.onBeforeCompile=t=>{for(let a of["uV","uRes","uDpr","uD","uSun","uSunC","uAmb","uPc","uPg","uPl","uSM","uSMap","uSTx","uOpen","uS","uFlr","uSlope","uEye","uPour","uRoll","uTurn","uEnvG","uSky","uSkM","uSkD","uSkP"])t.uniforms[a]=Oe[a];t.uniforms.uEnvK=i.userData.envK,e.uniforms&&Object.assign(t.uniforms,e.uniforms),t.vertexShader=_x+(e.vh||"")+`
`+t.vertexShader.replace("#include <begin_vertex>",`#include <begin_vertex>
`+(e.vb||"")).replace("#include <beginnormal_vertex>",`#include <beginnormal_vertex>
`+(e.vn||"")).replace("#include <project_vertex>",`#include <project_vertex>
`+wx),t.fragmentShader=(e.lite?`#define STAP 2
#define KTAP 2
`:`#define STAP 6
#define KTAP 4
`)+Sx+(e.fh||"")+`
`+t.fragmentShader.replace("#include <lights_fragment_begin>",Ax).replace("#include <lights_fragment_maps>",Ex).replace("#include <opaque_fragment>",(e.fo||"")+`
#include <opaque_fragment>
 gl_FragColor.rgb=toOut(gl_FragColor.rgb);`).replace("#include <map_fragment>",`#include <map_fragment>
`+(e.fc||"")).replace("#include <roughnessmap_fragment>",`#include <roughnessmap_fragment>
`+(e.fr||"")).replace("#include <metalnessmap_fragment>",`#include <metalnessmap_fragment>
`+(e.fm||"")).replace("#include <normal_fragment_maps>",`#include <normal_fragment_maps>
`+(e.fn||"")),t.fragmentShader=t.fragmentShader.replace("#include <tonemapping_fragment>","").replace("#include <colorspace_fragment>","")},i.customProgramCacheKey=()=>(e.key||"dm")+(e.vb?1:0)+(e.fc?1:0)+(e.fr?1:0)+(e.fo?1:0)+(e.fn?1:0)+(e.lite?"l":""),i}function Ln(i={}){let e=`
#include <begin_vertex>
${i.vb||""}
 vec4 w=vec4(transformed,1.);
#ifdef USE_INSTANCING
 w=instanceMatrix*w;
#endif
 w=modelMatrix*w;`,t=Dt,a={uSun:Oe.uSun,...i.uniforms||{}},n=new Ft({uniforms:a,side:t,vertexShader:(i.vh||"")+`
void main(){ vec3 objectNormal=normal; ${i.vn||""} ${e} gl_Position=projectionMatrix*viewMatrix*w; }`,fragmentShader:"void main(){ gl_FragColor=vec4(1.); }"}),s=new Ft({uniforms:a,side:t,depthTest:!1,depthWrite:!1,transparent:!0,blending:ia,blendEquation:lo,blendSrc:Bt,blendDst:Bt,vertexShader:(i.vh||"")+`
uniform vec3 uSun; varying float vZ; void main(){ vec3 objectNormal=normal; ${i.vn||""} ${e} vZ=w.z; w.xy-=uSun.xy/uSun.z*w.z; w.z=0.; gl_Position=projectionMatrix*viewMatrix*w; }`,fragmentShader:"varying float vZ; void main(){ gl_FragColor=vec4(1.,clamp(vZ/640.,0.,1.),0.,1.); }"});return{depthMat:n,maskMat:s}}var cc=class{constructor(){this.y=this.t=window.scrollY,this.v=0,this.last=this.y,this.own=!1,this.lim(),this.locked=!1;let e=matchMedia("(pointer:coarse)");this.soft=!e.matches,addEventListener("wheel",t=>{if(!this.soft||t.ctrlKey||t.metaKey||t.defaultPrevented)return;let a=t.deltaY;t.deltaMode===1?a*=32:t.deltaMode===2&&(a*=innerHeight),!(Math.abs(t.deltaX)>Math.abs(t.deltaY))&&(t.preventDefault(),this.max||this.lim(),this.t=Math.max(0,Math.min(this.max,this.t+a)),this.own=!0,this.wake&&this.wake())},{passive:!1}),addEventListener("scroll",()=>{Math.abs(window.scrollY-this.y)>1.5&&(this.y=this.t=window.scrollY,this.own=!1),this.wake&&this.wake()},{passive:!0})}lim(){return this.max=document.documentElement.scrollHeight-innerHeight}to(e,t){this.lim(),this.t=Math.max(0,Math.min(this.max,e)),this.own=!0,t&&(this.y=this.t,window.scrollTo(0,this.y)),this.wake&&this.wake()}step(e){this.lim();let t=this.y;if(this.own){let n=1-Math.exp(-e*15);this.y+=(this.t-this.y)*n,Math.abs(this.t-this.y)<.25&&(this.y=this.t,this.own=!1),window.scrollTo(0,this.y)}else this.y=window.scrollY;let a=(this.y-t)/Math.max(e,.001);return this.v+=(a-this.v)*(1-Math.exp(-e*14)),Math.abs(this.v)<.5&&(this.v=0),Math.abs(this.y-t)>.01||this.own||this.v!==0}};var hc=class{constructor(e){this.st=e,this.items=[]}clear(){for(let e of this.items)this.st.textS.remove(e.mesh),e.mesh.material.uniforms.uMask.value.dispose(),e.mesh.material.dispose(),e.mesh.geometry.dispose();this.items=[]}build(e){this.clear();let t=this.st.dpr,a=document.createElement("canvas"),n=a.getContext("2d",{willReadFrequently:!1});for(let s of document.querySelectorAll("[data-paint]")){let r=s.closest(".stick")||s.closest("section"),c=r.getBoundingClientRect(),o=e(r),h=s.dataset.ink||getComputedStyle(s).getPropertyValue("--ink").trim()||"#00303C",d=s.dataset.ink2||"#FF6B1A";for(let b of s.querySelectorAll(".l")){let m=document.createElement("i");m.style.cssText="display:inline-block;width:0;height:0",b.appendChild(m);let u=m.getBoundingClientRect().bottom;m.remove();let p=b.getBoundingClientRect(),g=parseFloat(getComputedStyle(b).fontSize),f=Math.ceil(g*.3),l=Math.ceil(p.width+f*2),y=Math.ceil(g*1.7),_=Math.floor(p.left-f),x=Math.floor(u-g*1.2),M=document.createElement("canvas");M.width=Math.round(l*t),M.height=Math.round(y*t);let w=M.getContext("2d",{willReadFrequently:!0});w.scale(M.width/l,M.height/y),w.fillStyle="#000",w.fillRect(0,0,l,y),w.globalCompositeOperation="lighter",w.textBaseline="alphabetic";let v=N=>{if(N.nodeType===3){let C=N.textContent;if(!C.trim())return;let L=document.createRange();L.selectNodeContents(N);let F=L.getClientRects();if(!F.length)return;let U=getComputedStyle(N.parentNode);w.font=`${U.fontStyle} ${U.fontWeight} ${U.fontSize} ${U.fontFamily}`,w.letterSpacing=U.letterSpacing==="normal"?"0px":U.letterSpacing,w.fontKerning="normal",w.fillStyle=N.parentNode.closest(".o")?"#ff0":"#f00",w.fillText(C.replace(/\s+$/,""),F[0].left-_,u-x)}else N.childNodes.forEach(v)};b.childNodes.forEach(v);let S=new fn(M);S.colorSpace=Kt,S.minFilter=At,S.magFilter=At,S.generateMipmaps=!1;let E=x-c.top+o,R=this.st.textMat(S,h,d,new at(_,E,l,y),s.dataset.lit?1:s.dataset.roll?-1:s.dataset.turn?-2:0),I=new lt(new Aa(1,1),R);I.frustumCulled=!1,this.st.textS.add(I),this.items.push({mesh:I,y0:E,y1:E+y,el:s})}}}cull(e,t){for(let a of this.items)a.mesh.visible=a.y1>e-20&&a.y0<e+t+20}};var r1=(function(){var i="b9H79Tebbbe9ok9Geueu9Geub9Gbb9Gruuuuuuueu9Gvuuuuueu9Gduueu9Gluuuueu9Gvuuuuub9Gouuuuuub9Gluuuub9GiuuueuiE8AdilveoveovrrwrrrDDoDrbqqbelve9Weiiviebeoweuecj:Gdkr:PlCo9TW9T9VV95dbH9F9F939H79T9F9J9H229F9Jt9VV7bb8F9TW79O9V9Wt9FW9U9J9V9KW9wWVtW949c919M9MWV9mW4W2be8A9TW79O9V9Wt9FW9U9J9V9KW9wWVtW949c919M9MWVbd8F9TW79O9V9Wt9FW9U9J9V9KW9wWVtW949c919M9MWV9c9V919U9KbiE9TW79O9V9Wt9FW9U9J9V9KW9wWVtW949wWV79P9V9UblY9TW79O9V9Wt9FW9U9J9V9KW69U9KW949c919M9MWVbv8E9TW79O9V9Wt9FW9U9J9V9KW69U9KW949c919M9MWV9c9V919U9Kbo8A9TW79O9V9Wt9FW9U9J9V9KW69U9KW949wWV79P9V9UbrE9TW79O9V9Wt9FW9U9J9V9KW69U9KW949tWG91W9U9JWbwa9TW79O9V9Wt9FW9U9J9V9KW69U9KW949tWG91W9U9JW9c9V919U9KbDL9TW79O9V9Wt9FW9U9J9V9KWS9P2tWV9p9JtbqK9TW79O9V9Wt9FW9U9J9V9KWS9P2tWV9r919HtbkL9TW79O9V9Wt9FW9U9J9V9KWS9P2tWVT949WbxY9TW79O9V9Wt9FW9U9J9V9KWS9P2tWVJ9V29VVbmE9TW79O9V9Wt9F9V9Wt9P9T9P96W9wWVtW94J9H9J9OWbza9TW79O9V9Wt9F9V9Wt9P9T9P96W9wWVtW94J9H9J9OW9ttV9P9WbHa9TW79O9V9Wt9F9V9Wt9P9T9P96W9wWVtW94SWt9J9O9sW9T9H9WbOK9TW79O9V9Wt9F79W9Ht9P9H29t9VVt9sW9T9H9WbAl79IV9RbXDwebcekdKYq:Nf8Adbk;wadhud9:8Jjjjjbc;qw9Rgr8KjjjjbcbhwdnaeTmbabcbyd;i:I:cjbaoaocb9iEgDc:GeV86bbarc;adfcbcjdz:xjjjb8AdnaiTmbarc;adfadalz:wjjjb8Akarc;abfalfcbcbcjdal9RalcFe0Ez:xjjjb8Aarc;abfarc;adfalz:wjjjb8Aar9cb83iUar9cb83i8War9cb83iyar9cb83iaar9cb83iKar9cb83izar9cb83iwar9cb83ibcj;abal9Uc;WFbGcjdalca0Ehqdnaicd6mbavcd9imbaDTmbadcefhkaqci2gxal2hmarc;alfclfhParc;qlfceVhsarc;qofclVhzcbhHincdhOcbhAdnavci6mbar9cb83i;Ooar9cb83i;Goar9cb83i;yoar9cb83i;qoadaHfgoybbhCcbhXincbhwcbhQdninaoalfhLaoybbgKaC7aQVhQawcP0meaLhoaKhCawcefgwaXfai6mbkkcbhCarc;qofhwincwhYcwh8AdnaQaC93gocFeGgEcs0mbclh8AaEci0mbcdcbaEEh8Akdnaocw4cFeGgEcs0mbclhYaEci0mbcdcbaEEhYkaYa8AfhEawydbh3cwhYcwh8Adnaocz4cFeGg5cs0mbclh8Aa5ci0mbcdcba5Eh8AkaEa3fhEdnaocFFFFb0mbclhYaocFFF8F0mbcbcdaocjjjw6EhYkawaEa8AfaYfBdbawclfhwaCcefgCcw9hmbkaLhoaKhCaXczfgXai6mbkcbhocehwazhQinawaoaQydbarc;qofaocdtfydb6EhoaQclfhQawcefgwcw9hmbkaoclthAcihOkcbhEarc;qlfcbcjdz:xjjjb8AarcbBd;ilar9cb83i;aladh8Eaqh8Fakh3inarc;qlfadaEaEcb9h9Ral2falz:wjjjb8Aaia8Faia8F6EhadnaqaiaE9RaEaqfai6EgKcsfc9WGgoaK9nmbarc;qofaKfcbaoaK9Rz:xjjjb8AkadaEal2fhhcbhginagaAVcl4hXarc;alfagcdtfh8JaHh8Kcbh8Lina8LaHfhwdndndndndndndnagPlbedibkaKTmvahawfhoarc;qlfawfRbbhQarc;qofhwaahCinawaoRbbgYaQ9RgQcetaQcKtc8F91786bbawcefhwaoalfhoaYhQaEaCcufgC9hmbxvkkaKTmla8Kc9:Ghoa8LcitcwGh8Aarc;qlfawceVfRbbcwtarc;qlfawc9:GfRbbVhQarc;qofhwaahCinawa3aofRbbcwta8EaofRbbVgYaQ9RgQcetaQcztc8F917cFFiGa8A486bbaoalfhoawcefhwaYhQaEaCcufgC9hmbxlkkasa8Kc98GgQfhoa3aQfhYarc;qlfawc98GgQfRbbhCcwhwinaoRbbawtaCVhCaocefhoawcwfgwca9hmbxdkkaKTmdxekaKTmea8Lcith5ahaQfh8AcbhLina8ARbbhQcwhoaYhwinawRbbaotaQVhQawcefhwaocwfgoca9hmbkarc;qofaLfaQaC7aX93a5486bbaYalfhYa8Aalfh8AaQhCaLcefgLaK9hmbkka8Jydbh8AcbhLarc;qofhoincdhQcbhwinaQaoawfRbbcb9hfhQawcefgwcz9hmbkclhCcbhwinaCaoawfRbbcd0fhCawcefgwcz9hmbkcwhYcbhwinaYaoawfRbbcP0fhYawcefgwcz9hmbkaQaCaQaC6EgwaYawaY6Egwczawcz6Ea8Afh8AaoczfhoaLczfgLaK6mbka8Ja8ABdbka8Kcefh8Ka8Lcefg8Lcl9hmbkagcefggaO9hmbka8Eamfh8Ea8Faxfh8Fa3amfh3aEaxfgEai6mbkcbhocehwaPhQinawaoaQydbarc;alfaocdtfydb6EhoaQclfhQaOawcefgw9hmbkaraHcd4faAcdVaoaocdSE86bbaHclfgHal6mbkkabaefhgabcefhoalcd4g8McbaDEhkadcefh8Narc;abfceVhecbhmdndninaiam9nmearc;qofcbcjdz:xjjjb8Aagao9Rak6mdadamal2gwfhxcbhHa8Nawfhzaocbakz:xjjjbg8Fakfh3aqaiam9Ramaqfai6Egscsfgocl4cifcd4hOaoc9WGg8JThPindndndndndndndndndndnaDTmbaraHcd4fRbbgQciGPlbedlbkasTmdaxaHfhoarc;abfaHfRbbhQarc;qofhwashCinawaoRbbgYaQ9RgQcetaQcKtc8F91786bbawcefhwaoalfhoaYhQaCcufgCmbxikkasTmiaHcitcwGh8Aarc;abfaHceVfRbbcwtarc;abfaHc9:GgofRbbVhQaxaofhoarc;qofhwashCinawao8VbbgYaQ9RgQcetaQcztc8F917cFFiGa8A486bbawcefhwaoalfhoaYhQaCcufgCmbxikkaeaHc98Gg8Afhoaza8AfhYarc;abfa8AfRbbhCcwhwinaoRbbawtaCVhCaocefhoawcwfgwca9hmbkasTmdaQcl4hKaHcitcKGhEaxa8Afh8AcbhLina8ARbbhQcwhoaYhwinawRbbaotaQVhQawcefhwaocwfgoca9hmbkarc;qofaLfaQaC7aK93aE486bbaYalfhYa8Aalfh8AaQhCaLcefgLas9hmbkkaDmbcbhoxlka8JTmbcbhodninarc;qofaofgwcwf8Pibaw8Pib:e9qTmeaoczfgoa8J9pmdxbkkdnavmbcehoxikcbh8AaOhLaOhKinarc;qofa8Afgocwf8Pibhyao8Pibh8PcdhQcbhwinaQaoawfRbbcb9hfhQawcefgwcz9hmbkclhCcbhwinaCaoawfRbbcd0fhCawcefgwcz9hmbkcwhYcbhwinaYaoawfRbbcP0fhYawcefgwcz9hmbkaQaCaQaC6EgoaYaoaY6Egoczaocz6EaKfhKaocucbaya8P:e9cb9sEgwaoaw6EaLfhLa8Aczfg8Aa8J9pmdxbkka8FaHcd4fgoaoRbbcdaHcetcoGtV86bbxikdnaLas6mbaKas6mba8FaHcd4fgoaoRbbciaHcetcoGtV86bbaga39Ras6mra3arc;qofasz:wjjjbasfh3xikaLaK9phoka8FaHcd4fgwawRbbaoaHcetcoGtV86bbkaga39RaO6mla3cbaOz:xjjjbgaaOfhKdndna8JmbaPhoxekdnagaK9RcK9pmbaPhoxekaocdtc:q:G:cjbfcj:G:cjbaDEg3ydxghcetc;:FFFeGhAcuhEcuahtcu7cFeGh8Ecbh8Karc;qofhQinarc;qofa8KfhXczh8AdndndnahPDbeeeeeeedekcucbaXcwf8PibaX8Pib:e9cb9sEh8AxekcbhoaAh8Aina8Aa8EaQaofRbb9nfh8Aaocefgocz9hmbkkcih5cbhYinczhwdndndna3aYcdtfydbgLPDbeeeeeeedekcucbaXcwf8PibaX8Pib:e9cb9sEhwxekaLcetc;:FFFeGhwcuaLtcu7cFeGhCcbhoinawaCaQaofRbb9nfhwaocefgocz9hmbkkdndnawa8A6mbaLaE9hmeawa8A9hmea3a5cdtfydbcwSmekaYh5awh8AkaYcefgYci9hmbkaaa8Kco4fgoaoRbba5a8Kci4coGtV86bbdndndna3a5cdtfydbgEPDdbbbbbbbebkdncwaE9Tg5TmbcuaEtcu7hwdndnaEceSmbcbh8LaQhXinaXhoa5hYcbhCinaoRbbg8AawcFeGgLa8AaL6EaCaEtVhCaocefhoaYcufgYmbkaKaC86bbaXa5fhXaKcefhKa8La5fg8Lcz6mbxdkkcbh8LaQhXinaXhoa5hYcbhCinaoRbbg8AawcFeGgLa8AaL6EaCcetVhCaocefhoaYcufgYmbkaKaC:T9cFe:d9c:c:qj:bw9:9c:q;c1:I1e:d9c:b:c:e1z9:9ca188bbaXa5fhXaKcefhKa8La5fg8Lcz6mbkkcbhoinaKaQaofRbbgC86bbaKaCawcFeG9pfhKaocefgocz9hmbxikkdnaEceSmbinaKcb86bbaKcefhKxbkkinaKcb86bbaKcefhKxbkkaKaX8Pbw83bwaKaX8Pbb83bbaKczfhKka8Kczfg8Ka8J9pgomeaQczfhQagaK9RcK9pmbkkaoTmlaKh3aKTmlkaHcefgHal9hmbkarc;abfaxascufal2falz:wjjjb8Aasamfhma3hoa3mbkcbhwxdkdnagao9RakalfgwcKcaaDEgQawaQ0EgC9pmbcbhwxdkdnawaQ9pmbaocbaCaw9Rgwz:xjjjbawfhokaoarc;adfalz:wjjjbalfhodnaDTmbaoara8Mz:wjjjba8Mfhokaoab9Rhwxekcbhwkarc;qwf8Kjjjjbawk5babaeadaialcdcbyd;i:I:cjbz:bjjjbk9reduaecd4gdaefgicaaica0Ecj;abae9Uc;WFbGcjdaeca0Egicl4cifcd4aifae2adfabaifcufai9U2fcefkmbcbabBd;i:I:cjbk;HPeLu8Jjjjjbc;ae9Rgl8Kjjjjbcbhvdnaeaici9UgocHf6mbabcbyd;m:I:cjbgrc;GeV86bbalc;abfcFecjez:xjjjb8Aal9cu83iUal9cu83i8Wal9cu83iyal9cu83iaal9cu83iKal9cu83izal9cu83iwal9cu83ibabaefc9WfhwabcefgDaofhednaiTmbcmcsarcb9kgqEhkcbhxcbhmcbhPcbhscbhzindnaeaw9nmbcbhvxikazcufhvadaPcdtfgHydbhOaHcwfydbhAaHclfydbhCcbhXdndndninalc;abfavcsGcitfgoydlhQdndndnaoydbgoaO9hmbaQaCSmekdnaoaC9hmbaQaA9hmbaXcefhXxekaoaA9hmeaQaO9hmeaXcdfhXkaXc870mdascufhvaHaXcdtgAcxGgoyd:4:G:cjbcdtfydbhQaHaoyd:0:G:cjbcdtfydbhCaHaoyd:W:G:cjbcdtfydbhOcbhodnindnalavcsGcdtfydbaQ9hmbaohXxdkcuhXavcufhvaocefgocz9hmbkkaxaQaxSgvaXce9iaXak9oVgoGfhxdndndncbcsavEaXaoEgvcs9hmbarce9imbaQaQamaQcefamSgvEgmcefSmecmcsavEhvkaDavaAc;WeGV86bbavcs9hmeaQam9Rgvcetavc8F917hvinaecbcjeavcje6EavcFbGV86bbaecefheavcr4gvmbkaQhmxvkcPhvaDaAcPV86bbaQhmkavTmiavak9omicdhocehXazhAxlkavcufhvaXclfgXc;ab9hmbkkdnaHcecdcbaAaxSEaCaxSEcdtgvyd:W:G:cjbcdtfydbgOTaHavyd:0:G:cjbcdtfydbgCceSGaHavyd:4:G:cjbcdtfydbgQcdSGaxcb9hGaqGgLce9hmbal9cu83iUal9cu83i8Wal9cu83iyal9cu83iaal9cu83iKal9cu83izal9cu83iwal9cu83ibcbhxkcbhXascufgvhodnindnalaocsGcdtfydbaC9hmbaXhAxdkcuhAaocufhoaXcefgXcz9hmbkkcbhodnindnalavcsGcdtfydbaQ9hmbaohXxdkcuhXavcufhvaocefgocz9hmbkkaxaOaxSgKfhHdndnaAcm0mbaAcefhAxekcbcsaCaHSgvEhAaHavfhHkdndnaXcm0mbaXcefhXxekcbcsaQaHSgvEhXaHavfhHkc9:cuaKEhYcbhvaXaAcltVg8AcFeGhodndndninavc;q:G:cjbfRbbaoSmeavcefgvcz9hmbxdkkaLaOax9havcm0VVmbaDavc;WeV86bbxekaDaY86bbaea8A86bbaecefhekdnaKmbaOam9Rgvcetavc8F917hvinaecbcjeavcje6EavcFbGV86bbaecefheavcr4gvmbkaOhmkdnaAcs9hmbaCam9Rgvcetavc8F917hvinaecbcjeavcje6EavcFbGV86bbaecefheavcr4gvmbkaChmkdnaXcs9hmbaQam9Rgvcetavc8F917hvinaecbcjeavcje6EavcFbGV86bbaecefheavcr4gvmbkaQhmkalascdtfaOBdbascefcsGhvdndnaAPzbeeeeeeeeeeeeeebekalavcdtfaCBdbascdfcsGhvkdndnaXPzbeeeeeeeeeeeeeebekalavcdtfaQBdbavcefcsGhvkcihoalc;abfazcitfgXaOBdlaXaCBdbazcefcsGhAcdhXavhsaHhxxekcdhoalascdtfaQBdbcehXascefcsGhsazhAkalc;abfaAcitfgvaCBdlavaQBdbalc;abfazaXfcsGcitfgvaQBdlavaOBdbaDcefhDazaofcsGhzaPcifgPai6mbkkdnaeaw9nmbcbhvxekcbhvinaeavfavc;q:G:cjbfRbb86bbavcefgvcz9hmbkaeab9Ravfhvkalc;aef8KjjjjbavkZeeucbhddninadcefgdc8F0meaeceadt0mbkkadcrfcFeGcr9Uci2cdfabci9U2cHfkmbcbabBd;m:I:cjbk:zderu8Jjjjjbcz9Rhlcbhvdnaeaicvf6mbabcbRb;m:I:cjbc;qeV86bbal9cb83iwabcefhvabaefc98fhodnaiTmbcbhecbhrcbhwindnavao6mbcbskadawcdtfydbgDalcwfaraDae9Rgeaec8F91ge7ae9Rc507grcdtfgqydb9Rgec8E91c9:Gaecdt7arVheinavcbcjeaecje6EaecFbGV86bbavcefhvaecr4gembkaqaDBdbaDheawcefgwai9hmbkkdnavao9nmbcbskavcbBbbavab9RclfhvkavkBeeucbhddninadcefgdc8F0meaeceadt0mbkkabadcwfcFeGcr9U2cvfk:dvli99dui99ludnaeTmbcuadcetcuftcu7:Zhvdndncuaicuftcu7:ZgoJbbbZMgr:lJbbb9p9DTmbar:Ohwxekcjjjj94hwkcbhicbhDinalclfIdbgrJbbbbJbbjZalIdbgq:lar:lMalcwfIdbgk:lMgr:varJbbbb9BEgrNhxaqarNhralcxfIdbhqdndnakJbbbb9GTmbaxhkxekJbbjZar:l:tgkak:maxJbbbb9GEhkJbbjZax:l:tgxax:marJbbbb9GEhrkdndnaqJbbj:;aqJbbj:;9GEgxJbbjZaxJbbjZ9FEavNJbbbZJbbb:;aqJbbbb9GEMgq:lJbbb9p9DTmbaq:Ohmxekcjjjj94hmkdndnakJbbj:;akJbbj:;9GEgqJbbjZaqJbbjZ9FEaoNJbbbZJbbb:;akJbbbb9GEMgq:lJbbb9p9DTmbaq:OhPxekcjjjj94hPkdndnarJbbj:;arJbbj:;9GEgqJbbjZaqJbbjZ9FEaoNJbbbZJbbb:;arJbbbb9GEMgr:lJbbb9p9DTmbar:Ohsxekcjjjj94hskdndnadcl9hmbabaDfgzas86bbazcifam86bbazcdfaw86bbazcefaP86bbxekabaifgzas87ebazcofam87ebazclfaw87ebazcdfaP87ebkaicwfhiaDclfhDalczfhlaecufgembkkk;hlld99eud99eudnaeTmbdndncuaicuftcu7:ZgvJbbbZMgo:lJbbb9p9DTmbao:Ohixekcjjjj94hikaic;8FiGhrinabcofcicdalclfIdb:lalIdb:l9EgialcwfIdb:lalaicdtfIdb:l9EEgialcxfIdb:lalaicdtfIdb:l9EEgiarV87ebdndnJbbj:;JbbjZalaicdtfIdbJbbbb9DEgoalaicd7cdtfIdbJ;Zl:1ZNNgwJbbj:;awJbbj:;9GEgDJbbjZaDJbbjZ9FEavNJbbbZJbbb:;awJbbbb9GEMgw:lJbbb9p9DTmbaw:Ohqxekcjjjj94hqkabcdfaq87ebdndnalaicefciGcdtfIdbJ;Zl:1ZNaoNgwJbbj:;awJbbj:;9GEgDJbbjZaDJbbjZ9FEavNJbbbZJbbb:;awJbbbb9GEMgw:lJbbb9p9DTmbaw:Ohqxekcjjjj94hqkabaq87ebdndnaoalaicufciGcdtfIdbJ;Zl:1ZNNgoJbbj:;aoJbbj:;9GEgwJbbjZawJbbjZ9FEavNJbbbZJbbb:;aoJbbbb9GEMgo:lJbbb9p9DTmbao:Ohixekcjjjj94hikabclfai87ebabcwfhbalczfhlaecufgembkkk;uvdDue998Jjjjjbcjd9Rgo8Kjjjjbdndndnadcd4grTmbc:CucbavEhwaohdarhDinadawBdbadclfhdaDcufgDmbkavcd9hmbaeTmbarcdthqcbhkalhxinaohdaxhDarhwinadadydbgmaDydbcL4cFeGc:cufgPamaP9kEBdbaDclfhDadclfhdawcufgwmbkaxaqfhxakcefgkae9hmbxdkkaeTmekarcdthxavce9hhqcbhkindndndnaqmbarTmdc:CuhwalhdarhDinawadydbcL4cFeGc:cufgmawam9kEhwadclfhdaDcufgDmbxdkkdndndndnavPleddbdkarTmlaohdalhDarhwinadcbaDydbcL4cFeGgmc:cufgPaPam0EBdbadclfhdaDclfhDawcufgwmbxikkarTmicbhdarhDindnaladfIdbgsJbbbb9Bmbaoadfas:8cL4cFeGgwc8Aawc8A0Ec:cufBdbkadclfhdaDcufgDmbxdkkarTmdkc:CuhwkcbhdarhminawhDdnavceSmbaoadfydbhDkdndnaladfIdbgscjjj;8iaDai9RcefgPcLt9R::NJbbbZJbbb:;asJbbbb9GEMgs:lJbbb9p9DTmbas:OhDxekcjjjj94hDkabadfaDcFFFiaDcFFFi9iEcFFFrGaPcKtVBdbadclfhdamcufgmmbkkabaxfhbalaxfhlakcefgkae9hmbkkaocjdf8Kjjjjbk:Olveue99iue99iudnaeTmbceaicufthvcuaitcu7:Zhocbhradcl9hhwcbhDindndnalcwfIdbgqJbbbbaqJbbbb9GEgqJbbjZaqJbbjZ9FEaoNJbbbZMgq:lJbbb9p9DTmbaq:Ohixekcjjjj94hikdndnalIdbgqJbbbbaqJbbbb9GEgqJbbjZaqJbbjZ9FEaoNJbbbZMgq:lJbbb9p9DTmbaq:Ohdxekcjjjj94hdkadai9Rcd9TgkaifhidndnalclfIdbgqJbbbbaqJbbbb9GEgqJbbjZaqJbbjZ9FEaoNJbbbZMgq:lJbbb9p9DTmbaq:Ohdxekcjjjj94hdkadai9Rcd9ThddndnalcxfIdbgqJbbbbaqJbbbb9GEgqJbbjZaqJbbjZ9FEaoNJbbbZMgq:lJbbb9p9DTmbaq:Ohxxekcjjjj94hxkadaifhiaxce91avVhxdndnawmbabaDfgmai86bbamcifax86bbamcdfad86bbamcefak86bbxekabarfgmai87ebamcofax87ebamclfad87ebamcdfak87ebkarcwfhraDclfhDalczfhlaecufgembkkk;mqdQui998Jjjjjbc:qd9Rgv8Kjjjjbavc:Sefcbc;Kbz:xjjjb8AdnadTmbaiTmbdndnabaeSmbaehoxekavcuadcdtgradcFFFFi0Ecbyd;q:I:cjbHjjjjbbgoBd:SeavceBd:mdaoaearz:wjjjb8AkavcbBd:Oeav9cb83i:Geavc:Gefaoadaiavc:Sefz:pjjjbavyd:Gehwadci9UgDcbyd;q:I:cjbHjjjjbbheavc:Sefavyd:mdgqcdtfaeBdbavaqcefgrBd:mdaecbaDz:xjjjbhkavc:SefarcdtfcuaicdtaicFFFFi0Ecbyd;q:I:cjbHjjjjbbgxBdbavaqcdfgmBd:mdalc;ebfhPawheaxhrinaralIdbaPaeydbgscwascw6EcdtfIdbMUdbaeclfhearclfhraicufgimbkavc:SefamcdtfcuaDcdtadcFFFF970Ecbyd;q:I:cjbHjjjjbbgmBdbdnadci6mbaoheamhraDhiinaraxaeydbcdtfIdbaxaeclfydbcdtfIdbMaxaecwfydbcdtfIdbMUdbaecxfhearclfhraicufgimbkkaqcifhzalc;ebfhHavc;qbfhOavheavyd:KehAavyd:OehCcbhscbhrcbhXcehQinaehLaoarcx2fgKydbhPaKclfydbhdabaXcx2fgecwfaKcwfydbgYBdbaeclfadBdbaeaPBdbakarfce86bbaOaYBdwaOadBdlaOaPBdbamarcdtfcbBdbcih8AdnasTmbaLhiinaOa8AcdtfaiydbgeBdba8AaeaY9haeaP9haead9hGGfh8AaiclfhiascufgsmbkkaXcefhXcbhsinaCaAaKascdtfydbcdtgifydbcdtfgYheawaifgdydbgPhidnaPTmbdninaeydbarSmeaeclfheaicufgiTmdxbkkaeaYaPcdtfc98fydbBdbadadydbcufBdbkascefgsci9hmbkdndndna8ATmbcuhrJbbbbhEcbhdavyd:KehYavyd:OehKindnawaOadcdtfydbcdtgsfydbgeTmbaxasfgiIdbh3aialcuadadcs0EcdtfclfIdbaHaecwaecw6EcdtfIdbMg5Udba5a3:th5aecdthiaKaYasfydbcdtfheinamaeydbgscdtfgPa5aPIdbMg3Udba3aEaEa39DgPEhEasaraPEhraeclfheaic98fgimbkkadcefgda8A9hmbkarcu9hmekaQaD9pmeindnakaQfRbbmbaQhrxdkaDaQcefgQ9hmbxdkka8Acza8Acz6EhsaOheaLhOarcu9hmekkazTmbaqcdtavc:Seffcwfheinaeydbcbyd;u:I:cjbH:bjjjbbaec98fheazcufgzmbkkavc:qdf8Kjjjjbk:0leoucuaicdtgvaicFFFFi0Egocbyd;q:I:cjbHjjjjbbhralalyd9GgwcdtfarBdbalawcefBd9GabarBdbaocbyd;q:I:cjbHjjjjbbhralalyd9GgocdtfarBdbalaocefBd9GabarBdlcuadcdtadcFFFFi0Ecbyd;q:I:cjbHjjjjbbhralalyd9GgocdtfarBdbalaocefBd9GabarBdwabydbcbavz:xjjjb8AabydbhraehladhvinaralydbcdtfgoaoydbcefBdbalclfhlavcufgvmbkcbhvabydlglhoarhwaihDinaoavBdbaoclfhoawydbavfhvawclfhwaDcufgDmbkadci9Uhqdnadcd9nmbabydwhocbhvinaecwfydbhwaeclfydbhDalaeydbcdtfgbabydbgbcefBdbaoabcdtfavBdbalaDcdtfgDaDydbgDcefBdbaoaDcdtfavBdbalawcdtfgwawydbgwcefBdbaoawcdtfavBdbaecxfheaqavcefgv9hmbkkinalalydbarydb9RBdbarclfhralclfhlaicufgimbkkQbabaeadaic;G:G:cjbz:ojjjbkQbabaeadaic;i:H:cjbz:ojjjbk9DeeuabcFeaicdtz:xjjjbhlcbhbdnadTmbindnalaeydbcdtfgiydbcu9hmbaiabBdbabcefhbkaeclfheadcufgdmbkkabk:3vioud9:du8Jjjjjbc;Wa9Rgl8Kjjjjbcbhvalcxfcbc;Kbz:xjjjb8AalcuadcitgoadcFFFFe0Ecbyd;q:I:cjbHjjjjbbgrBdxalceBd2araeadaicezNjjjbalcuaoadcjjjjoGEcbyd;q:I:cjbHjjjjbbgwBdzadcdthednadTmbabhiinaiavBdbaiclfhiadavcefgv9hmbkkawaefhDalabBdwalawBdl9cbhqindnadTmbaq9cq9:hkarhvaDhiadheinaiav8Pibak1:NcFrG87ebavcwfhvaicdfhiaecufgembkkalclfaq:NceGcdtfydbhxalclfaq9ce98gq:NceGcdtfydbhmalc;Wbfcbcjaz:xjjjb8AaDhvadhidnadTmbinalc;Wbfav8VebcdtfgeaeydbcefBdbavcdfhvaicufgimbkkcbhvcbhiinalc;WbfavfgeydbhoaeaiBdbaoaifhiavclfgvcja9hmbkadhvdndnadTmbinalc;WbfaDamydbgicetf8VebcdtfgeaeydbgecefBdbaxaecdtfaiBdbamclfhmavcufgvmbkaq9cv9smdcbhvinabawydbcdtfavBdbawclfhwadavcefgv9hmbxdkkaq9cv9smekkcwhvcbhiinalcxfavfc98fydbcbyd;u:I:cjbH:bjjjbbaiceGheclhvcehiaeTmbkalc;Waf8Kjjjjbk:Awliuo99iud9:cbhv8Jjjjjbca9Rgocbyd:4:I:cjbBdKaocb8Pd:W:I:cjb83izaocbyd;e:I:cjbBdwaocb8Pd:8:I:cjb83ibaicd4hrdndnadmbJFFuFhwJFFuuhDJFFuuhqJFFuFhkJFFuuhxJFFuFhmxekarcdthPaehsincbhiinaoczfaifgzasaifIdbgwazIdbgDaDaw9EEUdbaoaifgzawazIdbgDaDaw9DEUdbaiclfgicx9hmbkasaPfhsavcefgvad9hmbkaoIdKhDaoIdwhwaoIdChqaoIdlhkaoIdzhxaoIdbhmkdnadTmbJbbbbJbFu9hJbbbbamax:tgmamJbbbb9DEgmakaq:tgkakam9DEgkawaD:tgwawak9DEgw:vawJbbbb9BEhwdnalmbarcdthoindndnaeclfIdbaq:tawNJbbbZMgk:lJbbb9p9DTmbak:Ohixekcjjjj94hikai:S9cC:ghHdndnaeIdbax:tawNJbbbZMgk:lJbbb9p9DTmbak:Ohixekcjjjj94hikaHai:S:ehHdndnaecwfIdbaD:tawNJbbbZMgk:lJbbb9p9DTmbak:Ohixekcjjjj94hikabaHai:T9cy:g:e83ibaeaofheabcwfhbadcufgdmbxdkkarcdthoindndnaeIdbax:tawNJbbbZMgk:lJbbb9p9DTmbak:Ohixekcjjjj94hikai:SgH9ca:gaH9cz:g9cjjj;4s:d:eaH9cFe:d:e9cF:bj;4:pj;ar:d9c:bd9:9c:p;G:d;4j:E;ar:d9cH9:9c;d;H:W:y:m:g;d;Hb:d9cv9:9c;j:KM;j:KM;j:Kd:dhOdndnaeclfIdbaq:tawNJbbbZMgk:lJbbb9p9DTmbak:Ohixekcjjjj94hikai:SgH9ca:gaH9cz:g9cjjj;4s:d:eaH9cFe:d:e9cF:bj;4:pj;ar:d9c:bd9:9c:p;G:d;4j:E;ar:d9cH9:9c;d;H:W:y:m:g;d;Hb:d9cq9:9cM;j:KM;j:KM;jl:daO:ehOdndnaecwfIdbaD:tawNJbbbZMgk:lJbbb9p9DTmbak:Ohixekcjjjj94hikabaOai:SgH9ca:gaH9cz:g9cjjj;4s:d:eaH9cFe:d:e9cF:bj;4:pj;ar:d9c:bd9:9c:p;G:d;4j:E;ar:d9cH9:9c;d;H:W:y:m:g;d;Hb:d9cC9:9c:KM;j:KM;j:KMD:d:e83ibaeaofheabcwfhbadcufgdmbkkk9teiucbcbyd;y:I:cjbgeabcifc98GfgbBd;y:I:cjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaik;LeeeudndnaeabVciGTmbabhixekdndnadcz9pmbabhixekabhiinaiaeydbBdbaiclfaeclfydbBdbaicwfaecwfydbBdbaicxfaecxfydbBdbaeczfheaiczfhiadc9Wfgdcs0mbkkadcl6mbinaiaeydbBdbaeclfheaiclfhiadc98fgdci0mbkkdnadTmbinaiaeRbb86bbaicefhiaecefheadcufgdmbkkabk;aeedudndnabciGTmbabhixekaecFeGc:b:c:ew2hldndnadcz9pmbabhixekabhiinaialBdbaicxfalBdbaicwfalBdbaiclfalBdbaiczfhiadc9Wfgdcs0mbkkadcl6mbinaialBdbaiclfhiadc98fgdci0mbkkdnadTmbinaiae86bbaicefhiadcufgdmbkkabk9teiucbcbyd;y:I:cjbgeabcrfc94GfgbBd;y:I:cjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaikTeeucbabcbyd;y:I:cjbge9Rcifc98GaefgbBd;y:I:cjbdnabZbcztge9nmbabae9RcFFifcz4nb8Akkk;Sddbcj:Gdk;idbbbbdbbblbbbwbbbbbbbebbbdbbblbbbwbbbbbbbbbbbbbbbbbbbebbbdbbbbbbbebbbbbbbbbbbbbbbb4:h9w9N94:P:gW:j9O:ye9Pbbbbbb:l29hZ;69:9kZ;N;76Z;rg97Z;z;o9xZ8J;B85Z;:;u9yZ;b;k9HZ:2;Z9DZ9e:l9mZ59A8KZ:r;T3Z:A:zYZ79OHZ;j4::8::Y:D9V8:bbbb9s:49:Z8R:hBZ9M9M;M8:L;z;o8:;8:PG89q;x:J878R:hQ8::M:B;e87bbbbbbjZbbjZbbjZ:E;V;N8::Y:DsZ9i;H;68:xd;R8:;h0838:;W:NoZbbbb:WV9O8:uf888:9i;H;68:9c9G;L89;n;m9m89;D8Ko8:bbbbf:8tZ9m836ZS:2AZL;zPZZ818EZ9e:lxZ;U98F8:819E;68:FFuuFFuuFFuuFFuFFFuFFFuFbc;i:IdkCebbbebbbebbbdbbb9G:rbb",e=new Uint8Array([32,0,65,2,1,106,34,33,3,128,11,4,13,64,6,253,10,7,15,116,127,5,8,12,40,16,19,54,20,9,27,255,113,17,42,67,24,23,146,148,18,14,22,45,70,69,56,114,101,21,25,63,75,136,108,28,118,29,73,115]);if(typeof WebAssembly!="object")return{supported:!1};var t,a=WebAssembly.instantiate(n(i),{}).then(function(u){t=u.instance,t.exports.__wasm_call_ctors(),t.exports.meshopt_encodeVertexVersion(1),t.exports.meshopt_encodeIndexVersion(1)});function n(u){for(var p=new Uint8Array(u.length),g=0;g<u.length;++g){var f=u.charCodeAt(g);p[g]=f>96?f-97:f>64?f-39:f+4}for(var l=0,g=0;g<u.length;++g)p[l++]=p[g]<60?e[p[g]]:(p[g]-60)*64+p[++g];return p.buffer.slice(0,l)}function s(u){if(!u)throw new Error("Assertion failed")}function r(u){return new Uint8Array(u.buffer,u.byteOffset,u.byteLength)}function c(u,p,g,f){var l=t.exports.sbrk,y=l(p.length*4),_=l(g*4),x=new Uint8Array(t.exports.memory.buffer),M=r(p);x.set(M,y),f&&f(y,y,p.length,g);var w=u(_,y,p.length,g);x=new Uint8Array(t.exports.memory.buffer);var v=new Uint32Array(g);new Uint8Array(v.buffer).set(x.subarray(_,_+g*4)),M.set(x.subarray(y,y+p.length*4)),l(y-l(0));for(var S=0;S<p.length;++S)p[S]=v[p[S]];return[v,w]}function o(u,p,g,f){var l=t.exports.sbrk,y=l(g*4),_=l(g*f),x=new Uint8Array(t.exports.memory.buffer);x.set(r(p),_),u(y,_,g,f),x=new Uint8Array(t.exports.memory.buffer);var M=new Uint32Array(g);return new Uint8Array(M.buffer).set(x.subarray(y,y+g*4)),l(y-l(0)),M}function h(u,p,g,f,l,y,_){var x=t.exports.sbrk,M=x(p),w=x(f*l),v=new Uint8Array(t.exports.memory.buffer);v.set(r(g),w);var S=u(M,p,w,f,l,y,_),E=new Uint8Array(S);return E.set(v.subarray(M,M+S)),x(M-x(0)),E}function d(u){for(var p=0,g=0;g<u.length;++g){var f=u[g];p=p<f?f:p}return p}function b(u,p){if(s(p==2||p==4),p==4)return new Uint32Array(u.buffer,u.byteOffset,u.byteLength/4);var g=new Uint16Array(u.buffer,u.byteOffset,u.byteLength/2);return new Uint32Array(g)}function m(u,p,g,f,l,y,_){var x=t.exports.sbrk,M=x(g*f),w=x(g*y),v=new Uint8Array(t.exports.memory.buffer);v.set(r(p),w),u(M,g,f,l,w,_);var S=new Uint8Array(g*f);return S.set(v.subarray(M,M+g*f)),x(M-x(0)),S}return{ready:a,supported:!0,reorderMesh:function(u,p,g){s(u instanceof Uint32Array||u instanceof Int32Array),s(!p||u.length%3==0);var f=p?g?t.exports.meshopt_optimizeVertexCacheStrip:t.exports.meshopt_optimizeVertexCache:void 0;return c(t.exports.meshopt_optimizeVertexFetchRemap,u,d(u)+1,f)},reorderPoints:function(u,p){return s(u instanceof Float32Array),s(u.length%p==0),s(p>=3),o(t.exports.meshopt_spatialSortRemap,u,u.length/p,p*4)},encodeVertexBuffer:function(u,p,g){s(g>0&&g<=256),s(g%4==0);var f=t.exports.meshopt_encodeVertexBufferBound(p,g);return h(t.exports.meshopt_encodeVertexBuffer,f,u,p,g)},encodeVertexBufferLevel:function(u,p,g,f,l){s(g>0&&g<=256),s(g%4==0),s(f>=0&&f<=3),s(l===void 0||l==0||l==1);var y=t.exports.meshopt_encodeVertexBufferBound(p,g);return h(t.exports.meshopt_encodeVertexBufferLevel,y,u,p,g,f,l===void 0?-1:l)},encodeIndexBuffer:function(u,p,g){s(g==2||g==4),s(p%3==0);var f=b(u,g),l=t.exports.meshopt_encodeIndexBufferBound(p,d(f)+1);return h(t.exports.meshopt_encodeIndexBuffer,l,f,p,4)},encodeIndexSequence:function(u,p,g){s(g==2||g==4);var f=b(u,g),l=t.exports.meshopt_encodeIndexSequenceBound(p,d(f)+1);return h(t.exports.meshopt_encodeIndexSequence,l,f,p,4)},encodeGltfBuffer:function(u,p,g,f,l){var y={ATTRIBUTES:this.encodeVertexBufferLevel,TRIANGLES:this.encodeIndexBuffer,INDICES:this.encodeIndexSequence};return s(y[f]),y[f](u,p,g,2,l===void 0?0:l)},encodeFilterOct:function(u,p,g,f){return s(g==4||g==8),s(f>=2&&f<=16),m(t.exports.meshopt_encodeFilterOct,u,p,g,f,16)},encodeFilterQuat:function(u,p,g,f){return s(g==8),s(f>=4&&f<=16),m(t.exports.meshopt_encodeFilterQuat,u,p,g,f,16)},encodeFilterExp:function(u,p,g,f,l){s(g>0&&g%4==0),s(f>=1&&f<=24);var y={Separate:0,SharedVector:1,SharedComponent:2,Clamped:3};return s(!l||l in y),m(t.exports.meshopt_encodeFilterExp,u,p,g,f,g,l?y[l]:1)},encodeFilterColor:function(u,p,g,f){return s(g==4||g==8),s(f>=2&&f<=16),m(t.exports.meshopt_encodeFilterColor,u,p,g,f,16)}}})();var lc=(function(){var i="b9H79Tebbbe8Fv9Gbb9Gvuuuuueu9Giuuub9Geueu9Giuuueuixkbeeeddddillviebeoweuecj:Gdkr;Neqo9TW9T9VV95dbH9F9F939H79T9F9J9H229F9Jt9VV7bb8A9TW79O9V9Wt9F9KW9J9V9KW9wWVtW949c919M9MWVbeY9TW79O9V9Wt9F9KW9J9V9KW69U9KW949c919M9MWVbdE9TW79O9V9Wt9F9KW9J9V9KW69U9KW949tWG91W9U9JWbiL9TW79O9V9Wt9F9KW9J9V9KWS9P2tWV9p9JtblK9TW79O9V9Wt9F9KW9J9V9KWS9P2tWV9r919HtbvL9TW79O9V9Wt9F9KW9J9V9KWS9P2tWVT949WboY9TW79O9V9Wt9F9KW9J9V9KWS9P2tWVJ9V29VVbrl79IV9Rbwq;X8:kdbk:kYi5ud9:du8Jjjjjbcjq9Rgv8Kjjjjbc9:hodnalTmbcuhoaiRbbgrc;WeGc:Ge9hmbarcsGgwce0mbc9:hoalcufadcd4cbawEgDadfgrcKcaawEgqaraq0Egk6mbaicefhxcj;abad9Uc;WFbGcjdadca0EhmaialfgPar9Rgoadfhsavaoadz:jjjjbgzceVhHcbhOdndninaeaO9nmeaPax9RaD6mdamaeaO9RaOamfgoae6EgAcsfglc9WGhCaAcethXaxaDfhiaOaeaoaeao6E9RhQalcl4cifcd4hLazcjdfaAfhKcbhYabaOad2fg8AhEaHh3incbh5dnawTmbaxaYcd4fRbbh5kcbh8Eazcjdfhqinaih8Fdndndndna5a8Ecet4ciGgoc9:fPdebdkaPa8F9RaA6mrazcjdfa8EaA2fa8FaAz:jjjjb8Aa8FaAfhixdkazcjdfa8EaA2fcbaAz:kjjjb8Aa8FhixekaPa8F9RaL6mva8FaLfhidnaCTmbaPai9RcK6mbaocdtc:q:G:cjbfcj:G:cjbawEhaczhrcbhlinargoc9Wfghaqfhrdndndndndndnaaa8Fahco4fRbbalcoG4ciGcdtfydbPDbedvivvvlvkar9cb83bwar9cb83bbxlkarcbaiRbdai8Xbb9c:c:qj:bw9:9c:q;c1:I1e:d9c:b:c:e1z9:gg9cjjjjjz:dg8J9qE86bbaqaofgrcGfcbaicdfa8J9c8N1:NfghRbbag9cjjjjjw:dg8J9qE86bbarcVfcbaha8J9c8M1:NfghRbbag9cjjjjjl:dg8J9qE86bbarc7fcbaha8J9c8L1:NfghRbbag9cjjjjjd:dg8J9qE86bbarctfcbaha8J9c8K1:NfghRbbag9cjjjjje:dg8J9qE86bbarc91fcbaha8J9c8J1:NfghRbbag9cjjjj;ab:dg8J9qE86bbarc4fcbaha8J9cg1:NfghRbbag9cjjjja:dg8J9qE86bbarc93fcbaha8J9ch1:NfghRbbag9cjjjjz:dgg9qE86bbarc94fcbahag9ca1:NfghRbbai8Xbe9c:c:qj:bw9:9c:q;c1:I1e:d9c:b:c:e1z9:gg9cjjjjjz:dg8J9qE86bbarc95fcbaha8J9c8N1:NfgiRbbag9cjjjjjw:dg8J9qE86bbarc96fcbaia8J9c8M1:NfgiRbbag9cjjjjjl:dg8J9qE86bbarc97fcbaia8J9c8L1:NfgiRbbag9cjjjjjd:dg8J9qE86bbarc98fcbaia8J9c8K1:NfgiRbbag9cjjjjje:dg8J9qE86bbarc99fcbaia8J9c8J1:NfgiRbbag9cjjjj;ab:dg8J9qE86bbarc9:fcbaia8J9cg1:NfgiRbbag9cjjjja:dg8J9qE86bbarcufcbaia8J9ch1:NfgiRbbag9cjjjjz:dgg9qE86bbaiag9ca1:NfhixikaraiRblaiRbbghco4g8Ka8KciSg8KE86bbaqaofgrcGfaiclfa8Kfg8KRbbahcl4ciGg8La8LciSg8LE86bbarcVfa8Ka8Lfg8KRbbahcd4ciGg8La8LciSg8LE86bbarc7fa8Ka8Lfg8KRbbahciGghahciSghE86bbarctfa8Kahfg8KRbbaiRbeghco4g8La8LciSg8LE86bbarc91fa8Ka8Lfg8KRbbahcl4ciGg8La8LciSg8LE86bbarc4fa8Ka8Lfg8KRbbahcd4ciGg8La8LciSg8LE86bbarc93fa8Ka8Lfg8KRbbahciGghahciSghE86bbarc94fa8Kahfg8KRbbaiRbdghco4g8La8LciSg8LE86bbarc95fa8Ka8Lfg8KRbbahcl4ciGg8La8LciSg8LE86bbarc96fa8Ka8Lfg8KRbbahcd4ciGg8La8LciSg8LE86bbarc97fa8Ka8Lfg8KRbbahciGghahciSghE86bbarc98fa8KahfghRbbaiRbigico4g8Ka8KciSg8KE86bbarc99faha8KfghRbbaicl4ciGg8Ka8KciSg8KE86bbarc9:faha8KfghRbbaicd4ciGg8Ka8KciSg8KE86bbarcufaha8KfgrRbbaiciGgiaiciSgiE86bbaraifhixdkaraiRbwaiRbbghcl4g8Ka8KcsSg8KE86bbaqaofgrcGfaicwfa8Kfg8KRbbahcsGghahcsSghE86bbarcVfa8KahfghRbbaiRbeg8Kcl4g8La8LcsSg8LE86bbarc7faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarctfaha8KfghRbbaiRbdg8Kcl4g8La8LcsSg8LE86bbarc91faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarc4faha8KfghRbbaiRbig8Kcl4g8La8LcsSg8LE86bbarc93faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarc94faha8KfghRbbaiRblg8Kcl4g8La8LcsSg8LE86bbarc95faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarc96faha8KfghRbbaiRbvg8Kcl4g8La8LcsSg8LE86bbarc97faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarc98faha8KfghRbbaiRbog8Kcl4g8La8LcsSg8LE86bbarc99faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarc9:faha8KfghRbbaiRbrgicl4g8Ka8KcsSg8KE86bbarcufaha8KfgrRbbaicsGgiaicsSgiE86bbaraifhixekarai8Pbw83bwarai8Pbb83bbaiczfhikdnaoaC9pmbalcdfhlaoczfhraPai9RcL0mekkaoaC6moaimexokaCmva8FTmvkaqaAfhqa8Ecefg8Ecl9hmbkdndndndnawTmbasaYcd4fRbbgociGPlbedrbkaATmdazaYfh8Fazcjdfhhcbh8EaEhaina8FRbbhraahocbhlinaoahalfRbbgqce4cbaqceG9R7arfgr86bbaoadfhoaAalcefgl9hmbkaacefhaa8Fcefh8FahaAfhha8Ecefg8Ecl9hmbxikkaATmeazaYfhaazcjdfhhcbhoceh8EaKh8FinaEaofhlaa8Vbbhrcbhoinala8FaofRbbcwtahaofRbbgqVc;:FiGce4cbaqceG9R7arfgr87bbaladfhlaQaocefgofmbka8FaXfh8FcdhoaacdfhaahaXfhha8EceGhlcbh8EalmbxdkkaATmbaocl4h8EazaYfRbbhqcwhoa3hlinalRbbaotaqVhqalcefhlaocwfgoca9hmbkcbhhaEh8FaKhainazcjdfahfRbbhrcwhoaahlinalRbbaotarVhralaAfhlaocwfgoca9hmbkara8E94aq7hqcbhoa8Fhlinalaqao486bbalcefhlaocwfgoca9hmbka8Fadfh8FaacefhaahcefghaA9hmbkkaEclfhEa3clfh3aYclfgYad6mbkaza8AaAcufad2fadz:jjjjb8AaAaOfhOaihxaimbkc9:hoxdkcbc99aPax9RakSEhoxekc9:hokavcjqf8Kjjjjbaok:bsesu8Jjjjjbc;ae9Rgv8Kjjjjbc9:hodnalaeci9UgrcHf6mbcuhoaiRbbgwc;WeGc;Ge9hmbawcsGgwce0mbavc;abfcFecjez:kjjjb8Aav9cu83iUav9cu83i8Wav9cu83iyav9cu83iaav9cu83iKav9cu83izav9cu83iwav9cu83ibaialfc9WfhDaicefgiarfhqdndnaeci9pmbaqhexekcmcsawceSEhkcbhxcbhmaqhecbhlcbhoindndnaiRbbgrc;Ve0mbavc;abfaoarcu7gPcl4fcsGcitfgwydlhsawydbhzdndnarcsGgwak9pmbavalaPfcsGcdtfydbaxawEhraxawTgHfhxxekdnaeaD9nmbc9:hoxokdndnawcsSmbcehHamawcetfcWfhrxekaecefhrae8SbbgwcFeGhPdndnawcu9mmbarhexekaecvfheaPcFbGhPcrhwdninar8SbbgHcFbGawtaPVhPaHcu9kmearcefhrawcrfgwc8J9hmbxdkkarcefhekcehHaPce4cbaPceG9R7amfhrkarhmkavc;abfaocitfgwarBdbawasBdlavalcdtfarBdbavc;abfaocefcsGcitfgwazBdbawarBdlaocdfhoaHalfhldnadcd9hmbabar87elabas87edabaz87ebabcofhbxdkabarBdwabasBdlabazBdbabcxfhbxekdnarcpe0mbavalaDarcsGfRbbgwcl4gP9RcsGcdtfydbaxcefgsaPEhravalaw9RcsGcdtfydbasaPTgzfgsawcsGgPEhwaPThPdndnadcd9hmbabaw87elabar87edabax87ebcohHxekabawBdwabarBdlabaxBdbcxhHkavalcdtfaxBdbavc;abfaocitfgOarBdbaOaxBdlavalcefglcsGcdtfarBdbavc;abfaocefcsGcitfgOawBdbaOarBdlavalazfglcsGcdtfawBdbavc;abfaocdfcsGcitfgraxBdbarawBdlaocifhoabaHfhbalaPfhlasaPfhxxekdnaeaD9nmbc9:hoxlkaxcbaeRbbgwEgHarc;:eSgrfhsawcsGhOdndnawcl4gAmbascefhzxekashzavalaA9RcsGcdtfydbhskdndnaOmbazcefhxxekazhxavalaw9RcsGcdtfydbhzkdndnarTmbaecefhrxekaecdfhrae8SbegPcFeGhwdnaPcu9kmbaecofhHawcFbGhwcrhedninar8SbbgPcFbGaetawVhwaPcu9kmearcefhraecrfgec8J9hmbkaHhrxekarcefhrkawce4cbawceG9R7amfgmhHkdndnaAcsSmbarhwxekarcefhwar8SbbgecFeGhPdnaecu9kmbarcvfhsaPcFbGhPcrhedninaw8SbbgrcFbGaetaPVhParcu9kmeawcefhwaecrfgec8J9hmbkashwxekawcefhwkaPce4cbaPceG9R7amfgmhskdndnaOcsSmbawhexekawcefheaw8SbbgrcFeGhPdnarcu9kmbawcvfhzaPcFbGhPcrhrdninae8SbbgwcFbGartaPVhPawcu9kmeaecefhearcrfgrc8J9hmbkazhexekaecefhekaPce4cbaPceG9R7amfgmhzkdndnadcd9hmbabaz87elabas87edabaH87ebcohrxekabazBdwabasBdlabaHBdbcxhrkavc;abfaocitfgwasBdbawaHBdlavalcdtfaHBdbavc;abfaocefcsGcitfgwazBdbawasBdlavalcefglcsGcdtfasBdbavc;abfaocdfcsGcitfgwaHBdbawazBdlavalaATaAcsSVfglcsGcdtfazBdbalaOTaOcsSVfhlaocifhoabarfhbkaocsGhoalcsGhlaicefgiaq6mbkkcbc99aeaDSEhokavc;aef8Kjjjjbaok:clevu8Jjjjjbcz9Rhvdnalaecvf9pmbc9:skdnaiRbbc;:eGc;qeSmbcuskav9cb83iwaicefhoaialfc98fhrdnaeTmbdnadcdSmbcbhwindnaoar6mbc9:skaocefhlao8SbbgicFeGhddndnaicu9mmbalhoxekaocvfhoadcFbGhdcrhidninal8SbbgDcFbGaitadVhdaDcu9kmealcefhlaicrfgic8J9hmbxdkkalcefhokabawcdtfadc8Etc8F91adcd47avcwfadceGcdtVglydbfgiBdbalaiBdbawcefgwae9hmbxdkkcbhwindnaoar6mbc9:skaocefhlao8SbbgicFeGhddndnaicu9mmbalhoxekaocvfhoadcFbGhdcrhidninal8SbbgDcFbGaitadVhdaDcu9kmealcefhlaicrfgic8J9hmbxdkkalcefhokabawcetfadc8Etc8F91adcd47avcwfadceGcdtVglydbfgi87ebalaiBdbawcefgwae9hmbkkcbc99aoarSEk:Lvoeue99dud99eud99dndnadcl9hmbaeTmeindndnabcdfgd8Sbb:Yab8Sbbgi:Ygl:l:tabcefgv8Sbbgo:Ygr:l:tgwJbb;:9cawawNJbbbbawawJbbbb9GgDEgq:mgkaqaicb9iEalMgwawNakaqaocb9iEarMgqaqNMM:r:vglNJbbbZJbbb:;aDEMgr:lJbbb9p9DTmbar:Ohixekcjjjj94hikadai86bbdndnaqalNJbbbZJbbb:;aqJbbbb9GEMgq:lJbbb9p9DTmbaq:Ohdxekcjjjj94hdkavad86bbdndnawalNJbbbZJbbb:;awJbbbb9GEMgw:lJbbb9p9DTmbaw:Ohdxekcjjjj94hdkabad86bbabclfhbaecufgembxdkkaeTmbindndnabclfgd8Ueb:Yab8Uebgi:Ygl:l:tabcdfgv8Uebgo:Ygr:l:tgwJb;:FSawawNJbbbbawawJbbbb9GgDEgq:mgkaqaicb9iEalMgwawNakaqaocb9iEarMgqaqNMM:r:vglNJbbbZJbbb:;aDEMgr:lJbbb9p9DTmbar:Ohixekcjjjj94hikadai87ebdndnaqalNJbbbZJbbb:;aqJbbbb9GEMgq:lJbbb9p9DTmbaq:Ohdxekcjjjj94hdkavad87ebdndnawalNJbbbZJbbb:;awJbbbb9GEMgw:lJbbb9p9DTmbaw:Ohdxekcjjjj94hdkabad87ebabcwfhbaecufgembkkk:4ioiue99dud99dud99dnaeTmbcbhiabhlindndnal8Uebgv:YgoJ:ji:1Salcof8UebgrciVgw:Y:vgDNJbbbZJbbb:;avcu9kEMgq:lJbbb9p9DTmbaq:Ohkxekcjjjj94hkkalclf8Uebhvalcdf8UebhxalarcefciGcetfak87ebdndnax:YgqaDNJbbbZJbbb:;axcu9kEMgm:lJbbb9p9DTmbam:Ohxxekcjjjj94hxkabaiarciGgkfcd7cetfax87ebdndnav:YgmaDNJbbbZJbbb:;avcu9kEMgP:lJbbb9p9DTmbaP:Ohvxekcjjjj94hvkalarcufciGcetfav87ebdndnawaw2:ZgPaPMaoaoN:taqaqN:tamamN:tgoJbbbbaoJbbbb9GE:raDNJbbbZMgD:lJbbb9p9DTmbaD:Ohrxekcjjjj94hrkalakcetfar87ebalcwfhlaiclfhiaecufgembkkk9mbdnadcd4ae2gdTmbinababydbgecwtcw91:Yaece91cjjj98Gcjjj;8if::NUdbabclfhbadcufgdmbkkk:Tvirud99eudndnadcl9hmbaeTmeindndnabRbbgiabcefgl8Sbbgvabcdfgo8Sbbgrf9R:YJbbuJabcifgwRbbgdce4adVgDcd4aDVgDcl4aDVgD:Z:vgqNJbbbZMgk:lJbbb9p9DTmbak:Ohxxekcjjjj94hxkaoax86bbdndnaraif:YaqNJbbbZMgk:lJbbb9p9DTmbak:Ohoxekcjjjj94hokalao86bbdndnavaifar9R:YaqNJbbbZMgk:lJbbb9p9DTmbak:Ohixekcjjjj94hikabai86bbdndnaDadcetGadceGV:ZaqNJbbbZMgq:lJbbb9p9DTmbaq:Ohdxekcjjjj94hdkawad86bbabclfhbaecufgembxdkkaeTmbindndnab8Vebgiabcdfgl8Uebgvabclfgo8Uebgrf9R:YJbFu9habcofgw8Vebgdce4adVgDcd4aDVgDcl4aDVgDcw4aDVgD:Z:vgqNJbbbZMgk:lJbbb9p9DTmbak:Ohxxekcjjjj94hxkaoax87ebdndnaraif:YaqNJbbbZMgk:lJbbb9p9DTmbak:Ohoxekcjjjj94hokalao87ebdndnavaifar9R:YaqNJbbbZMgk:lJbbb9p9DTmbak:Ohixekcjjjj94hikabai87ebdndnaDadcetGadceGV:ZaqNJbbbZMgq:lJbbb9p9DTmbaq:Ohdxekcjjjj94hdkawad87ebabcwfhbaecufgembkkk9teiucbcbyd:K:G:cjbgeabcifc98GfgbBd:K:G:cjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaik;LeeeudndnaeabVciGTmbabhixekdndnadcz9pmbabhixekabhiinaiaeydbBdbaiclfaeclfydbBdbaicwfaecwfydbBdbaicxfaecxfydbBdbaeczfheaiczfhiadc9Wfgdcs0mbkkadcl6mbinaiaeydbBdbaeclfheaiclfhiadc98fgdci0mbkkdnadTmbinaiaeRbb86bbaicefhiaecefheadcufgdmbkkabk;aeedudndnabciGTmbabhixekaecFeGc:b:c:ew2hldndnadcz9pmbabhixekabhiinaialBdbaicxfalBdbaicwfalBdbaiclfalBdbaiczfhiadc9Wfgdcs0mbkkadcl6mbinaialBdbaiclfhiadc98fgdci0mbkkdnadTmbinaiae86bbaicefhiadcufgdmbkkabkk83dbcj:Gdk8Kbbbbdbbblbbbwbbbbbbbebbbdbbblbbbwbbbbc:K:Gdkl8W:qbb",e="b9H79TebbbeKl9Gbb9Gvuuuuueu9Giuuub9Geueuixkbbebeeddddilve9Weeeviebeoweuecj:Gdkr;Neqo9TW9T9VV95dbH9F9F939H79T9F9J9H229F9Jt9VV7bb8A9TW79O9V9Wt9F9KW9J9V9KW9wWVtW949c919M9MWVbdY9TW79O9V9Wt9F9KW9J9V9KW69U9KW949c919M9MWVblE9TW79O9V9Wt9F9KW9J9V9KW69U9KW949tWG91W9U9JWbvL9TW79O9V9Wt9F9KW9J9V9KWS9P2tWV9p9JtboK9TW79O9V9Wt9F9KW9J9V9KWS9P2tWV9r919HtbrL9TW79O9V9Wt9F9KW9J9V9KWS9P2tWVT949WbwY9TW79O9V9Wt9F9KW9J9V9KWS9P2tWVJ9V29VVbDl79IV9Rbqq:I9Dklbzik94evu8Jjjjjbcz9Rhbcbheincbhdcbhiinabcwfadfaicjuaead4ceGglE86bbaialfhiadcefgdcw9hmbkaeai86b:q:W:cjbaecitab8Piw83i:q:G:cjbaecefgecjd9hmbkk:SBlEud97dur978Jjjjjbcj;kb9Rgv8Kjjjjbc9:hodnalTmbcuhoaiRbbgrc;WeGc:Ge9hmbarcsGgwce0mbc9:hoalcufadcd4cbawEgDadfgrcKcaawEgqaraq0Egk6mbaialfgxar9RhodnadTgmmbavaoad;8qbbkaicefhPcj;abad9Uc;WFbGcjdadca0EhsdndndnadTmbaoadfhzcbhHinaeaH9nmdaxaP9RaD6miabaHad2fgOavcjdfasaeaH9RaHasfae6EgAaAcsfgoc9WGgCSEhXaPaDfhQaocl4cifcd4hLavcj;cbfaCcetfhKavcj;cbfaCci2fhYavcj;cbfaCfh8AcbhEaoc;ab6h3incbh5dnawTmbaPaEcd4fRbbh5kcbh8Eavcj;cbfh8Findndndndna5a8Ecet4ciGgoc9:fPdebdkaxaQ9RaC6mwdnaCTmbavcj;cbfa8EaC2faQaC;8qbbkaQaAfhQxdkaCTmeavcj;cbfa8EaC2fcbaC;8kbxekaxaQ9RaL6moaoclVcbawEhraQaLfhocbhidna3mbaxao9Rc;Gb6mbcbhlina8FalfhidndndndndndnaQalco4fRbbgqciGarfPDbedibledibkaipxbbbbbbbbbbbbbbbbpklbxlkaiaopbblaopbbbgaclp:meaapmbzeHdOiAlCvXoQrLgacdp:meaapmbzeHdOiAlCvXoQrLpxiiiiiiiiiiiiiiiip9oghpxiiiiiiiiiiiiiiiip8Jgap5b9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbagRb:q:W:cjbggpsaap5e9cjF;8;4;W;G;ab9:9cU1:Ng8Jcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPahaap9spklbagaoclffa8JRb:q:W:cjbfhoxikaiaopbbwaopbbbgaclp:meaapmbzeHdOiAlCvXoQrLpxssssssssssssssssp9oghpxssssssssssssssssp8Jgap5b9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbagRb:q:W:cjbggpsaap5e9cjF;8;4;W;G;ab9:9cU1:Ng8Jcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPahaap9spklbagaocwffa8JRb:q:W:cjbfhoxdkaiaopbbbpklbaoczfhoxekaiaopbbdaoRbbggcitpbi:q:G:cjbagRb:q:W:cjbggpsaoRbeg8Jcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPpklbagaocdffa8JRb:q:W:cjbfhokdndndndndndnaqcd4ciGarfPDbedibledibkaiczfpxbbbbbbbbbbbbbbbbpklbxlkaiczfaopbblaopbbbgaclp:meaapmbzeHdOiAlCvXoQrLgacdp:meaapmbzeHdOiAlCvXoQrLpxiiiiiiiiiiiiiiiip9oghpxiiiiiiiiiiiiiiiip8Jgap5b9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbagRb:q:W:cjbggpsaap5e9cjF;8;4;W;G;ab9:9cU1:Ng8Jcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPahaap9spklbagaoclffa8JRb:q:W:cjbfhoxikaiczfaopbbwaopbbbgaclp:meaapmbzeHdOiAlCvXoQrLpxssssssssssssssssp9oghpxssssssssssssssssp8Jgap5b9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbagRb:q:W:cjbggpsaap5e9cjF;8;4;W;G;ab9:9cU1:Ng8Jcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPahaap9spklbagaocwffa8JRb:q:W:cjbfhoxdkaiczfaopbbbpklbaoczfhoxekaiczfaopbbdaoRbbggcitpbi:q:G:cjbagRb:q:W:cjbggpsaoRbeg8Jcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPpklbagaocdffa8JRb:q:W:cjbfhokdndndndndndnaqcl4ciGarfPDbedibledibkaicafpxbbbbbbbbbbbbbbbbpklbxlkaicafaopbblaopbbbgaclp:meaapmbzeHdOiAlCvXoQrLgacdp:meaapmbzeHdOiAlCvXoQrLpxiiiiiiiiiiiiiiiip9oghpxiiiiiiiiiiiiiiiip8Jgap5b9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbagRb:q:W:cjbggpsaap5e9cjF;8;4;W;G;ab9:9cU1:Ng8Jcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPahaap9spklbagaoclffa8JRb:q:W:cjbfhoxikaicafaopbbwaopbbbgaclp:meaapmbzeHdOiAlCvXoQrLpxssssssssssssssssp9oghpxssssssssssssssssp8Jgap5b9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbagRb:q:W:cjbggpsaap5e9cjF;8;4;W;G;ab9:9cU1:Ng8Jcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPahaap9spklbagaocwffa8JRb:q:W:cjbfhoxdkaicafaopbbbpklbaoczfhoxekaicafaopbbdaoRbbggcitpbi:q:G:cjbagRb:q:W:cjbggpsaoRbeg8Jcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPpklbagaocdffa8JRb:q:W:cjbfhokdndndndndndnaqco4arfPDbedibledibkaic8Wfpxbbbbbbbbbbbbbbbbpklbxlkaic8Wfaopbblaopbbbgaclp:meaapmbzeHdOiAlCvXoQrLgacdp:meaapmbzeHdOiAlCvXoQrLpxiiiiiiiiiiiiiiiip9oghpxiiiiiiiiiiiiiiiip8Jgap5b9cjF;8;4;W;G;ab9:9cU1:Ngicitpbi:q:G:cjbaiRb:q:W:cjbgipsaap5e9cjF;8;4;W;G;ab9:9cU1:Ngqcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPahaap9spklbaiaoclffaqRb:q:W:cjbfhoxikaic8Wfaopbbwaopbbbgaclp:meaapmbzeHdOiAlCvXoQrLpxssssssssssssssssp9oghpxssssssssssssssssp8Jgap5b9cjF;8;4;W;G;ab9:9cU1:Ngicitpbi:q:G:cjbaiRb:q:W:cjbgipsaap5e9cjF;8;4;W;G;ab9:9cU1:Ngqcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPahaap9spklbaiaocwffaqRb:q:W:cjbfhoxdkaic8Wfaopbbbpklbaoczfhoxekaic8WfaopbbdaoRbbgicitpbi:q:G:cjbaiRb:q:W:cjbgipsaoRbegqcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPpklbaiaocdffaqRb:q:W:cjbfhokalc;abfhialcjefaC0meaihlaxao9Rc;Fb0mbkkdnaiaC9pmbaici4hlinaxao9RcK6mwa8FaifhqdndndndndndnaQaico4fRbbalcoG4ciGarfPDbedibledibkaqpxbbbbbbbbbbbbbbbbpkbbxlkaqaopbblaopbbbgaclp:meaapmbzeHdOiAlCvXoQrLgacdp:meaapmbzeHdOiAlCvXoQrLpxiiiiiiiiiiiiiiiip9oghpxiiiiiiiiiiiiiiiip8Jgap5b9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbagRb:q:W:cjbggpsaap5e9cjF;8;4;W;G;ab9:9cU1:Ng8Jcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPahaap9spkbbagaoclffa8JRb:q:W:cjbfhoxikaqaopbbwaopbbbgaclp:meaapmbzeHdOiAlCvXoQrLpxssssssssssssssssp9oghpxssssssssssssssssp8Jgap5b9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbagRb:q:W:cjbggpsaap5e9cjF;8;4;W;G;ab9:9cU1:Ng8Jcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPahaap9spkbbagaocwffa8JRb:q:W:cjbfhoxdkaqaopbbbpkbbaoczfhoxekaqaopbbdaoRbbggcitpbi:q:G:cjbagRb:q:W:cjbggpsaoRbeg8Jcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPpkbbagaocdffa8JRb:q:W:cjbfhokalcdfhlaiczfgiaC6mbkkaohQaoTmoka8FaCfh8Fa8Ecefg8Ecl9hmbkdndndndnawTmbazaEcd4fRbbglciGPlbedwbkaCTmdaXaEfhlavaEfpbdbh8Kcbhoinalavcj;cbfaofpblbg8La8Aaofpblbg8MpmbzeHdOiAlCvXoQrLg8NaKaofpblbgyaYaofpblbg8PpmbzeHdOiAlCvXoQrLgIpmbezHdiOAlvCXorQLgacep9Taapxeeeeeeeeeeeeeeeeghp9op9Hp9rgaa8Kp9Ug8Kp9Abbbaladfgla8Kaaaapmlvorlvorlvorlvorp9Ug8Kp9Abbbaladfgla8KaaaapmwDqkwDqkwDqkwDqkp9Ug8Kp9Abbbaladfgla8KaaaapmxmPsxmPsxmPsxmPsp9Ug8Kp9Abbbaladfgla8Ka8NaIpmwDKYqk8AExm35Ps8E8Fgacep9Taaahp9op9Hp9rgap9Ug8Kp9Abbbaladfgla8Kaaaapmlvorlvorlvorlvorp9Ug8Kp9Abbbaladfgla8KaaaapmwDqkwDqkwDqkwDqkp9Ug8Kp9Abbbaladfgla8KaaaapmxmPsxmPsxmPsxmPsp9Ug8Kp9Abbbaladfgla8Ka8La8MpmwKDYq8AkEx3m5P8Es8Fg8Laya8PpmwKDYq8AkEx3m5P8Es8Fg8MpmbezHdiOAlvCXorQLgacep9Taaahp9op9Hp9rgap9Ug8Kp9Abbbaladfgla8Kaaaapmlvorlvorlvorlvorp9Ug8Kp9Abbbaladfgla8KaaaapmwDqkwDqkwDqkwDqkp9Ug8Kp9Abbbaladfgla8KaaaapmxmPsxmPsxmPsxmPsp9Ug8Kp9Abbbaladfgla8Ka8La8MpmwDKYqk8AExm35Ps8E8Fgacep9Taaahp9op9Hp9rgap9Ughp9Abbbaladfglahaaaapmlvorlvorlvorlvorp9Ughp9AbbbaladfglahaaaapmwDqkwDqkwDqkwDqkp9Ughp9AbbbaladfglahaaaapmxmPsxmPsxmPsxmPsp9Ug8Kp9AbbbaladfhlaoczfgoaC6mbxikkaCTmeaXaEfhlavaEfpbdbh8Kcbhoinalavcj;cbfaofpblbg8La8Aaofpblbg8MpmbzeHdOiAlCvXoQrLg8NaKaofpblbgyaYaofpblbg8PpmbzeHdOiAlCvXoQrLgIpmbezHdiOAlvCXorQLgacep:neaapxebebebebebebebebghp9op:bep9rgaa8Kp:oeg8Kp9Abbbaladfgla8Kaaaapmlvorlvorlvorlvorp:oeg8Kp9Abbbaladfgla8KaaaapmwDqkwDqkwDqkwDqkp:oeg8Kp9Abbbaladfgla8KaaaapmxmPsxmPsxmPsxmPsp:oeg8Kp9Abbbaladfgla8Ka8NaIpmwDKYqk8AExm35Ps8E8Fgacep:neaaahp9op:bep9rgap:oeg8Kp9Abbbaladfgla8Kaaaapmlvorlvorlvorlvorp:oeg8Kp9Abbbaladfgla8KaaaapmwDqkwDqkwDqkwDqkp:oeg8Kp9Abbbaladfgla8KaaaapmxmPsxmPsxmPsxmPsp:oeg8Kp9Abbbaladfgla8Ka8La8MpmwKDYq8AkEx3m5P8Es8Fg8Laya8PpmwKDYq8AkEx3m5P8Es8Fg8MpmbezHdiOAlvCXorQLgacep:neaaahp9op:bep9rgap:oeg8Kp9Abbbaladfgla8Kaaaapmlvorlvorlvorlvorp:oeg8Kp9Abbbaladfgla8KaaaapmwDqkwDqkwDqkwDqkp:oeg8Kp9Abbbaladfgla8KaaaapmxmPsxmPsxmPsxmPsp:oeg8Kp9Abbbaladfgla8Ka8La8MpmwDKYqk8AExm35Ps8E8Fgacep:neaaahp9op:bep9rgap:oeghp9Abbbaladfglahaaaapmlvorlvorlvorlvorp:oeghp9AbbbaladfglahaaaapmwDqkwDqkwDqkwDqkp:oeghp9AbbbaladfglahaaaapmxmPsxmPsxmPsxmPsp:oeg8Kp9AbbbaladfhlaoczfgoaC6mbxdkkaCTmbaXaEfhrcbhocbalcl4gl9Rc8FGhiavaEfpbdbhhinaravcj;cbfaofpblbg8Ka8Aaofpblbg8LpmbzeHdOiAlCvXoQrLg8MaKaofpblbg8NaYaofpblbgypmbzeHdOiAlCvXoQrLg8PpmbezHdiOAlvCXorQLgaaip:Reaaalp:Tep9qgaahp9rghp9Abbbaradfgrahaaaapmlvorlvorlvorlvorp9rghp9AbbbaradfgrahaaaapmwDqkwDqkwDqkwDqkp9rghp9AbbbaradfgrahaaaapmxmPsxmPsxmPsxmPsp9rghp9Abbbaradfgraha8Ma8PpmwDKYqk8AExm35Ps8E8Fgaaip:Reaaalp:Tep9qgap9rghp9Abbbaradfgrahaaaapmlvorlvorlvorlvorp9rghp9AbbbaradfgrahaaaapmwDqkwDqkwDqkwDqkp9rghp9AbbbaradfgrahaaaapmxmPsxmPsxmPsxmPsp9rghp9Abbbaradfgraha8Ka8LpmwKDYq8AkEx3m5P8Es8Fg8Ka8NaypmwKDYq8AkEx3m5P8Es8Fg8LpmbezHdiOAlvCXorQLgaaip:Reaaalp:Tep9qgap9rghp9Abbbaradfgrahaaaapmlvorlvorlvorlvorp9rghp9AbbbaradfgrahaaaapmwDqkwDqkwDqkwDqkp9rghp9AbbbaradfgrahaaaapmxmPsxmPsxmPsxmPsp9rghp9Abbbaradfgraha8Ka8LpmwDKYqk8AExm35Ps8E8Fgaaip:Reaaalp:Tep9qgap9rghp9Abbbaradfgrahaaaapmlvorlvorlvorlvorp9rghp9AbbbaradfgrahaaaapmwDqkwDqkwDqkwDqkp9rghp9AbbbaradfgrahaaaapmxmPsxmPsxmPsxmPsp9rghp9AbbbaradfhraoczfgoaC6mbkkaEclfgEad6mbkdnaXavcjdf9hmbaAad2goTmbaOavcjdfao;8qbbkdnammbavaXaAcufad2fad;8qbbkaAaHfhHc9:hoaQhPaQmbxlkkaeTmbaDalfhrcbhocuhlinaralaD9RglfaD6mdasaeao9Raoasfae6Eaofgoae6mbkaial9RhPkcbc99axaP9RakSEhoxekc9:hokavcj;kbf8Kjjjjbaokwbz:bjjjbkpPesu8Jjjjjbc;ae9Rgv8Kjjjjbc9:hodnalaeci9UgrcHf6mbcuhoaiRbbgwc;WeGc;Ge9hmbawcsGgwce0mbavc;abfcFecje;8kbav9cu83iUav9cu83i8Wav9cu83iyav9cu83iaav9cu83iKav9cu83izav9cu83iwav9cu83ibaialfc9WfhDaicefgiarfhqdndnaeci9pmbaqhexekcmcsawceSEhkcbhxcbhmaqhecbhlcbhoindndnaiRbbgrc;Ve0mbavc;abfaoarcu7gPcl4fcsGcitfgwydlhsawydbhzdndnarcsGgwak9pmbavalaPfcsGcdtfydbaxawEhraxawTgHfhxxekdnaeaD9nmbc9:hoxokdndnawcsSmbcehHamawcetfcWfhrxekaecefhrae8SbbgwcFeGhPdndnawcu9mmbarhexekaecvfheaPcFbGhPcrhwdninar8SbbgHcFbGawtaPVhPaHcu9kmearcefhrawcrfgwc8J9hmbxdkkarcefhekcehHaPce4cbaPceG9R7amfhrkarhmkavc;abfaocitfgwarBdbawasBdlavalcdtfarBdbavc;abfaocefcsGcitfgwazBdbawarBdlaocdfhoaHalfhldnadcd9hmbabar87elabas87edabaz87ebabcofhbxdkabarBdwabasBdlabazBdbabcxfhbxekdnarcpe0mbavalaDarcsGfRbbgwcl4gP9RcsGcdtfydbaxcefgsaPEhravalaw9RcsGcdtfydbasaPTgzfgsawcsGgPEhwaPThPdndnadcd9hmbabaw87elabar87edabax87ebcohHxekabawBdwabarBdlabaxBdbcxhHkavalcdtfaxBdbavc;abfaocitfgOarBdbaOaxBdlavalcefglcsGcdtfarBdbavc;abfaocefcsGcitfgOawBdbaOarBdlavalazfglcsGcdtfawBdbavc;abfaocdfcsGcitfgraxBdbarawBdlaocifhoabaHfhbalaPfhlasaPfhxxekdnaeaD9nmbc9:hoxlkaxcbaeRbbgwEgHarc;:eSgrfhsawcsGhOdndnawcl4gAmbascefhzxekashzavalaA9RcsGcdtfydbhskdndnaOmbazcefhxxekazhxavalaw9RcsGcdtfydbhzkdndnarTmbaecefhrxekaecdfhrae8SbegPcFeGhwdnaPcu9kmbaecofhHawcFbGhwcrhedninar8SbbgPcFbGaetawVhwaPcu9kmearcefhraecrfgec8J9hmbkaHhrxekarcefhrkawce4cbawceG9R7amfgmhHkdndnaAcsSmbarhwxekarcefhwar8SbbgecFeGhPdnaecu9kmbarcvfhsaPcFbGhPcrhedninaw8SbbgrcFbGaetaPVhParcu9kmeawcefhwaecrfgec8J9hmbkashwxekawcefhwkaPce4cbaPceG9R7amfgmhskdndnaOcsSmbawhexekawcefheaw8SbbgrcFeGhPdnarcu9kmbawcvfhzaPcFbGhPcrhrdninae8SbbgwcFbGartaPVhPawcu9kmeaecefhearcrfgrc8J9hmbkazhexekaecefhekaPce4cbaPceG9R7amfgmhzkdndnadcd9hmbabaz87elabas87edabaH87ebcohrxekabazBdwabasBdlabaHBdbcxhrkavc;abfaocitfgwasBdbawaHBdlavalcdtfaHBdbavc;abfaocefcsGcitfgwazBdbawasBdlavalcefglcsGcdtfasBdbavc;abfaocdfcsGcitfgwaHBdbawazBdlavalaATaAcsSVfglcsGcdtfazBdbalaOTaOcsSVfhlaocifhoabarfhbkaocsGhoalcsGhlaicefgiaq6mbkkcbc99aeaDSEhokavc;aef8Kjjjjbaok:clevu8Jjjjjbcz9Rhvdnalaecvf9pmbc9:skdnaiRbbc;:eGc;qeSmbcuskav9cb83iwaicefhoaialfc98fhrdnaeTmbdnadcdSmbcbhwindnaoar6mbc9:skaocefhlao8SbbgicFeGhddndnaicu9mmbalhoxekaocvfhoadcFbGhdcrhidninal8SbbgDcFbGaitadVhdaDcu9kmealcefhlaicrfgic8J9hmbxdkkalcefhokabawcdtfadc8Etc8F91adcd47avcwfadceGcdtVglydbfgiBdbalaiBdbawcefgwae9hmbxdkkcbhwindnaoar6mbc9:skaocefhlao8SbbgicFeGhddndnaicu9mmbalhoxekaocvfhoadcFbGhdcrhidninal8SbbgDcFbGaitadVhdaDcu9kmealcefhlaicrfgic8J9hmbxdkkalcefhokabawcetfadc8Etc8F91adcd47avcwfadceGcdtVglydbfgi87ebalaiBdbawcefgwae9hmbkkcbc99aoarSEk;Toio97eue97aec98Ghedndnadcl9hmbaeTmecbhdinababpbbbgicKp:RecKp:Sep;6eglaicwp:RecKp:Sep;6ealp;Geaiczp:RecKp:Sep;6egvp;Gep;Kep;Legopxbbbbbbbbbbbbbbbbp:2egralpxbbbjbbbjbbbjbbbjgwp9op9rp;Keglpxbb;:9cbb;:9cbb;:9cbb;:9calalp;Meaoaop;Meavaravawp9op9rp;Keglalp;Mep;Kep;Kep;Jep;Negvp;Mepxbbn0bbn0bbn0bbn0grp;KepxFbbbFbbbFbbbFbbbp9oaipxbbbFbbbFbbbFbbbFp9op9qalavp;Mearp;Kecwp:RepxbFbbbFbbbFbbbFbbp9op9qaoavp;Mearp;Keczp:RepxbbFbbbFbbbFbbbFbp9op9qpkbbabczfhbadclfgdae6mbxdkkaeTmbcbhdinabczfgDaDpbbbgipxbbbbbbFFbbbbbbFFgwp9oabpbbbgoaipmbediwDqkzHOAKY8AEgvczp:Reczp:Sep;6eglaoaipmlvorxmPsCXQL358E8FpxFubbFubbFubbFubbp9op;6eavczp:Sep;6egvp;Gealp;Gep;Kep;Legipxbbbbbbbbbbbbbbbbp:2egralpxbbbjbbbjbbbjbbbjgqp9op9rp;Keglpxb;:FSb;:FSb;:FSb;:FSalalp;Meaiaip;Meavaravaqp9op9rp;Keglalp;Mep;Kep;Kep;Jep;Negvp;Mepxbbn0bbn0bbn0bbn0grp;KepxFFbbFFbbFFbbFFbbp9oaiavp;Mearp;Keczp:Rep9qgialavp;Mearp;KepxFFbbFFbbFFbbFFbbp9oglpmwDKYqk8AExm35Ps8E8Fp9qpkbbabaoawp9oaialpmbezHdiOAlvCXorQLp9qpkbbabcafhbadclfgdae6mbkkk;2ileue97euo97dnaec98GgiTmbcbheinabcKfpx:ji:1S:ji:1S:ji:1S:ji:1SabpbbbglabczfgvpbbbgopmlvorxmPsCXQL358E8Fgrczp:Segwpxibbbibbbibbbibbbp9qp;6egDp;NegqaDaDp;MegDaDp;KealaopmbediwDqkzHOAKY8AEgDczp:Reczp:Sep;6eglalp;MeaDczp:Sep;6egoaop;Mearczp:Reczp:Sep;6egrarp;Mep;Kep;Kep;Lepxbbbbbbbbbbbbbbbbp:4ep;Jep;Mepxbbn0bbn0bbn0bbn0gDp;KepxFFbbFFbbFFbbFFbbgkp9oaqaop;MeaDp;Keczp:Rep9qgoaqalp;MeaDp;Keakp9oaqarp;MeaDp;Keczp:Rep9qgDpmwDKYqk8AExm35Ps8E8Fglp5eawclp:RegqpEi:T:j83ibavalp5baqpEd:T:j83ibabcwfaoaDpmbezHdiOAlvCXorQLgDp5eaqpEe:T:j83ibabaDp5baqpEb:T:j83ibabcafhbaeclfgeai6mbkkkuee97dnadcd4ae2c98GgeTmbcbhdinababpbbbgicwp:Recwp:Sep;6eaicep:SepxbbjFbbjFbbjFbbjFp9opxbbjZbbjZbbjZbbjZp:Uep;Mepkbbabczfhbadclfgdae6mbkkk:Sodw97euaec98Ghedndnadcl9hmbaeTmecbhdinabpxbbuJbbuJbbuJbbuJabpbbbgicKp:TeglaicYp:Tep9qgvcdp:Teavp9qgvclp:Teavp9qgop;6ep;Negvaicwp:RecKp:SegraipxFbbbFbbbFbbbFbbbgwp9ogDp:Uep;6ep;Mepxbbn0bbn0bbn0bbn0gqp;Kecwp:RepxbFbbbFbbbFbbbFbbp9oavaDarp:Xeaiczp:RecKp:Segip:Uep;6ep;Meaqp;Keawp9op9qavaDaraip:Uep:Xep;6ep;Meaqp;Keczp:RepxbbFbbbFbbbFbbbFbp9op9qavaoalcep:Rep9oalpxebbbebbbebbbebbbp9op9qp;6ep;Meaqp;KecKp:Rep9qpkbbabczfhbadclfgdae6mbxdkkaeTmbcbhdinabczfgkpxbFu9hbFu9hbFu9hbFu9habpbbbglakpbbbgrpmlvorxmPsCXQL358E8Fgvczp:TegqavcHp:Tep9qgicdp:Teaip9qgiclp:Teaip9qgicwp:Teaip9qgop;6ep;NegialarpmbediwDqkzHOAKY8AEgDpxFFbbFFbbFFbbFFbbglp9ograDczp:Segwp:Ueavczp:Reczp:SegDp:Xep;6ep;Mepxbbn0bbn0bbn0bbn0gvp;Kealp9oaiarawaDp:Uep:Xep;6ep;Meavp;Keczp:Rep9qgwaiaoaqcep:Rep9oaqpxebbbebbbebbbebbbp9op9qp;6ep;Meavp;Keczp:ReaiaDarp:Uep;6ep;Meavp;Kealp9op9qgipmwDKYqk8AExm35Ps8E8FpkbbabawaipmbezHdiOAlvCXorQLpkbbabcafhbadclfgdae6mbkkk9teiucbcbydj:G:cjbgeabcifc98GfgbBdj:G:cjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaikkxebcj:Gdklz:zbb",t=new Uint8Array([0,97,115,109,1,0,0,0,1,4,1,96,0,0,3,3,2,0,0,5,3,1,0,1,12,1,0,10,22,2,12,0,65,0,65,0,65,0,252,10,0,0,11,7,0,65,0,253,15,26,11]),a=new Uint8Array([32,0,65,2,1,106,34,33,3,128,11,4,13,64,6,253,10,7,15,116,127,5,8,12,40,16,19,54,20,9,27,255,113,17,42,67,24,23,146,148,18,14,22,45,70,69,56,114,101,21,25,63,75,136,108,28,118,29,73,115]);if(typeof WebAssembly!="object")return{supported:!1};var n=WebAssembly.validate(t)?c(e):c(i),s,r=WebAssembly.instantiate(n,{}).then(function(l){s=l.instance,s.exports.__wasm_call_ctors()});function c(l){for(var y=new Uint8Array(l.length),_=0;_<l.length;++_){var x=l.charCodeAt(_);y[_]=x>96?x-97:x>64?x-39:x+4}for(var M=0,_=0;_<l.length;++_)y[M++]=y[_]<60?a[y[_]]:(y[_]-60)*64+y[++_];return y.buffer.slice(0,M)}function o(l,y,_,x,M,w,v){var S=l.exports.sbrk,E=x+3&-4,R=S(E*M),I=S(w.length),N=new Uint8Array(l.exports.memory.buffer);N.set(w,I);var C=y(R,x,M,I,w.length);if(C==0&&v&&v(R,E,M),_.set(N.subarray(R,R+x*M)),S(R-S(0)),C!=0)throw new Error("Malformed buffer data: "+C)}var h={NONE:"",OCTAHEDRAL:"meshopt_decodeFilterOct",QUATERNION:"meshopt_decodeFilterQuat",EXPONENTIAL:"meshopt_decodeFilterExp",COLOR:"meshopt_decodeFilterColor"},d={ATTRIBUTES:"meshopt_decodeVertexBuffer",TRIANGLES:"meshopt_decodeIndexBuffer",INDICES:"meshopt_decodeIndexSequence"},b=[],m=0;function u(l){var y={object:new Worker(l),pending:0,requests:{}};return y.object.onmessage=function(_){var x=_.data;y.pending-=x.count,y.requests[x.id][x.action](x.value),delete y.requests[x.id]},y}function p(l){for(var y="self.ready = WebAssembly.instantiate(new Uint8Array(["+new Uint8Array(n)+"]), {}).then(function(result) { result.instance.exports.__wasm_call_ctors(); return result.instance; });self.onmessage = "+f.name+";"+o.toString()+f.toString(),_=new Blob([y],{type:"text/javascript"}),x=URL.createObjectURL(_),M=b.length;M<l;++M)b[M]=u(x);for(var M=l;M<b.length;++M)b[M].object.postMessage({});b.length=l,URL.revokeObjectURL(x)}function g(l,y,_,x,M){for(var w=b[0],v=1;v<b.length;++v)b[v].pending<w.pending&&(w=b[v]);return new Promise(function(S,E){var R=new Uint8Array(_),I=++m;w.pending+=l,w.requests[I]={resolve:S,reject:E},w.object.postMessage({id:I,count:l,size:y,source:R,mode:x,filter:M},[R.buffer])})}function f(l){var y=l.data;self.ready.then(function(_){if(!y.id)return self.close();try{var x=new Uint8Array(y.count*y.size);o(_,_.exports[y.mode],x,y.count,y.size,y.source,_.exports[y.filter]),self.postMessage({id:y.id,count:y.count,action:"resolve",value:x},[x.buffer])}catch(M){self.postMessage({id:y.id,count:y.count,action:"reject",value:M})}})}return{ready:r,supported:!0,useWorkers:function(l){p(l)},decodeVertexBuffer:function(l,y,_,x,M){o(s,s.exports.meshopt_decodeVertexBuffer,l,y,_,x,s.exports[h[M]])},decodeIndexBuffer:function(l,y,_,x){o(s,s.exports.meshopt_decodeIndexBuffer,l,y,_,x)},decodeIndexSequence:function(l,y,_,x){o(s,s.exports.meshopt_decodeIndexSequence,l,y,_,x)},decodeGltfBuffer:function(l,y,_,x,M,w){o(s,s.exports[d[M]],l,y,_,x,s.exports[h[w]])},decodeGltfBufferAsync:function(l,y,_,x,M){return b.length>0?g(l,y,_,d[x],h[M]):r.then(function(){var w=new Uint8Array(l*y);return o(s,s.exports[d[x]],w,l,y,_,s.exports[h[M]]),w})}}})();var h1=(function(){var i="b9H79Tebbbe;veC9Geueu9Geub9Gbb9Gsuuuuuuuuuuuu99uueu9Gvuuuuub9Gruuuuuuub9Gouuuuuue999Gvuuuuueu9Gzuuuuuuuuuuu99uuuub9Gquuuuuuu99uueu9GPuuuuuuuuuuu99uueu9Gquuuuuuuu99ueu9Gruuuuuu99eu9Gwuuuuuu99ueu9Giuuue999GDuuuuuuuuueu9Gkuuuuuuuu99uub9Gluuuueu9Gluuuub9Giuuueui3EdilvorlwDiqkrxmPszdHObAAbeAlve9Weiiviebeoweuecj:Gdkr:Sdmo9TW9T9VV95dbH9F9F939H79T9F9J9H229F9Jt9VV7bbz9TW79O9V9Wt9F79P9T9W29P9M95bw8E9TW79O9V9Wt9F79P9T9W29P9M959x9Pt9OcttV9P9I91tW7bD8A9TW79O9V9Wt9F79P9T9W29P9M959x9Pt9O9v9W9K9HtWbqQ9TW79O9V9Wt9F79P9T9W29P9M959t29V9W9W95bkX9TW79O9V9Wt9F79P9T9W29P9M959qV919UWbmQ9TW79O9V9Wt9F79P9T9W29P9M959q9V9P9Ut7bPX9TW79O9V9Wt9F79P9T9W29P9M959t9J9H2WbsP9TW79O9V9Wt9FVW9TW79Obza9TW79O9V9Wt9F9V9Wt9P9T9P96W9wWVtW94SWt9J9O9sW9T9H9WbA59TW79O9V9Wt9F9NW9UWV9HtW9q9V79Pt9P9V9U9sW9T9H9WbCl79IV9RbXDwebcekdKYq:p:1dElbzOk:Q:tekYue99iuQ99eui99Due99xue9:w998Jjjjjbcj;sb9Rgs8Kjjjjbcbhzasc:Cefcbc;Kbz:xjjjb8AdnabaeSmbabaeadcdtz:wjjjb8AkdnamcdGTmbalcrfci4cbyd;y:L:cjbHjjjjbbhHasc:Cefasyd;8egecdtfaHBdbasaecefBd;8ecbhlcbhednadTmbabheadhOinaHaeydbci4fcb86bbaeclfheaOcufgOmbkcbhlabheadhOinaHaeydbgAci4fgCaCRbbgCceaAcrGgAtV86bbaCcu7aA4ceGalfhlaeclfheaOcufgOmbkcualcdtalcFFFFi0Ehekaecbyd;y:L:cjbHjjjjbbhzasc:Cefasyd;8egecdtfazBdbasaecefBd;8ealcd4alfhOcehHinaHgecethHaeaO6mbkcbhXcuaecdtgOaecFFFFi0Ecbyd;y:L:cjbHjjjjbbhHasc:Cefasyd;8egAcdtfaHBdbasaAcefBd;8eaHcFeaOz:xjjjbhQdnadTmbaecufhLcbhKindndnaQabaKcdtfgYydbgAc:v;t;h;Ev2aLGgOcdtfgCydbgHcuSmbceheinazaHcdtfydbaASmdaOaefhHaecefheaQaHaLGgOcdtfgCydbgHcu9hmbkkazaXcdtfaABdbaCaXBdbaXhHaXcefhXkaYaHBdbaKcefgKad9hmbkkaQcbyd;C:L:cjbH:bjjjbbasasyd;8ecufBd;8ekcbh8AcualcefgecdtaecFFFFi0Ecbyd;y:L:cjbHjjjjbbhKasc:Cefasyd;8egecdtfaKBdbasaKBdNeasaecefBd;8ecuadcitadcFFFFe0Ecbyd;y:L:cjbHjjjjbbhEasc:Cefasyd;8egecdtfaEBdbasaEBd:yeasaecefBd;8eascNefabadalcbz:cjjjbcualcdtgealcFFFFi0Eg3cbyd;y:L:cjbHjjjjbbhHasc:Cefasyd;8egOcdtfaHBdbasaOcefBd;8ea3cbyd;y:L:cjbHjjjjbbhXasc:Cefasyd;8egOcdtfaXBdbasaOcefBd;8eaHaXaialavazasc:Cefz:djjjbalcbyd;y:L:cjbHjjjjbbh5asc:Cefasyd;8egOcdtfa5BdbasaOcefBd;8ea3cbyd;y:L:cjbHjjjjbbhOasc:Cefasyd;8egAcdtfaOBdbasaAcefBd;8ea3cbyd;y:L:cjbHjjjjbbhAasc:Cefasyd;8egCcdtfaABdbasaCcefBd;8eaOcFeaez:xjjjbh8EaAcFeaez:xjjjbh8FdnalTmbindnaKa8AgAcefg8AcdtfydbgCaKaAcdtgefydbgOSmbaCaO9RhYaEaOcitfhaa8Faefhha8EaefhLcbhCindndnaaaCcitfydbgQaA9hmbaLaABdbahaABdbxekdnaKaQcdtggfgeclfydbgOaeydbgeSmbaOae9RhOaEaecitfheinaeydbaASmdaecwfheaOcufgOmbkka8FagfgeaAaQaeydbcuSEBdbaLaQaAaLydbcuSEBdbkaCcefgCaY9hmbkka8Aal9hmbkaHhOaXhAa8EhQa8FhCcbheindndnaeaOydbgL9hmbdnaeaAydbgL9hmbaQydbhLdnaCydbgYcu9hmbaLcu9hmba5aefcb86bbxikdnaYcuSmbaLcuSmbaeaYSmbaHaYcdtfydbaHaLcdtfydb9hmba5aefcd86bbxika5aefhadnaeaYSmbaeaLSmbaace86bbxikaacv86bbxdkdnaeaXaLcdtgYfydb9hmbdnaCydbgacuSmbaeaaSmbaQydbggcuSmbaeagSmba8FaYfydbghcuSmbahaLSmba8EaYfydbgYcuSmbaYaLSmbaHaacdtfydbgLaHaYcdtfydb9hmbaLaHagcdtfydbgYSmbaYaHahcdtfydb9hmba5aefcd86bbxika5aefcv86bbxdka5aefcv86bbxeka5aefa5aLfRbb86bbkaOclfhOaAclfhAaQclfhQaCclfhCalaecefge9hmbkdnamcaGTmbcbh8Jindndna5a8Jfg8KRbbg8Lc9:fPlbeebekdndndnaHa8Jcdtfydbgea8J9hmbcbhYcbh8MaqTmednazTmbcbh8Ma8JheinaqazaecdtgefydbfRbbce4a8MVceGh8MaXaefydbgea8J9hmbxikkcbh8Ma8JheinaqaefRbbce4a8MVceGh8MaXaecdtfydbgea8J9hmbxdkka5aefRbbhexeka8JheindnaKaecdtg8AfgeclfydbgOaeydbgeSmbaOae9RhgaEaecitfhhaHa8AfhacbhLinahaLcitfydbgQhednindnaKaecdtgCfgeclfydbgOaeydbgeSmbaOae9RhOaEaecitfheaaydbhAdninaHaeydbcdtfydbaASmeaecwfheaOcufgOTmdxbkkcbhexdkaXaCfydbgeaQ9hmbkcehekaYaeVhYaLcefgLag9hmbkkaXa8Afydbgea8J9hmbka8LclciaYceGEa8MEheka8Kae86bbka8Jcefg8Jal9hmbkkdnaqTmbdndnazTmbazheaHhOalhAindnaqaeydbfRbbceGTmba5aOydbfcv86bbkaeclfheaOclfhOaAcufgAmbxdkkaqheaHhOalhAindnaeRbbceGTmba5aOydbfcv86bbkaecefheaOclfhOaAcufgAmbkkaHhealhAa5hOindna5aeydbfRbbcv9hmbaOcv86bbkaeclfheaOcefhOaAcufgAmbkkamceGTmba5healhOindndnaeRbbcufPlbeebekaecv86bbkaecefheaOcufgOmbkkcbh8Ncualcx2alc;v:Q;v:Qe0Ecbyd;y:L:cjbHjjjjbbh8Kasc:Cefasyd;8egecdtfa8KBdbasaecefBd;8eascbBd:qeas9cb83i1ea8Kaialavazasc1efz:ejjjbhydndnaDmbcbh8PcbhaxekcbhaawhecbhOindnaeIdbJbbbb9ETmbasaacdtfaOBdbaacefhakaeclfheaDaOcefgO9hmbkcuaaal2gecdtaecFFFFi0Ecbyd;y:L:cjbHjjjjbbh8Pasc:Cefasyd;8egecdtfa8PBdbasaecefBd;8ealTmbdnaambcbhaxekarcd4hgdnazTmbaacdthhcbhLa8PhYinaoazaLcdtfydbag2cdtfhQasheaYhOaahAinaOaQaeydbcdtgCfIdbawaCfIdbNUdbaeclfheaOclfhOaAcufgAmbkaYahfhYaLcefgLal9hmbxdkkaacdthhcbhLa8PhYinaoaLag2cdtfhQasheaYhOaahAinaOaQaeydbcdtgCfIdbawaCfIdbNUdbaeclfheaOclfhOaAcufgAmbkaYahfhYaLcefgLal9hmbkkcualc8S2gOalc;D;O;f8U0EgCcbyd;y:L:cjbHjjjjbbheasc:Cefasyd;8egAcdtfaeBdbasaAcefBd;8eaecbaOz:xjjjbhIcbh8RcbhgdnaaTmbcbh8NaCcbyd;y:L:cjbHjjjjbbhgasc:Cefasyd;8egecdtfagBdbasaecefBd;8eagcbaOz:xjjjb8Acuaaal2gecltgOaecFFFFb0Ecbyd;y:L:cjbHjjjjbbh8Rasc:Cefasyd;8egecdtfa8RBdbasaecefBd;8ea8RcbaOz:xjjjb8AamcjjjjdGTmbcualcltgealcFFFFb0Ecbyd;y:L:cjbHjjjjbbh8Nasc:Cefasyd;8egOcdtfa8NBdbasaOcefBd;8ea8Ncbaez:xjjjb8AkdnadTmbcbhQabhOina8KaOclfydbgLcx2fgeIdba8KaOydbgYcx2fgAIdbg8S:tgRa8KaOcwfydbghcx2fgCIdlaAIdlg8U:tg8VNaeIdla8U:tg8WaCIdba8S:tg8XN:tg8Ya8YNa8WaCIdwaAIdwg8Z:tg80NaeIdwa8Z:tg8Wa8VN:tg81a81Na8Wa8XNaRa80N:tg80a80NMMg8V:rhBa8Yh8Xa80h8Wa81hRdna8VJbbbb9EgATmba8YaB:vh8Xa80aB:vh8Wa81aB:vhRkaIaHaYcdtfydbgCc8S2fgeaRaB:rg8VaRNNg83aeIdbMUdbaea8Wa8Va8WNgUNg85aeIdlMUdlaea8Xa8Va8XNg86Ng87aeIdwMUdwaeaRaUNgUaeIdxMUdxaea86aRNg88aeIdzMUdzaea8Wa86Ng89aeIdCMUdCaeaRa8Va8Xa8ZNaRa8SNa8Ua8WNMM:mg8:Ng86NgRaeIdKMUdKaea8Wa86Ng8WaeId3MUd3aea8Xa86Ng8XaeIdaMUdaaea86a8:Ng86aeId8KMUd8Kaea8VaeIdyMUdyaIaHaLcdtfydbgLc8S2fgea83aeIdbMUdbaea85aeIdlMUdlaea87aeIdwMUdwaeaUaeIdxMUdxaea88aeIdzMUdzaea89aeIdCMUdCaeaRaeIdKMUdKaea8WaeId3MUd3aea8XaeIdaMUdaaea86aeId8KMUd8Kaea8VaeIdyMUdyaIaHahcdtfydbgYc8S2fgea83aeIdbMUdbaea85aeIdlMUdlaea87aeIdwMUdwaeaUaeIdxMUdxaea88aeIdzMUdzaea89aeIdCMUdCaeaRaeIdKMUdKaea8WaeId3MUd3aea8XaeIdaMUdaaea86aeId8KMUd8Kaea8VaeIdyMUdydna8NTmbdnaATmba8YaB:vh8Ya80aB:vh80a81aB:vh81ka8NaCcltfgeaBJbbbZNgRa80Ng8VaeIdlMUdlaeaRa8YNg8WaeIdwMUdwaeaRa81Ng8XaeIdbMUdbaeaRa8S:ma81Na8Ua80N:ta8Za8YN:tNgRaeIdxMUdxa8NaLcltfgea8VaeIdlMUdlaea8WaeIdwMUdwaea8XaeIdbMUdbaeaRaeIdxMUdxa8NaYcltfgea8VaeIdlMUdlaea8WaeIdwMUdwaea8XaeIdbMUdbaeaRaeIdxMUdxkaOcxfhOaQcifgQad6mbkkdnalTmbJq;x8J88J;n;m;m89J:v:;;w8ZamczGEamc;abGEh80cbhOaHhCazhQaIhea8KhAindnaOaCydb9hmbaOhLdnazTmbaQydbhLka80hRdnaqTmbJbbjZa80aqaLfRbbclGEhRkaecxfgLaLIdbJbbbbMUdbaeczfgLaLIdbJbbbbMUdbaecCfgLaLIdbJbbbbMUdbaeaRaecyfgLIdbg8YNgRaeIdbMUdbaeclfgYaRaYIdbMUdbaecwfgYaRaYIdbMUdbaecKfgYaYIdbaAIdbg8WaRN:tUdbaAcwfIdbh8Vaec3fgYaYIdbaRaAclfIdbg8XN:tUdbaecafgYaYIdbaRa8VN:tUdbaec8KfgYIdbh81aLa8YaRMUdbaYa81aRa8Va8VNa8Wa8WNa8Xa8XNMMNMUdbkaCclfhCaQclfhQaec8SfheaAcxfhAalaOcefgO9hmbkkdnadTmbcbh8AabhLinaba8AcdtfhYcbheindna5aLaefydbgCfRbbgOTmba5aYaec:G:G:cjbfydbcdtfydbgQfRbbcFeGgATmbdnaOclSghmbaOci6mbaAclSmbaAcd0mekdnaOcd0mba8EaCcdtfydbaQ9hmekdnaAcd0mba8FaQcdtfydbaC9hmekdndnahmbaAcl9hmekaOciSmeaAciSmekJbbbZJbbbZJbbacaAcdSEaOcdSEhUdna8KaYaec:K:G:cjbfydbcdtfydbcx2fgOIdwa8KaCcx2fgAIdwg86:tg8Sa8KaQcx2fghIdwa86:tg8Xa8XNahIdbaAIdbg8U:tg80a80NahIdlaAIdlg8Z:tg8Va8VNMMg81Na8Xa8Sa8XNaOIdba8U:tg83a80Na8VaOIdla8Z:tg85NMMg8WN:tg8Ya8YNa83a81Na80a8WN:tgRaRNa85a81Na8Va8WN:tg8Wa8WNMMgBJbbbb9ETmba8YaB:rgB:vh8Ya8WaB:vh8WaRaB:vhRkaUa81:rNgBa8Ya86NaRa8UNa8Za8WNMM:mg81Ng87a81Nh88a80a85Na8Va83N:tg81a81Na8Va8SNa8Xa85N:tg8Va8VNa8Xa83Na80a8SN:tg8Xa8XNMMg83:rh80a8Ya87Nh85a8Wa87Nh89aRa87Nh87a8WaBa8YNg8SNh8:a8SaRNhZaRaBa8WNgnNhca8Ya8SNh8Ya8WanNh8WaRaBaRNNh8Sdna83Jbbbb9ETmba81a80:vh81a8Xa80:vh8Xa8Va80:vh8VkaIaHaCcdtfydbc8S2fgOaOIdba8Sa8VaUa80:rNgRa8VNNMg80MUdbaOa8Wa8XaRa8XNg8SNMg83aOIdlMUdlaOa8Ya81aRa81Ng8WNMg8YaOIdwMUdwaOaca8Va8SNMg8SaOIdxMUdxaOaZa8Wa8VNMgUaOIdzMUdzaOa8:a8Xa8WNMg8WaOIdCMUdCaOa87a8VaRa81a86Na8Va8UNa8Za8XNMMg86:mNgRNMg8VaOIdKMUdKaOa89a8XaRNMg8XaOId3MUd3aOa85a81aRNMg81aOIdaMUdaaOa88a86aRN:tgRaOId8KMUd8KaOaBaOIdyMUdyaIaHaQcdtfydbc8S2fgOa80aOIdbMUdbaOa83aOIdlMUdlaOa8YaOIdwMUdwaOa8SaOIdxMUdxaOaUaOIdzMUdzaOa8WaOIdCMUdCaOa8VaOIdKMUdKaOa8XaOId3MUd3aOa81aOIdaMUdaaOaRaOId8KMUd8KaOaBaOIdyMUdykaeclfgecx9hmbkaLcxfhLa8Acifg8Aad6mbkkdnamcjeGTmbalTmbcbh9cindnaKa9cgecdtgOfydbghaKaecefg9ccdtfydbg8M9pmba8Kaecx2fhDaIaHaOfydbgCc8S2fh8AindnaHaEahcitfgeydbgLcdtfydbg8JaC0mbaeydlh8LcuhAaLheindnaKaecdtgYfgeclfydbgOaeydbgeSmbaOae9RhOaEaecitfheindnaHaeydbcdtfydbaC9hmbaAcu9hhQaLhAaQmbaeclfydbhAkaecwfheaOcufgOmbkkaXaYfydbgeaL9hmbkaAaLSmbaAcuSmba8KaLcx2fgeIdbaDIdbg81:tgRa8Ka8Lcx2fgOIdlaDIdlg80:tg8XNaeIdla80:tg8VaOIdba81:tg8YN:tg86a8KaAcx2fgAIdba81:tg8Za8VNaAIdla80:tg83aRN:tg8SNa8VaOIdwaDIdwgB:tg8UNaeIdwaB:tg8Wa8XN:tg85a83a8WNaAIdwaB:tg87a8VN:tgUNa8Wa8YNaRa8UN:tg88a87aRNa8Za8WN:tg89NMMa86a86Na85a85Na88a88NMM:rJ:A:z9z:;Na8Sa8SNaUaUNa89a89NMM:rN9Gmbdna8Ua8Wa8WNaRaRNa8Va8VNMMg8SNa8Wa8Ua8WNa8YaRNa8Va8XNMMg86N:tg8Ua8UNa8Ya8SNaRa86N:tg8Ya8YNa8Xa8SNa8Va86N:tg86a86NMMg8XJbbbb9ETmba8Ua8X:rg8X:vh8Ua86a8X:vh86a8Ya8X:vh8Yka8S:rg8Xa8UaBNa8Ya81Na80a86NMM:mgUNg85aUNhUa8Ua85Nh88a86a85Nh89a8Ya85Nh8:a86a8Xa8UNg85NhZa85a8YNhna8Ya8Xa86NgcNhJa8Ua85Nh8Ua86acNh86a8Ya8Xa8YNNh85dna87a8SNa8Wa87a8WNa8ZaRNa8Va83NMMg8YN:tg8Wa8WNa8Za8SNaRa8YN:tgRaRNa83a8SNa8Va8YN:tg8Va8VNMMg8YJbbbb9ETmba8Wa8Y:rg8Y:vh8Wa8Va8Y:vh8VaRa8Y:vhRka8Aa8AIdba85aRa8XaRNNMg8SMUdba8Aa86a8Va8Xa8VNg8ZNMg86a8AIdlMUdla8Aa8Ua8Wa8Xa8WNg8YNMg8Ua8AIdwMUdwa8AaJaRa8ZNMg8Za8AIdxMUdxa8Aana8YaRNMg83a8AIdzMUdza8AaZa8Va8YNMg85a8AIdCMUdCa8Aa8:aRa8Xa8WaBNaRa81Na80a8VNMMg81:mNg8YNMgRa8AIdKMUdKa8Aa89a8Va8YNMg8Va8AId3MUd3a8Aa88a8Wa8YNMg8Wa8AIdaMUdaa8AaUa81a8YN:tg8Ya8AId8KMUd8Ka8Aa8Xa8XMg8Xa8AIdyMUdyaIa8Jc8S2fgea8SaeIdbMUdbaea86aeIdlMUdlaea8UaeIdwMUdwaea8ZaeIdxMUdxaea83aeIdzMUdzaea85aeIdCMUdCaeaRaeIdKMUdKaea8VaeId3MUd3aea8WaeIdaMUdaaea8YaeId8KMUd8Kaea8XaeIdyMUdykahcefgha8M9hmbkka9cal9hmbkkdnadTmbaaTmbcbhYinJbbbbh80a8KabaYcdtfgeclfydbgLcx2fgOIdwa8Kaeydbghcx2fgAIdwg8Z:tg8Va8VNaOIdbaAIdbg83:tg8Wa8WNaOIdlaAIdlg85:tg8Xa8XNMMg8Sa8Kaecwfydbg8Acx2fgeIdwa8Z:tg8YNa8Va8YNa8WaeIdba83:tg81Na8XaeIdla85:tgBNMMgRa8VN:tJbbbbJbbjZa8Sa8Ya8YNa81a81NaBaBNMMg8UNaRaRN:tg86:va86Jbbbb9BEg86Nh88a8Ua8VNaRa8YN:ta86Nh89a8SaBNaRa8XN:ta86Nh8:a8Ua8XNaRaBN:ta86NhZa8Sa81NaRa8WN:ta86Nhna8Ua8WNaRa81N:ta86Nhca8WaBNa8Xa81N:tgRaRNa8Xa8YNa8VaBN:tgRaRNa8Va81Na8Wa8YN:tgRaRNMM:rJbbbZNhRa8Pahaa2g8JcdtfhOa8Pa8Aaa2g8McdtfhAa8PaLaa2gDcdtfhCa8Z:mhJa85:mh9ea83:mhTascjdfheaahQJbbbbhBJbbbbh86Jbbbbh8SJbbbbh8UJbbbbh8ZJbbbbh83Jbbbbh85Jbbbbh87JbbbbhUinaecwfaRa89aCIdbaOIdbg8Y:tg8XNa88aAIdba8Y:tg81NMg8VNUdbaeclfaRaZa8XNa8:a81NMg8WNUdbaeaRaca8XNana81NMg8XNUdbaecxfaRaJa8VNa9ea8WNa8YaTa8XNMMMg8YNUdbaRa8Va8WNNa8ZMh8ZaRa8Va8XNNa8UMh8UaRa8Wa8XNNa8SMh8SaRa8Ya8YNNaUMhUaRa8Va8YNNa87Mh87aRa8Wa8YNNa85Mh85aRa8Xa8YNNa83Mh83aRa8Va8VNNa86Mh86aRa8Wa8WNNaBMhBaRa8Xa8XNNa80Mh80aOclfhOaCclfhCaAclfhAaeczfheaQcufgQmbkagahc8S2fgea80aeIdbMUdbaeaBaeIdlMUdlaea86aeIdwMUdwaea8SaeIdxMUdxaea8UaeIdzMUdzaea8ZaeIdCMUdCaea83aeIdKMUdKaea85aeId3MUd3aea87aeIdaMUdaaeaUaeId8KMUd8KaeaRaeIdyMUdyagaLc8S2fgea80aeIdbMUdbaeaBaeIdlMUdlaea86aeIdwMUdwaea8SaeIdxMUdxaea8UaeIdzMUdzaea8ZaeIdCMUdCaea83aeIdKMUdKaea85aeId3MUd3aea87aeIdaMUdaaeaUaeId8KMUd8KaeaRaeIdyMUdyaga8Ac8S2fgea80aeIdbMUdbaeaBaeIdlMUdlaea86aeIdwMUdwaea8SaeIdxMUdxaea8UaeIdzMUdzaea8ZaeIdCMUdCaea83aeIdKMUdKaea85aeId3MUd3aea87aeIdaMUdaaeaUaeId8KMUd8KaeaRaeIdyMUdya8Ra8JcltfhLcbhOaahCinaLaOfgeascjdfaOfgAIdbaeIdbMUdbaeclfgQaAclfIdbaQIdbMUdbaecwfgQaAcwfIdbaQIdbMUdbaecxfgeaAcxfIdbaeIdbMUdbaOczfhOaCcufgCmbka8RaDcltfhLcbhOaahCinaLaOfgeascjdfaOfgAIdbaeIdbMUdbaeclfgQaAclfIdbaQIdbMUdbaecwfgQaAcwfIdbaQIdbMUdbaecxfgeaAcxfIdbaeIdbMUdbaOczfhOaCcufgCmbka8Ra8McltfhLcbhOaahCinaLaOfgeascjdfaOfgAIdbaeIdbMUdbaeclfgQaAclfIdbaQIdbMUdbaecwfgQaAcwfIdbaQIdbMUdbaecxfgeaAcxfIdbaeIdbMUdbaOczfhOaCcufgCmbkaYcifgYad6mbkkcbhAdndnamcwGgSmbJbbbbh86cbh9hcbh9icbh6xekcbh9ha3cbyd;y:L:cjbHjjjjbbh6asc:Cefasyd;8egecdtfa6BdbasaecefBd;8ecua6alabadaHz:fjjjbgCcltaCcjjjjiGEcbyd;y:L:cjbHjjjjbbh9iasc:Cefasyd;8egecdtfa9iBdbasaecefBd;8ea9iaCa6a8Kalz:gjjjbJFFuuh86aCTmba9iheaChOinaeIdbgRa86a86aR9EEh86aeclfheaOcufgOmbkaCh9hkdnalTmbaKclfheaKydbhCa5hOalhQcbhAincbaeydbgLaC9RaORbbcpeGEaAfhAaOcefhOaeclfheaLhCaQcufgQmbkaAce4hAkcuadaA9Rcifg9kcx2a9kc;v:Q;v:Qe0Ecbyd;y:L:cjbHjjjjbbh0asc:Cefasyd;8egecdtfa0BdbasaecefBd;8ecua9kcdta9kcFFFFi0Ecbyd;y:L:cjbHjjjjbbh9masc:Cefasyd;8egecdtfa9mBdbasaecefBd;8ea3cbyd;y:L:cjbHjjjjbbh9nasc:Cefasyd;8egecdtfa9nBdbasaecefBd;8ealcbyd;y:L:cjbHjjjjbbh9oasc:Cefasyd;8egecdtfa9oBdbasaecefBd;8eaxaxNayJbbjZamclGEg9pa9pN:vh87JbbbbhUdnadak9nmbdna9kci6mbamcjdGh9qaaclth9ra0cwfh9sJbbbbh85JbbbbhUinascNefabadalaHz:cjjjbabh8Acbh3cbh9tinaba9tcdtfh8McbheindnaHa8AaefydbgAcdtghfydbgCaHa8Maec:W:G:cjbfydbcdtfydbgOcdtg8JfydbgQSmba5aOfRbbgYco2a5aAfRbbgLfRb;a:G:cjbg8LaLco2aYfgDRb;a:G:cjbg9cVcFeGTmbdnaQaC9nmbaDRb;W:G:cjbcFeGmekdnaLcufcFeGce0mbaYTmba8EahfydbaO9hmekdnaLTmbaYcufcFeGce0mba8Fa8JfydbaA9hmeka0a3cx2fgCaOaAa9ccFeGgQEBdlaCaAaOaQEBdbaCaQa8LGcb9hBdwa3cefh3kaeclfgecx9hmbkdna9tcifg9tad9pmba8Acxfh8Aa3cifa9k9nmekka3TmdcbhDinaIaHa0aDcx2fghydbgLcdtgCfydbg8Jc8S2fgeIdwa8KahydlgYcx2fgOIdwg8WNaeIdzaOIdbg8XNaeIdaMgRaRMMa8WNaeIdlaOIdlg8YNaeIdCa8WNaeId3MgRaRMMa8YNaeIdba8XNaeIdxa8YNaeIdKMgRaRMMa8XNaeId8KMMM:lhRJbbbbJbbjZaeIdyg8V:va8VJbbbb9BEh8Vdndnahydwg8MmbJFFuuhBxekJbbbbJbbjZaIaHaYcdtfydbc8S2fgeIdyg81:va81Jbbbb9BEaeIdwa8KaLcx2fgOIdwg81NaeIdzaOIdbg80NaeIdaMgBaBMMa81NaeIdlaOIdlgBNaeIdCa81NaeId3Mg81a81MMaBNaeIdba80NaeIdxaBNaeIdKMg81a81MMa80NaeId8KMMM:lNhBka8VaRNh80dnaaTmbagaLc8S2fgAIdwa8WNaAIdza8XNaAIdaMgRaRMMa8WNaAIdla8YNaAIdCa8WNaAId3MgRaRMMa8YNaAIdba8XNaAIdxa8YNaAIdKMgRaRMMa8XNaAId8KMMMhRa8PaYaa2gQcdtfhOa8RaLaa2g8AcltfheaAIdyh81aahAinaOIdbg8Va8Va81NaecxfIdba8WaecwfIdbNa8XaeIdbNa8YaeclfIdbNMMMg8Va8VM:tNaRMhRaOclfhOaeczfheaAcufgAmbkaR:lgRa81aRa819DEaRa9qEh8Sdndna8MmbJbbbbhRxekagaYc8S2fgAIdwa8KaLcx2fgeIdwg8WNaAIdzaeIdbg8XNaAIdaMgRaRMMa8WNaAIdlaeIdlg8YNaAIdCa8WNaAId3MgRaRMMa8YNaAIdba8XNaAIdxa8YNaAIdKMgRaRMMa8XNaAId8KMMMhRa8Pa8AcdtfhOa8RaQcltfheaAIdyh81aahAinaOIdbg8Va8Va81NaecxfIdba8WaecwfIdbNa8XaeIdbNa8YaeclfIdbNMMMg8Va8VM:tNaRMhRaOclfhOaeczfheaAcufgAmbkaR:lgRa81aRa819DEaRa9qEhRka80a8SMh80aBaRMhBdndndna5aLfRbbc9:fPibeedkdna8Fa8Ea8EaCfydbaYSEaXaCfydbgQcdtfydbgCcu9hmbaXaYcdtfydbhCkagaQc8S2fgAIdwa8KaCcx2fgeIdwg8WNaAIdzaeIdbg8XNaAIdaMgRaRMMa8WNaAIdlaeIdlg8YNaAIdCa8WNaAId3MgRaRMMa8YNaAIdba8XNaAIdxa8YNaAIdKMgRaRMMa8XNaAId8KMMMhRa8PaCaa2g8AcdtfhOa8RaQaa2g8JcltfheaAIdyh81aahAinaOIdbg8Va8Va81NaecxfIdba8WaecwfIdbNa8XaeIdbNa8YaeclfIdbNMMMg8Va8VM:tNaRMhRaOclfhOaeczfheaAcufgAmbkaR:lgRa81aRa819DEaRa9qEh8Sdndna8MmbJbbbbhRxekagaCc8S2fgAIdwa8KaQcx2fgeIdwg8WNaAIdzaeIdbg8XNaAIdaMgRaRMMa8WNaAIdlaeIdlg8YNaAIdCa8WNaAId3MgRaRMMa8YNaAIdba8XNaAIdxa8YNaAIdKMgRaRMMa8XNaAId8KMMMhRa8Pa8JcdtfhOa8Ra8AcltfheaAIdyh81aahAinaOIdbg8Va8Va81NaecxfIdba8WaecwfIdbNa8XaeIdbNa8YaeclfIdbNMMMg8Va8VM:tNaRMhRaOclfhOaeczfheaAcufgAmbkaR:lgRa81aRa819DEaRa9qEhRka80a8SMh80aBaRMhBxdkaXaCfydbgCaLSmbaHaYcdtfydbh8Aindndna8EaCcdtgQfydbgecuSmbaHaecdtfydba8ASmekdna8FaQfydbgecuSmbaHaecdtfydba8ASmekaYhekagaCc8S2fgAIdwa8Kaecx2fgOIdwg8WNaAIdzaOIdbg8XNaAIdaMgRaRMMa8WNaAIdlaOIdlg8YNaAIdCa8WNaAId3MgRaRMMa8YNaAIdba8XNaAIdxa8YNaAIdKMgRaRMMa8XNaAId8KMMMhRa8Paeaa2cdtfhOa8RaCaa2cltfheaAIdyh81aahAinaOIdbg8Va8Va81NaecxfIdba8WaecwfIdbNa8XaeIdbNa8YaeclfIdbNMMMg8Va8VM:tNaRMhRaOclfhOaeczfheaAcufgAmbka80aR:lgRa81aRa819DEaRa9qEMh80aXaQfydbgCaL9hmbkkdna5aYfRbbgeciSmbaecl9hmeka8MTmbaXaYcdtfydbgCaYSmbindndna8EaCcdtgQfydbgecuSmbaHaecdtfydba8JSmekdna8FaQfydbgecuSmbaHaecdtfydba8JSmekaLhekagaCc8S2fgAIdwa8Kaecx2fgOIdwg8WNaAIdzaOIdbg8XNaAIdaMgRaRMMa8WNaAIdlaOIdlg8YNaAIdCa8WNaAId3MgRaRMMa8YNaAIdba8XNaAIdxa8YNaAIdKMgRaRMMa8XNaAId8KMMMhRa8Paeaa2cdtfhOa8RaCaa2cltfheaAIdyh81aahAinaOIdbg8Va8Va81NaecxfIdba8WaecwfIdbNa8XaeIdbNa8YaeclfIdbNMMMg8Va8VM:tNaRMhRaOclfhOaeczfheaAcufgAmbkaBaR:lgRa81aRa819DEaRa9qEMhBaXaQfydbgCaY9hmbkkahaBa80aBa809DgeEUdwahaLaYaea8Mcb9hGgeEBdlahaYaLaeEBdbaDcefgDa39hmbkascjdfcbcj;qbz:xjjjb8Aa9shea3hOinascjdfaeydbcA4cF8FGgAcFAaAcFA6EcdtfgAaAydbcefBdbaecxfheaOcufgOmbkcbhecbhOinascjdfaefgAydbhCaAaOBdbaCaOfhOaeclfgecj;qb9hmbkcbhea9shOinascjdfaOydbcA4cF8FGgAcFAaAcFA6EcdtfgAaAydbgAcefBdba9maAcdtfaeBdbaOcxfhOa3aecefge9hmbkadak9RgAci9Uh9udnalTmbcbhea9nhOinaOaeBdbaOclfhOalaecefge9hmbkkcbh9va9ocbalz:xjjjbh9caAcO9Uh9wa9uce4h9tcbh8Lcbh8Mdnina0a9ma8Mcdtfydbcx2fg8JIdwgRa879Emea8La9u9pmeJFFuuh8Vdna9ta39pmba0a9ma9tcdtfydbcx2fIdwJbb;aZNh8VkdnaRa8V9ETmbaRaU9ETmba8La9w0mdkdna9caHa8JydlgDcdtg9xfg8AydbgAfg9yRbba9caHa8Jydbghcdtg9zfydbgefg9ARbbVmba5ahfRbbh9BdndnaKaecdtfgOclfydbgCaOydbgOSmbaCaO9RhCa8KaAcx2fhLa8Kaecx2fhYaEaOcitfheindna9naeydbcdtfydbgOaASmba9naeclfydbcdtfydbgQaASmbaOaQSmba8KaQcx2fgQIdba8KaOcx2fgOIdbg8W:tgRaYIdlaOIdlg8X:tg80NaQIdla8X:tg8VaYIdba8W:tgBN:tg8YaRaLIdla8X:tg8SNa8VaLIdba8W:tg8UN:tg8XNa8VaYIdwaOIdwg81:tg8ZNaQIdwa81:tg8Wa80N:tg80a8VaLIdwa81:tg83Na8Wa8SN:tg8VNa8WaBNaRa8ZN:tg81a8Wa8UNaRa83N:tgRNMMa8Ya8YNa80a80Na81a81NMMa8Xa8XNa8Va8VNaRaRNMMN:rJbbj8:N9FmikaecwfheaCcufgCmbkkdndna9Bc99fcFeGce0mba9na9zfaDBdbaXa9zfydbgeahSmeina8AydbhAdndna8EaecdtgOfydbgecuSmbaHaecdtfydbaASmekdna8FaOfydbgecuSmbaHaecdtfydbaASmekaDheka9naOfaeBdbaXaOfydbgeah9hmbxdkkdndna9BcFeGcdSmbaDhexekdna8Fa8Ea8Ea9zfydbaDSEaXa9zfydbghcdtfydbgecu9hmbaXa9xfydbheka9na9zfaDBdbka9nahcdtfaeBdbka9Ace86bba9yce86bba8JIdwgRaUaUaR9DEhUa9vcefh9vcecda9BcFeGceSEa8Lfh8Lxeka9tcefh9tka8Mcefg8Ma39hmbkka9vTmddnalTmbcbhLcbhhindna9nahcdtgefydbgAahSmbaHaAcdtfydbh8AdnahaHaefydb9hg8JmbaIa8Ac8S2fgeaIahc8S2fgOIdbaeIdbMUdbaeaOIdlaeIdlMUdlaeaOIdwaeIdwMUdwaeaOIdxaeIdxMUdxaeaOIdzaeIdzMUdzaeaOIdCaeIdCMUdCaeaOIdKaeIdKMUdKaeaOId3aeId3MUd3aeaOIdaaeIdaMUdaaeaOId8KaeId8KMUd8KaeaOIdyaeIdyMUdya8NTmba8Na8Acltfgea8NahcltfgOIdbaeIdbMUdbaeaOIdlaeIdlMUdlaeaOIdwaeIdwMUdwaeaOIdxaeIdxMUdxkaaTmbagaAc8S2fgeagahc8S2g8MfgOIdbaeIdbMUdbaeaOIdlaeIdlMUdlaeaOIdwaeIdwMUdwaeaOIdxaeIdxMUdxaeaOIdzaeIdzMUdzaeaOIdCaeIdCMUdCaeaOIdKaeIdKMUdKaeaOId3aeId3MUd3aeaOIdaaeIdaMUdaaeaOId8KaeId8KMUd8KaeaOIdyaeIdyMUdya9raA2hYa8RhOaahCinaOaYfgeaOaLfgAIdbaeIdbMUdbaeclfgQaAclfIdbaQIdbMUdbaecwfgQaAcwfIdbaQIdbMUdbaecxfgeaAcxfIdbaeIdbMUdbaOczfhOaCcufgCmbka8JmbJbbbbJbbjZaIa8MfgeIdygR:vaRJbbbb9BEaeIdwa8Ka8Acx2fgOIdwgRNaeIdzaOIdbg8VNaeIdaMg8Wa8WMMaRNaeIdlaOIdlg8WNaeIdCaRNaeId3MgRaRMMa8WNaeIdba8VNaeIdxa8WNaeIdKMgRaRMMa8VNaeId8KMMM:lNgRa85a85aR9DEh85kaLa9rfhLahcefghal9hmbkcbhOa8EheindnaeydbgAcuSmbdnaOa9naAcdtgCfydbgA9hmbcuhAa8EaCfydbgCcuSmba9naCcdtfydbhAkaeaABdbkaeclfhealaOcefgO9hmbkcbhOa8FheindnaeydbgAcuSmbdnaOa9naAcdtgCfydbgA9hmbcuhAa8FaCfydbgCcuSmba9naCcdtfydbhAkaeaABdbkaeclfhealaOcefgO9hmbkka85aUaaEh85cbhOabhecbhAindnaHa9naeydbcdtfydbgLcdtfydbgCaHa9naeclfydbcdtfydbgYcdtfydbgQSmbaCaHa9naecwfydbcdtfydbg8AcdtfydbghSmbaQahSmbabaOcdtfgCaLBdbaCcwfa8ABdbaCclfaYBdbaOcifhOkaecxfheaAcifgAad6mbkdndnaSmbaOhdxekdnaOak0mbaOhdxekdna86a859FmbaOhdxekJFFuuh86cbhdabhecbhAindna9ia6aeydbgCcdtfydbcdtfIdbgRa859ETmbaeclf8Pdbh9CabadcdtfgQaCBdbaQclfa9C83dbaRa86a86aR9EEh86adcifhdkaecxfheaAcifgAaO6mbkkadak0mbxdkkascNefabadalaHz:cjjjbkdndnadak0mbadhYxekdnaSmbadhYxekdna86a879FmbadhYxekcehQina86Jbb;aZNgRa87aRa879DEh8WJbbbbhRdna9hTmba9ihea9hhOinaeIdbg8VaRa8Va8W9FEaRa8VaR9EEhRaeclfheaOcufgOmbkkJFFuuh86cbhYabhecbhOindna9ia6aeydbgAcdtfydbcdtfIdbg8Va8W9ETmbaeclf8Pdbh9CabaYcdtfgCaABdbaCclfa9C83dba8Va86a86a8V9EEh86aYcifhYkaecxfheaOcifgOad6mbkdnaQaYad9hVceGmbadhYxdkaRaUaUaR9DEhUaYak9nmecbhQaYhda86a879FmbkkdnamcjjjjdGTmba9ocbalz:xjjjbh8AdnaYTmbabheaYhOina8AaeydbgAfce86bba8AaHaAcdtfydbfce86bbaeclfheaOcufgOmbkkascNefabaYalaHz:cjjjbdndnalTmbcbhCindna8AaCfRbbTmbdna5aCfRbbPlbeebekdnaHaCcdtgLfydbgeaCSmba8KaCcx2fgOa8Kaecx2fgeydwBdwaOae8Pdb83dbxekaIaCc8S2fgQIdygnanJL:3;rUNgRMh87aQIdwgxaRMh8SaQIdlg9DaRMh8UaQIdbg9EaRMh81aQIdag9FaRa8KaCcx2fg8JIdwg88N:th8ZaQId3g9GaRa8JIdlg89N:th83aQIdKg9Ha8JIdbg8:aRN:th80JbbbbhZaQIdCg9IJbbbbMh85aQIdzg9JJbbbbMhBaQIdxg9KJbbbbMh86dndnaaTmbaChAinJbbbba87agaAc8S2fgOIdygR:vaRJbbbb9BEhRa8RaAaa2cltfheaOIdaa87Na8ZMh8ZaOId3a87Na83Mh83aOIdKa87Na80Mh80aOIdCa87Na85Mh85aOIdza87NaBMhBaOIdxa87Na86Mh86aOIdwa87Na8SMh8SaOIdla87Na8UMh8UaOIdba87Na81Mh81aahOina8ZaecwfIdbg8VaecxfIdbg8YNaRN:th8Za83aeclfIdbg8Wa8YNaRN:th83a85a8Wa8VNaRN:th85a81aeIdbg8Xa8XNaRN:th81a80a8Xa8YNaRN:th80aBa8Xa8VNaRN:thBa86a8Xa8WNaRN:th86a8Sa8Va8VNaRN:th8Sa8Ua8Wa8WNaRN:th8UaeczfheaOcufgOmbkaXaAcdtfydbgAaC9hmbka8NTmba8NaCcltfgeIdxhTaeIdwhcaeIdlhJaeIdbhRxekJbbbbhTJbbbbhcJbbbbhJJbbbbhRkaBa81:vg8Wa80Na8Z:ta85aBa86a81:vg8VN:tg8Za8Ua86a8VN:tg8Y:vg8Xa8Va80Na83:tg8UN:th83acaRa8WN:taJaRa8VN:tg86a8XN:tg85a8SaBa8WN:ta8Za8XN:tgB:vg8S:mh8Za86a8Y:vgc:mhJdnJbbbbaRaRa81:vg9eN:ta86acN:ta85a8SN:tg86:la87J:983:g81NgR9ETmba8Za83NaJa8UNa9ea80NaT:tMMa86:vhZka81:laR9ETmba8Y:laR9ETmbaB:laR9ETmba9e:maZNa8W:ma8ZaZNa83aB:vMgBNa8V:maJaZNa8X:maBNa8Ua8Y:vMMg85Na80:ma81:vMMMh87aKaLfgeclfydbgOaeydbge9RhhaEaecitfhLJbbbbhRdnaOaeSg8MmbJbbbbhRaLheahhAina8Kaeclfydbcx2fgOIdwa88:tg8Va8VNaOIdba8::tg8Va8VNaOIdla89:tg8Va8VNMMg8Va8Kaeydbcx2fgOIdwa88:tg8Wa8WNaOIdba8::tg8Wa8WNaOIdla89:tg8Wa8WNMMg8WaRaRa8W9DEgRaRa8V9DEhRaecwfheaAcufgAmbkaR:rgRaRNhRkaBa88:tg8Va8VNa87a8::tg8Va8VNa85a89:tg8Va8VNMMaR9EmbaQId8KhZdna8Mmbina8KaLclfydbcx2fgeIdba8KaLydbcx2fgOIdbg8W:tgRa89aOIdlg8X:tg80NaeIdla8X:tg8Va8:a8W:tg86N:tg8YaRa85a8X:tg8SNa8Va87a8W:tg8UN:tg8XNa8Va88aOIdwg81:tg8ZNaeIdwa81:tg8Wa80N:tg80a8VaBa81:tg83Na8Wa8SN:tg8VNa8Wa86NaRa8ZN:tg81a8Wa8UNaRa83N:tgRNMMa8Ya8YNa80a80Na81a81NMMa8Xa8XNa8Va8VNaRaRNMMN:rJbbj8:N9FmdaLcwfhLahcufghmbkkJbbbbJbbjZan:vanJbbbb9BEgRaxaBNa9Ja87Na9FMg8Va8VMMaBNa9Da85Na9IaBNa9GMg8Va8VMMa85Na9Ea87Na9Ka85Na9HMg8Va8VMMa87NaZMMM:lNaRaxa88Na9Ja8:Na9FMg8Va8VMMa88Na9Da89Na9Ia88Na9GMg8Va8VMMa89Na9Ea8:Na9Ka89Na9HMg8Va8VMMa8:NaZMMM:lNJbb;aZNJ:983:g81M9Emba8JaBUdwa8Ja85Udla8Ja87UdbkaCcefgCal9hmbkdnaambcbhaxdkcbhQindna8AaQfRbbTmbaHaQcdtgefydbaQ9hmba5aQfhhaXaefh8Ja8KaQcx2fhAa8PaQaa2cdtfh8McbhEincuhCdnahRbbc99fcFeGce0mbaQhCa8JydbgeaQSmba8PaEcdtgOfhLa8MaOfIdbhRaQhCinaChOcuhCdnaLaeaa2cdtfIdbaR9CmbaOcuSmbaOhCagaec8S2fIdyagaOc8S2fIdy9ETmbaehCkaXaecdtfydbgeaQ9hmbkka8PaEcdtfhLa8RaEcltfhKaQheinaLaeaa2cdtfJbbbbJbbjZagaeaCaCcuSEgOc8S2fIdygR:vaRJbbbb9BEaKaOaa2cltfgOIdwaAIdwNaOIdbaAIdbNaOIdlaAIdlNMMaOIdxMNUdbaXaecdtfydbgeaQ9hmbkaEcefgEaa9hmbkkaQcefgQal9hmbxdkkaambcbhakaiavaoarawaaala8Ka8Pazasayasc1efa5a8Aaqz:hjjjbkdnamcjjjjlGTmbazmbaYTmbabhecbhLina5aeydbgAfRbbc3thQaecwfgXydbhHcjjjj94hCdna8EaAcdtgEfydbaeclfgKydbgOSmbcjjjj94cba8FaOcdtfydbaASEhCkaeaQaCVaAVBdba5aOfRbbc3thacjjjj94hCcjjjj94hQdna8EaOcdtfydbaHSmbcjjjj94cba8FaHcdtfydbaOSEhQkaKaaaQVaOVBdba5aHfRbbc3thOdna8EaHcdtfydbaASmbcjjjj94cba8FaEfydbaHSEhCkaXaOaCVaHVBdbaecxfheaLcifgLaY6mbkkdnazTmbaYTmbaYheinabazabydbcdtfydbBdbabclfhbaecufgembkkdnaPTmbaPa9paU:rNUdbkdnasyd;8egHTmbaHcdtasc:Ceffc98fheinaeydbcbyd;C:L:cjbH:bjjjbbaec98fheaHcufgHmbkkascj;sbf8KjjjjbaYk;Yieouabydlhvabydbclfcbaicdtz:xjjjbhoadci9UhrdnadTmbdnalTmbaehwadhDinaoalawydbcdtfydbcdtfgqaqydbcefBdbawclfhwaDcufgDmbxdkkaehwadhDinaoawydbcdtfgqaqydbcefBdbawclfhwaDcufgDmbkkdnaiTmbcbhDaohwinawydbhqawaDBdbawclfhwaqaDfhDaicufgimbkkdnadci6mbinaecwfydbhwaeclfydbhDaeydbhidnalTmbalawcdtfydbhwalaDcdtfydbhDalaicdtfydbhikavaoaicdtfgqydbcitfaDBdbavaqydbcitfawBdlaqaqydbcefBdbavaoaDcdtfgqydbcitfawBdbavaqydbcitfaiBdlaqaqydbcefBdbavaoawcdtfgwydbcitfaiBdbavawydbcitfaDBdlawawydbcefBdbaecxfhearcufgrmbkkabydbcbBdbk:todDue99aicd4aifhrcehwinawgDcethwaDar6mbkcuaDcdtgraDcFFFFi0Ecbyd;y:L:cjbHjjjjbbhwaoaoyd9GgqcefBd9GaoaqcdtfawBdbawcFearz:xjjjbhkdnaiTmbalcd4hlaDcufhxcbhminamhDdnavTmbavamcdtfydbhDkcbadaDal2cdtfgDydlgwawcjjjj94SEgwcH4aw7c:F:b:DD2cbaDydbgwawcjjjj94SEgwcH4aw7c;D;O:B8J27cbaDydwgDaDcjjjj94SEgDcH4aD7c:3F;N8N27axGhwamcdthPdndndnavTmbakawcdtfgrydbgDcuSmeadavaPfydbal2cdtfgsIdbhzcehqinaqhrdnadavaDcdtfydbal2cdtfgqIdbaz9CmbaqIdlasIdl9CmbaqIdwasIdw9BmlkarcefhqakawarfaxGgwcdtfgrydbgDcu9hmbxdkkakawcdtfgrydbgDcuSmbadamal2cdtfgsIdbhzcehqinaqhrdnadaDal2cdtfgqIdbaz9CmbaqIdlasIdl9CmbaqIdwasIdw9BmikarcefhqakawarfaxGgwcdtfgrydbgDcu9hmbkkaramBdbamhDkabaPfaDBdbamcefgmai9hmbkkakcbyd;C:L:cjbH:bjjjbbaoaoyd9GcufBd9GdnaeTmbaiTmbcbhDaehwinawaDBdbawclfhwaiaDcefgD9hmbkcbhDaehwindnaDabydbgrSmbawaearcdtfgrydbBdbaraDBdbkabclfhbawclfhwaiaDcefgD9hmbkkk;:odvuv998Jjjjjbca9Rgocbyd1:G:cjbBdKaocb8Pdj:G:cjb83izaocbydN:G:cjbBdwaocb8Pd:m:G:cjb83ibdnadTmbaicd4hrdnabmbdnalTmbcbhwinaealawcdtfydbar2cdtfhDcbhiinaoczfaifgqaDaifIdbgkaqIdbgxaxak9EEUdbaoaifgqakaqIdbgxaxak9DEUdbaiclfgicx9hmbkawcefgwad9hmbxikkarcdthwcbhDincbhiinaoczfaifgqaeaifIdbgkaqIdbgxaxak9EEUdbaoaifgqakaqIdbgxaxak9DEUdbaiclfgicx9hmbkaeawfheaDcefgDad9hmbxdkkdnalTmbcbhwinabawcx2fgiaealawcdtfydbar2cdtfgDIdbUdbaiaDIdlUdlaiaDIdwUdwcbhiinaoczfaifgqaDaifIdbgkaqIdbgxaxak9EEUdbaoaifgqakaqIdbgxaxak9DEUdbaiclfgicx9hmbkawcefgwad9hmbxdkkarcdthlcbhwaehDinabawcx2fgiaeawar2cdtfgqIdbUdbaiaqIdlUdlaiaqIdwUdwcbhiinaoczfaifgqaDaifIdbgkaqIdbgxaxak9EEUdbaoaifgqakaqIdbgxaxak9DEUdbaiclfgicx9hmbkaDalfhDawcefgwad9hmbkkJbbbbaoIdbaoIdzgx:tgkakJbbbb9DEgkaoIdlaoIdCgm:tgPaPak9DEgkaoIdwaoIdKgP:tgsasak9DEhsdnabTmbadTmbJbbbbJbbjZas:vasJbbbb9BEhkinabakabIdbax:tNUdbabclfgoakaoIdbam:tNUdbabcwfgoakaoIdbaP:tNUdbabcxfhbadcufgdmbkkdnavTmbavaPUdwavamUdlavaxUdbkask:WlewudnaeTmbcbhvabhoinaoavBdbaoclfhoaeavcefgv9hmbkkdnaiTmbcbhrinadarcdtfhwcbhDinalawaDcdtgvyd:G:G:cjbcdtfydbcdtfydbhodnalawavfydbcdtfydbgqabaqcdtfgkydbgvSmbinakabavgqcdtfgxydbgvBdbaxhkaqav9hmbkkdnaoabaocdtfgkydbgvSmbinakabavgocdtfgxydbgvBdbaxhkaoav9hmbkkdnaqaoSmbabaqaoaqao0Ecdtfaqaoaqao6EBdbkaDcefgDci9hmbkarcifgrai6mbkkdnaembcbskcbhxindnalaxcdtgvfydbax9hmbaxhodnaxabavfgDydbgvSmbaDhqinaqabavgocdtfgkydbgvBdbakhqaoav9hmbkkaDaoBdbkaxcefgxae9hmbkcbhkabhvcbhoindndnaoalydbgq9hmbdnaoavydbgq9hmbavakBdbakcefhkxdkavabaqcdtfydbBdbxekavabaqcdtfydbBdbkalclfhlavclfhvaeaocefgo9hmbkakk;jiilud99euabcbaecltz:xjjjbhvdnalTmbadhoaihralhwinarcwfIdbhDarclfIdbhqavaoydbcltfgkarIdbakIdbMUdbakaqakIdlMUdlakaDakIdwMUdwakakIdxJbbjZMUdxaoclfhoarcxfhrawcufgwmbkkdnaeTmbavhkaehrinakcxfgoIdbhDaocbBdbakakIdbJbbbbJbbjZaD:vaDJbbbb9BEgDNUdbakclfgoaDaoIdbNUdbakcwfgoaDaoIdbNUdbakczfhkarcufgrmbkkdnalTmbinavadydbcltfgkaicwfIdbakIdw:tgDaDNaiIdbakIdb:tgDaDNaiclfIdbakIdl:tgDaDNMMgDakIdxgqaqaD9DEUdxadclfhdaicxfhialcufglmbkkdnaeTmbavcxfhkinabakIdbUdbakczfhkabclfhbaecufgembkkk:moerudnaoTmbaecd4hzdnavTmbaicd4hHavcdthOcbhAindnaPaAfRbbTmbaAhednaDTmbaDaAcdtfydbhekdnasTmbasaefRbbceGmekdnamaAfRbbcvSmbabaeaz2cdtfgiaraAcx2fgCIdbakNaxIdbMUdbaiaCIdlakNaxIdlMUdlaiaCIdwakNaxIdwMUdwkadaeaH2cdtfhXaqheawhiavhCinaXaeydbcdtgQfaiIdbalaQfIdb:vUdbaeclfheaiclfhiaCcufgCmbkkawaOfhwaAcefgAao9hmbxdkkdnasmbcbheaDhiindnaPaefRbbTmbaehCdnaDTmbaiydbhCkamaefRbbcvSmbabaCaz2cdtfgCarIdbakNaxIdbMUdbaCarclfIdbakNaxIdlMUdlaCarcwfIdbakNaxIdwMUdwkaiclfhiarcxfhraoaecefge9hmbxdkkdnaDTmbindnaPRbbTmbasaDydbgefRbbceGmbamRbbcvSmbabaeaz2cdtfgearIdbakNaxIdbMUdbaearclfIdbakNaxIdlMUdlaearcwfIdbakNaxIdwMUdwkaPcefhPaDclfhDamcefhmarcxfhraocufgombxdkkazcdthicbheindnaPaefRbbTmbasaefRbbceGmbamaefRbbcvSmbabarIdbakNaxIdbMUdbabclfarclfIdbakNaxIdlMUdbabcwfarcwfIdbakNaxIdwMUdbkarcxfhrabaifhbaoaecefge9hmbkkk8MbabaeadaialavcbcbcbcbcbaoarawaDz:bjjjbk8MbabaeadaialavaoarawaDaqakaxamaPz:bjjjbkRbababaeadaialavaoarawaDaqakaxcjjjjdVamz:bjjjbk:vgoque99due99duq998Jjjjjbc;Wb9Rgq8Kjjjjbcbhkaqcxfcbc;Kbz:xjjjb8Aaqcualcx2alc;v:Q;v:Qe0Ecbyd;y:L:cjbHjjjjbbgxBdxaqceBd2axaialavcbcbz:ejjjb8AaqcualcdtalcFFFFi0Egmcbyd;y:L:cjbHjjjjbbgiBdzaqcdBd2dndnJFF959eJbbjZawJbbjZawJbbjZ9DE:vawJ9VO:d869DEgw:lJbbb9p9DTmbaw:OhPxekcjjjj94hPkadci9Uhsarco9UhzdndnaombaPcd9imekdnalTmbaPcuf:YhwdnaoTmbcbhvaihHaxhOindndnaoavfRbbceGTmbavcjjjjlVhAxekdndnaOclfIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhAxekcjjjj94hAkaAcqthAdndnaOcwfIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhXxekcjjjj94hXkaAaXVhAdndnaOIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhXxekcjjjj94hXkaAaXcCtVhAkaHaABdbaHclfhHaOcxfhOalavcefgv9hmbxdkkaxhvaihOalhHindndnavIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhAxekcjjjj94hAkaAcCthAdndnavclfIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhXxekcjjjj94hXkaXcqtaAVhAdndnavcwfIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhXxekcjjjj94hXkaOaAaXVBdbavcxfhvaOclfhOaHcufgHmbkkadTmbcbhkaehvcbhOinakaiavclfydbcdtfydbgHaiavcwfydbcdtfydbgA9haiavydbcdtfydbgXaH9haXaA9hGGfhkavcxfhvaOcifgOad6mbkkarci9UhQdndnaz:Z:rJbbbZMgw:lJbbb9p9DTmbaw:Ohvxekcjjjj94hvkaQ:ZhLcbhKc:bwhzdninakaQ9pmeazaP9Rcd9imeavazcufgOavaO9iEaPcefavaP9kEhYdnalTmbaYcuf:YhwdnaoTmbcbhOaihHaxhvindndnaoaOfRbbceGTmbaOcjjjjlVhAxekdndnavclfIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhAxekcjjjj94hAkaAcqthAdndnavcwfIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhXxekcjjjj94hXkaAaXVhAdndnavIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhXxekcjjjj94hXkaAaXcCtVhAkaHaABdbaHclfhHavcxfhvalaOcefgO9hmbxdkkaxhvaihOalhHindndnavIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhAxekcjjjj94hAkaAcCthAdndnavclfIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhXxekcjjjj94hXkaXcqtaAVhAdndnavcwfIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhXxekcjjjj94hXkaOaAaXVBdbavcxfhvaOclfhOaHcufgHmbkkcbhOdnadTmbaehvcbhHinaOaiavclfydbcdtfydbgAaiavcwfydbcdtfydbgX9haiavydbcdtfydbgraA9haraX9hGGfhOavcxfhvaHcifgHad6mbkkdnas:ZgCaL:taY:Ygwaz:Y:tg8ANak:ZgEaO:Zg3:tNaEaL:tawaP:Y:tg5Na3aC:tNMg8EJbbbb9BmbaCaE:ta5a8Aa3aL:tNNNa8E:vawMhwkdndnaOaQ0mbaOhkaYhPxekaOhsaYhzkdndnaKcl0mbdnawJbbbZMgw:lJbbb9p9DTmbaw:Ohvxdkcjjjj94hvxekaPazfcd9ThvkaKcefgKcs9hmbkkdndndnakmbJbbjZhwcbhOcdhvaDmexdkalcd4alfhHcehOinaOgvcethOavaH6mbkaqcuavcdtavcFFFFi0Ecbyd;y:L:cjbHjjjjbbgYBdCaqciBd2aqamcbyd;y:L:cjbHjjjjbbgzBdKaqclBd2dnalTmbaPcuf:YhwdnaoTmbcbhOaihAaxhHindndnaoaOfRbbceGTmbaOcjjjjlVhXxekdndnaHclfIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhXxekcjjjj94hXkaXcqthXdndnaHcwfIdbawNJbbbZMgC:lJbbb9p9DTmbaC:Ohrxekcjjjj94hrkaXarVhXdndnaHIdbawNJbbbZMgC:lJbbb9p9DTmbaC:Ohrxekcjjjj94hrkaXarcCtVhXkaAaXBdbaAclfhAaHcxfhHalaOcefgO9hmbxdkkaxhOaihHalhAindndnaOIdbawNJbbbZMgC:lJbbb9p9DTmbaC:OhXxekcjjjj94hXkaXcCthXdndnaOclfIdbawNJbbbZMgC:lJbbb9p9DTmbaC:Ohrxekcjjjj94hrkarcqtaXVhXdndnaOcwfIdbawNJbbbZMgC:lJbbb9p9DTmbaC:Ohrxekcjjjj94hrkaHaXarVBdbaOcxfhOaHclfhHaAcufgAmbkkaqcuaYavazaialz:mjjjbgXc8S2gvaXc;D;O;f8U0Ecbyd;y:L:cjbHjjjjbbgiBd3aqcvBd2aicbavz:xjjjbhOdnadTmbcbhraehiinaxaiclfydbgocx2fgvIdbaxaiydbgPcx2fgHIdbg3:tgCaxaicwfydbgYcx2fgAIdlaHIdlg8A:tgwNavIdla8A:tgEaAIdba3:tg8EN:tgLaLNaEaAIdwaHIdwg5:tg8FNavIdwa5:tgEawN:tgwawNaEa8ENaCa8FN:tgCaCNMMg8E:rhEJbbnnJbbjZazaPcdtfydbgvazaocdtfydbgASavazaYcdtfydbgoSGgHEh8Fdna8EJbbbb9ETmbaLaE:vhLaCaE:vhCawaE:vhwkaOavc8S2fgvavIdbawa8FaE:rNgEawNNg8FMUdbavaCaEaCNgaNghavIdlMUdlavaLaEaLNg8ENggavIdwMUdwavawaaNgaavIdxMUdxava8EawNg8JavIdzMUdzavaCa8ENg8EavIdCMUdCavawaEaLa5Nawa3Na8AaCNMM:mg8ANg3NgwavIdKMUdKavaCa3NgCavId3MUd3avaLa3NgLavIdaMUdaava3a8ANg3avId8KMUd8KavaEavIdyMUdydnaHmbaOaAc8S2fgva8FavIdbMUdbavahavIdlMUdlavagavIdwMUdwavaaavIdxMUdxava8JavIdzMUdzava8EavIdCMUdCavawavIdKMUdKavaCavId3MUd3avaLavIdaMUdaava3avId8KMUd8KavaEavIdyMUdyaOaoc8S2fgva8FavIdbMUdbavahavIdlMUdlavagavIdwMUdwavaaavIdxMUdxava8JavIdzMUdzava8EavIdCMUdCavawavIdKMUdKavaCavId3MUd3avaLavIdaMUdaava3avId8KMUd8KavaEavIdyMUdykaicxfhiarcifgrad6mbkkcbhAaqcuaXcdtgvaXcFFFFi0Egicbyd;y:L:cjbHjjjjbbgHBdaaqcoBd2aqaicbyd;y:L:cjbHjjjjbbgiBd8KaqcrBd2aHcFeavz:xjjjbhPdnalTmbazhHinJbbbbJbbjZaOaHydbgrc8S2fgvIdygw:vawJbbbb9BEavIdwaxcwfIdbgwNavIdzaxIdbgCNavIdaMgLaLMMawNavIdlaxclfIdbgLNavIdCawNavId3MgwawMMaLNavIdbaCNavIdxaLNavIdKMgwawMMaCNavId8KMMM:lNhwdndnaParcdtgvfgrydbcuSmbaiavfIdbaw9ETmekaraABdbaiavfawUdbkaHclfhHaxcxfhxalaAcefgA9hmbkkdndnaXmbJbbbbhwxekJbbbbhwinaiIdbgCawawaC9DEhwaiclfhiaXcufgXmbkaw:rhwkakcd4akfhOcehiinaigvcethiavaO6mbkcbhOaqcuavcdtgiavcFFFFi0Ecbyd;y:L:cjbHjjjjbbgHBdyaHcFeaiz:xjjjbhXdnadTmbavcufhrcbhkcbhxindnazaeaxcdtfgvydbcdtfydbgiazavclfydbcdtfydbgOSmbaiazavcwfydbcdtfydbgvSmbaOavSmbaPavcdtfydbhAdndnaPaOcdtfydbgvaPaicdtfydbgi9pmbavaA9pmbaAhlaihoavhAxekdnaAai9pmbaAav9pmbaihlavhoxekavhlaAhoaihAkabakcx2fgvaABdbavcwfaoBdbavclfalBdbdnaXaoc:3F;N8N2alc:F:b:DD27aAc;D;O:B8J27arGgOcdtfgvydbgicuSmbcehHinaHhvdnabaicx2fgiydbaA9hmbaiydlal9hmbaiydwaoSmikavcefhHaXaOavfarGgOcdtfgvydbgicu9hmbkkavakBdbakcefhkkaxcifgxad6mbkakci2hOkcwhvaDTmekaDawUdbkavcdthvaqcxfc98fhiinaiavfydbcbyd;C:L:cjbH:bjjjbbavc98fgvmbkaqc;Wbf8KjjjjbaOk:0iewuabcFeaecdtz:xjjjbhbdnalmbcbskaecufhvdndnaiTmbcbhocbhrindndndnabaiarcdtgwfydbgDcm4aD7c:v;t;h;Ev2gecs4ae7avGgqcdtfgkydbgxcuSmbceheinaiaxcdtgxfydbaDSmdaqaefhxaecefheabaxavGgqcdtfgkydbgxcu9hmbkkakarBdbaoheaocefhoxekadaxfydbhekadawfaeBdbarcefgral9hmbxdkkcbhocbhDindnabaDcm4aD7c:v;t;h;Ev2gecs4ae7avGgqcdtfgkydbgxcuSmbaxaDSmbceheinabaqaefavGgqcdtfgkydbgxcuSmeaecefheaxaD9hmbkkdndnaxcu9hmbakaDBdbaoheaocefhoxekadaxcdtfydbhekadaDcdtfaeBdbaDcefgDal9hmbkkaok:3ldrue9:8Jjjjjbc;Wb9Rgr8Kjjjjbcbhwarcxfcbc;Kbz:xjjjb8AdnabaeSmbabaeadcdtz:wjjjb8AkarcualcdtalcFFFFi0EgDcbyd;y:L:cjbHjjjjbbgqBdxarceBd2aqcbaialavcbarcxfz:djjjbcualcx2alc;v:Q;v:Qe0Ecbyd;y:L:cjbHjjjjbbhkarcxfaryd2gxcdtfakBdbaraxcefgmBd2akaialavcbcbz:ejjjb8AarcxfamcdtfaDcbyd;y:L:cjbHjjjjbbgiBdbaraxcdfgvBd2arcxfavcdtfcuaialaeadaqz:fjjjbgecltaecjjjjiGEcbyd;y:L:cjbHjjjjbbgqBdbaqaeaiakalz:gjjjbaxcifhkdnadTmbaoaoNhocbhwabhlcbheindnaqaialydbgvcdtfydbcdtfIdbao9ETmbalclf8PdbhPabawcdtfgDavBdbaDclfaP83dbawcifhwkalcxfhlaecifgead6mbkkdnakTmbaxcdtarcxffcwfhlinalydbcbyd;C:L:cjbH:bjjjbbalc98fhlakcufgkmbkkarc;Wbf8Kjjjjbawk;lOoDud99oue99vuv998Jjjjjbc;Wb9Rgw8KjjjjbdndnarmbcbhDxekawcxfcbc;Kbz:xjjjb8Aawcuadcx2adc;v:Q;v:Qe0Ecbyd;y:L:cjbHjjjjbbgqBdxawceBd2aqaeadaicbcbz:ejjjb8AawcuadcdtadcFFFFi0Egkcbyd;y:L:cjbHjjjjbbgxBdzawcdBd2adcd4adfhecehiinaigmcethiamae6mbkcbhPawcuamcdtgsamcFFFFi0Ecbyd;y:L:cjbHjjjjbbgzBdCawciBd2dndnar:ZgH:rJbbbZMgO:lJbbb9p9DTmbaO:Ohixekcjjjj94hikamcufhAc:bwhCcbhXadhQcbhLinaiaCcufgeaiae9iEaPcefaiaP9kEhDdndnadTmbaDcuf:YhOaqhiaxheadhKindndnaiIdbaONJbbbZMgY:lJbbb9p9DTmbaY:Oh8Axekcjjjj94h8Aka8AcCth8AdndnaiclfIdbaONJbbbZMgY:lJbbb9p9DTmbaY:OhExekcjjjj94hEkaEcqta8AVh8AdndnaicwfIdbaONJbbbZMgY:lJbbb9p9DTmbaY:OhExekcjjjj94hEkaea8AaEVBdbaicxfhiaeclfheaKcufgKmbkazcFeasz:xjjjbh3cbh5cbh8Eindna3axa8Ecdtfydbg8Acm4a8A7c:v;t;h;Ev2gics4ai7aAGgKcdtfgEydbgecuSmbaea8ASmbcehiina3aKaifaAGgKcdtfgEydbgecuSmeaicefhiaea8A9hmbkkaEa8ABdba5aecuSfh5a8Ecefg8Ead9hmbxdkkazcFeasz:xjjjb8Acbh5kdnaQ:ZgYaH:taD:YgOaC:Y:tg8FNaX:Zgaa5:Zgh:tNaaaH:taOaP:Y:tggNahaY:tNMg8JJbbbb9BmbaYaa:taga8FahaH:tNNNa8J:vaOMhOkaPaDa5ar0geEhPaXa5aeEhXdna5arSmbaDaCaeEgCaP9Rcd9imbdndnaLcl0mbdnaOJbbbZMgO:lJbbb9p9DTmbaO:Ohixdkcjjjj94hixekaPaCfcd9Thika5aQaeEhQaLcefgLcs9hmekkdndnaXmbcihicbhDxekawakcbyd;y:L:cjbHjjjjbbg8ABdKawclBd2aPcuf:YhYdnadTmbaqhiaxheadhKindndnaiIdbaYNJbbbZMgO:lJbbb9p9DTmbaO:OhExekcjjjj94hEkaEcCthEdndnaiclfIdbaYNJbbbZMgO:lJbbb9p9DTmbaO:Oh3xekcjjjj94h3ka3cqtaEVhEdndnaicwfIdbaYNJbbbZMgO:lJbbb9p9DTmbaO:Oh3xekcjjjj94h3kaeaEa3VBdbaicxfhiaeclfheaKcufgKmbkkawcuazama8Aaxadz:mjjjbgDc32giaDc;j:KM;jb0Ecbyd;y:L:cjbHjjjjbbgeBd3awcvBd2aecbaiz:xjjjbh3avcd4hxdnadTmbdnalTmbaxcdth8Ea8AhEaqhealhKadhAina3aEydbc32fgiaeIdbaiIdbMUdbaiaeclfIdbaiIdlMUdlaiaecwfIdbaiIdwMUdwaiaKIdbaiIdxMUdxaiaKclfIdbaiIdzMUdzaiaKcwfIdbaiIdCMUdCaiaiIdKJbbjZMUdKaEclfhEaecxfheaKa8EfhKaAcufgAmbxdkka8AhKaqheadhEina3aKydbc32fgiaeIdbaiIdbMUdbaiaeclfIdbaiIdlMUdlaiaecwfIdbaiIdwMUdwaiaiIdxJbbbbMUdxaiaiIdzJbbbbMUdzaiaiIdCJbbbbMUdCaiaiIdKJbbjZMUdKaKclfhKaecxfheaEcufgEmbkkdnaDTmba3hiaDheinaiaiIdbJbbbbJbbjZaicKfIdbgO:vaOJbbbb9BEgONUdbaiclfgKaOaKIdbNUdbaicwfgKaOaKIdbNUdbaicxfgKaOaKIdbNUdbaiczfgKaOaKIdbNUdbaicCfgKaOaKIdbNUdbaic3fhiaecufgembkkcbhEawcuaDcdtgCaDcFFFFi0Egicbyd;y:L:cjbHjjjjbbgeBdaawcoBd2awaicbyd;y:L:cjbHjjjjbbg8EBd8KaecFeaCz:xjjjbh5dnadTmbaoJbbjZJbbjZaY:vaPceSENgOaONhYaxcdthxalheinaYaecN:H:cjbalEgKIdwa3a8AydbgAc32fgiIdC:tgOaONaKIdbaiIdx:tgOaONaKIdlaiIdz:tgOaONMMNaqcwfIdbaiIdw:tgOaONaqIdbaiIdb:tgOaONaqclfIdbaiIdl:tgOaONMMMhOdndna5aAcdtgifgKydbcuSmba8EaifIdbaO9ETmekaKaEBdba8EaifaOUdbka8Aclfh8AaqcxfhqaeaxfheadaEcefgE9hmbkkaba5aCz:wjjjb8Acrhikaicdthiawcxfc98fheinaeaifydbcbyd;C:L:cjbH:bjjjbbaic98fgimbkkawc;Wbf8KjjjjbaDk:Pdidui99ducbhi8Jjjjjbca9Rglcbyd1:G:cjbBdKalcb8Pdj:G:cjb83izalcbydN:G:cjbBdwalcb8Pd:m:G:cjb83ibdndnaembJbbjFhvJbbjFhoJbbjFhrxekadcd4cdthwincbhdinalczfadfgDabadfIdbgvaDIdbgoaoav9EEUdbaladfgDavaDIdbgoaoav9DEUdbadclfgdcx9hmbkabawfhbaicefgiae9hmbkalIdwalIdK:thralIdlalIdC:thoalIdbalIdz:thvkJbbbbavavJbbbb9DEgvaoaoav9DEgvararav9DEk:H8Modui99lud99Aus998Jjjjjbcji9RgD8KjjjjbcbhqaDcxfcbc;Kbz:xjjjb8AaDcbBdwaD9cb83ibaDcbyd;i:L:cjbBd1eaDcb8Pd;a:L:cjb83ijeaDcbyd;u:L:cjbBd94aDcb8Pd;m:L:cjb83i9WdndnavmbJbbjFhkJbbjFhxJbbjFhmxekaocd4cdthPalhsincbhzinaDcjefazfgHasazfIdbgkaHIdbgxaxak9EEUdbaDc;WbfazfgHakaHIdbgxaxak9DEUdbazclfgzcx9hmbkasaPfhsaqcefgqav9hmbkaDId94aDId1e:thmaDIdtaDId:ee:thxaDId9WaDIdje:thkkJbbbbhOdnar:YgAJq;x8J88MaA:vJbbbbakakJbbbb9DEgkaxaxak9DEgkamamak9DENgxJbbbb9Bmbarc9:f:Yax:vhOkaDcCfhCaDcxfcxfhXcbhzinaDazfaDcjefazfIdbgkaxaDc;WbfazfIdbak:t:tJbbb:;NMUdbazclfgzcx9hmbkcbhQaDarar2gLar2gzcbyd;y:L:cjbHjjjjbbgHBdxaDceBd2aHcbazz:xjjjbgKcbcbadaialaoaraOaDawz:rjjjbcdhYaDcuaLcdtaLcFFFFi0Eg8Acbyd;y:L:cjbHjjjjbbgEBdzaDcdBd2aDcjefcbarz:xjjjb8Acbh3dnaLTmbdnarcb9kmbaKhzaEhHaLhsincbh3aHcbcuazaDcjefarz:AjjjbEBdbazarfhzaHclfhHascufgsmbxdkkaKhPcbh3cbhvindndnaKavar2faDcjefarz:AjjjbTmbcbhHaPhzarhsinazaHazRbbgqfgHcbaqE86bbazcefhzascufgsmbkaEavcdtfa3BdbaHa3fh3xekaEavcdtfcuBdbkaParfhPavcefgvaL9hmbkkdnabTmbaDcua3cotgza3cFFF8F0Ecbyd;y:L:cjbHjjjjbbgQBdCcihYaDciBd2aQcbazz:xjjjb8AaXhCkdnawceGmbaCa8Acbyd;y:L:cjbHjjjjbbg5BdbaDaYcefgzBd2aDcxfazcdtfaLcbyd;y:L:cjbHjjjjbbgzBdbaDaYcdfgYBd2azcbaLz:xjjjbh8EarcufhXdnarci9imbarc9:fhCararcef2aKfcefh8Aceh8Fina8Far2hPa8AhvcehqindnaEaqaPfcdtfydbcuSmbavhzaChHinazazRbbgscuasE86bbazcefhzaHcufgHmbkkavarfhvaqcefgqaX9hmbka8AaLfh8Aa8Fcefg8FaX9hmbkkarce9imbcbh8Acbhqcbhvina8EaqfhscbhzindnasazfgHRbbmbaHce86bba5a8AcdtfaqazfBdba8Acefh8Akarazcefgz9hmbkaqarfhqavcefgvar9hmbka8ATmbaKcefhaaKc9:fhharc9:fhgarci9ih8Jina8Ea5a8Acufg8Acdtfydbgvfcb86bbavar2hPdna8JmbaEavcdtfydbcuSmbaKaPfhHaghqindnaHcefgzRbbgscFe9hmbaHRbbmbcbhskazas86bbazhHaqcufgqmbkaharavcef2fhzaXhsindnazRbbgHcFe9hmbazcefRbbmbcbhHkazaH86bbazcufhzascufgsce9kmbkkaaaPfh8Kavavar9Ug8Lar29Rh8FcbhCindnaCceScuaCEa8Ffgzce9imbazaX9ombcuaCciSaCcdSEa8LfgHce9imbaHaX9ombaEaHar2azfg8McdtfydbcuSmba8Jmbaaa8Mar2fhzcbhqa8KhsaghvinazazRbbgHcbaHaHcFeSEasRbbEgP86bbascefhsazcefhzaPaH7aqVhqavcufgvmbkaqcFeGTmba8Ea8MfgzRbbmbazce86bba5a8Acdtfa8MBdba8Acefh8AkaCcefgCcl9hmbka8AmbkkdnaQTmbaKaEaQadaialaoaraOaDawz:rjjjba3TmbJbbjZaO:vhkawcjjjjlGhPdnawcdGTmbJbbnnaOaON:vh8NakJbbbZNhyaQhzinazczfgsIdbg8PazcCfIdbgx:vhmazcxfgqIdbgIax:vhAazcwfgvIdbg8Rax:vh8SakazydbgHcFrG:ZNhRakaHcq4cFrG:ZNh8UakaHcC4cFrG:ZNh8VdnaxJ:p;c;188Ng8WazcKfIdbMg8X:laxJ:983:g81Ngx9ETmba8Wazc3fIdbMazc8KfIdbg8Ya8Ya8X:vg8YN:tg8Z:lax9ETmba8WazcafIdbMazcyfIdbg8Wa8Wa8X:vg80N:tazc8SfIdba8Wa8YN:tg8Wa8Wa8Z:vg8WN:tg81:lax9ETmba8PJ:p;c;188NazcUfIdb:ta80a8RJ:p;c;188Nazc8WfIdb:tg8PN:ta8WaIJ:p;c;188Nazc80fIdb:ta8Ya8PN:tgIN:ta81:vgxam:tg8Ra8RNa8Pa8X:va8YaIa8Z:va8WaxN:tg8XN:ta80axN:tg8Wa8S:tg8Ya8YNa8XaA:tg8Ya8YNMMa8N9DTmbaxaRaxaR9EEgxakaRMgmaxam9DEhma8Xa8Ua8Xa8U9EEgxaka8UMgAaxaA9DEhAa8Wa8Va8Wa8V9EEgxaka8VMg8Saxa8S9DEh8SkdnaPTmbayaRMhmaya8UMhAaya8VMh8SkasamUdbaqaAUdbava8SUdbazc;abfhza3cufg3mbxdkkdnaPTmbakJbbbZNhxaQhzinazczfaxakazydbgHcFrG:ZNMUdbazcxfaxakaHcq4cFrG:ZNMUdbazcwfaxakaHcC4cFrG:ZNMUdbazc;abfhza3cufg3mbxdkkaQcCfhzinazc98fgHaHIdbazIdbgk:vUdbazc94fgHaHIdbak:vUdbazctfgHaHIdbak:vUdbazc;abfhza3cufg3mbkkcbhsdndnarcd9imbarcufh3aEarcdtfhadnabmbaKcefg8Mararcefgz2fh8JaKazfhba8MaLfh8Ecbhscbh8Kina8Kar2h8La8Mheabh8Aa8Eh8Fa8Jh5cbhXindnaEaXa8LfgqcdtgzfgHclfydbaHydbGaaazfgzydbGazclfydbGcuSmbclcbaKaqar2fgzarfRbbEazRbbcb9hVczcbazaLfgzRbbEVc;abcbazarfRbbEVhPaehza8AhHa8Fhqa5hva3hQindnaPclcbaHRbbEazRbbcb9hVczcbaqRbbEVc;abcbavRbbEVgPcetVgCTmbaCcFeSmbasaCRb;W;p:cjbfhskazcefhzaHcefhHaqcefhqavcefhvaQcufgQmbkkaearfhea8Aarfh8Aa8Farfh8Fa5arfh5aXcefgXa39hmbka8MaLfh8MabaLfhba8EaLfh8Ea8JaLfh8Ja8Kcefg8Ka39hmbxdkkJbbjZaO:vgkakJk;x8J88NNh8RawcdGh8EaDIdwhkaDIdlhxaDIdbhmcbhscbhPinaPar2h8KcbhvindnaEava8KfgqcdtgzfgHclfydbaHydbGaaazfgzydbGazclfydbGcuSmbcbh8AclcbaKaqar2fgYarfRbbEaYRbbcb9hVczcbaYaLfg8JRbbEVc;abcba8JarfRbbEVh8Lindna8LclcbaYa8Ag8Mcefg8AfgzarfRbbEazRbbcb9hVczcba8Ja8AfgzRbbEVc;abcbazarfRbbEVg8LcetVgCTmbaCcFeSmbcbhqdndndnaCRb;W;n:cjbcufPdebdka8ETmeaCcC2gz8Ve;W:L:cjbcltaz8Ve;Y:L:cjbcsGVh8FaKa8Mfh5cxhzaDcjefhHinaHaQaEa8Faz4gqce4ceGavfaqcd4ceGaPfar2fgXcdtfydbcotfa5aqceGfaXar2fRbbcotfcnfBdbaHclfhHazc98fgzc989hmbkaDydjegzIdyaDyd:megHIdyMaDyd:eegqIdyaDyd1egXIdyMMg8XaqIdwaXIdwMJbbbZNgANazIdUaHIdUMaqIdUaXIdUMMg8WMg8Sa8SMazIdaaHIdaMaqIdaaXIdaMMg8YaqIdzaXIdzMJbbbZNg8SNMa8SNazId8SaHId8SMaqId8SaXId8SMMgRa8SNazId80aHId80MaqId80aXId80MMg8UMg8Sa8SMazId3aHId3MaqId3aXId3MMg8VaqIdxaXIdxMJbbbZNg8SNMa8SNazId8KaHId8KMaqId8KaXId8KMMg8Za8SNazId8WaHId8WMaqId8WaXId8WMMg80Mg8Sa8SMazIdKaHIdKMaqIdKaXIdKMMgyaANMaANazId88aHId88MaqId88aXId88MMg8PMMM:lgIa8RazIdCaHIdCMaqIdCaXIdCMMN9Ea8XazIdwaHIdwMJbbbZNgANa8WMg8Sa8SMa8YazIdzaHIdzMJbbbZNg8SNMa8SNaRa8SNa8UMg8Sa8SMa8VazIdxaHIdxMJbbbZNg8SNMa8SNa8Za8SNa80Mg8Sa8SMayaANMaANa8PMMM:laIJ;d;1UZN9DGhqxekaKa8Mfh8FcbhzcrhHindnaCaz4ceGTmba8FazceGfazce4ceGavfazcd4aPfar2fgqar2fRbbgXcFeSmbaQaEaqcdtfydbcotfaXcotfc9efRbbaH4ceGTmbcbhqxdkaHcufhHcehqazcefgzcw9hmbkkaCcC2aqcq2fgH8Ve;W:L:cjbgzTmbaHc;Y:L:cjbfhqaKa8MfhCabasc8K2fhHindnasae9pmbaHaQaEazcD4ceGavfazcq4ceGaPfar2fgXcdtfydbcotfaCazcw4ceGfaXar2fRbbcotfgXc9ifIdbamMUdbaHclfaXc9mfIdbaxMUdbaHcwfaXc9qfIdbakMUdbaHcxfamaQaEazcv4ceGavfazco4ceGaPfar2fgXcdtfydbcotfaCazcl4ceGfaXar2fRbbcotfgXc9ifIdbMUdbaHczfaxaXc9mfIdbMUdbaHcCfakaXc9qfIdbMUdbaHcKfamaQaEazce4ceGavfazcd4ceGaPfar2fgXcdtfydbcotfaCazceGfaXar2fRbbcotfgzc9ifIdbMUdbaHc3faxazc9mfIdbMUdbaHcafakazc9qfIdbMUdbkaHc8KfhHascefhsaq8Vebhzaqcdfhqazmbkka8Aa39hmbkkavcefgva39hmbkaPcefgPa39hmbkaDyd2gYTmekaYcdtaDcxffc98fhzinazydbcbyd;C:L:cjbH:bjjjbbazc98fhzaYcufgYmbkkaDcjif8Kjjjjbask;Kxmiue99due99euz99eui99eud99dud99oudnalTmbaocd4hkaqcdGhxarc99fhqarcethmawawMhPcbhsindndnawavaiascdtfgoclfydbak2cdtfgzIdwgHavaoydbak2cdtfgOIdwgA:tgCaCNazIdbgXaOIdbgQ:tgLaLNazIdlgKaOIdlgY:tg8Aa8ANMMgEavaocwfydbak2cdtfgoIdwg3aA:tg5a5NaoIdbg8EaQ:tg8Fa8FNaoIdlgaaY:tghahNMMggaEag9EEgEa3aH:tgHaHNa8EaX:tgHaHNaaaK:tgHaHNMMgHaEaH9EE:rNgHaHMgH:lJbbb9p9DTmbaH:Ohoxekcjjjj94hokdnaLahNa8Aa8FN:tgHaHNa8Aa5NaCahN:tgXaXNaCa8FNaLa5N:tgKaKNMMg3Jbbbb9BmbJbbjZhEdnaoceaoce9kEgoamaoam9iEg8Jcd9imbJbbjZa8J:Z:vhEkarcb9imbaAaDIdw:th8KaYaDIdl:th8LaQaDIdb:th8Ma8Jcba8Jcb9kEh8NdnadTmbaHJbbjZa3:rgA:vgQNg3aAa8Jcefa8Jcdf2:Y:vgANh8EaKaQNgKaANhyaXaQNgXaXaANNh8PcbhIina8Jcba8Jcb9kEcefh8RaEaI:ZNgQaCNa8KMhgaQa8ANa8LMh8SaQaLNa8MMhRcbhzindndnaPaEaz:ZNgQahNa8SMgYNgH:lJbbb9p9DTmbaH:OhOxekcjjjj94hOkaOce91goaqaoaq6Eh8UdndnaPaQa5NagMgHNga:lJbbb9p9DTmbaa:Oh8Vxekcjjjj94h8Vka8Ua8Vce91goaqaoaq6Eg8Wcefar2fcefgoar2h8XdndnaPaQa8FNaRMgQNga:lJbbb9p9DTmbaa:Oh8Yxekcjjjj94h8Ykadaeaocdtfydbcotfaba8Yce91goaqaoaq6Eg8Zfa8XfcefRbbcotfgocnfa8Ucqta8ZcCtVa8WVBdbaoc9efg8Ua8URbbcea8YceGaOcetcdGVa8VcdtclGVtV86bbaoc9ifgOaQaANaOIdbMUdbaoc9mfgOaYaANaOIdbMUdbaoc9qfgOaHaANaOIdbMUdbaoc9ufgOaAaOIdbMUdbdnaxTmbaoc9yfgOa8PaOIdbMUdbaoc9CfgOaKayNaOIdbMUdbaoc9GfgOa3a8ENaOIdbMUdbaoc9KfgOaXayNaOIdbMUdbaoc9OfgOaXa8ENaOIdbMUdbaoc2fgOaKa8ENaOIdbMUdbaoc9WfgOaXaAa3aHNaXaQNaKaYNMMgY:mNgQNaOIdbMUdbaoctfgOaKaQNaOIdbMUdbaoc94fgOa3aQNaOIdbMUdbaoc98fgoaoIdbaYaQN:tUdbka8Razcefgz9hmbka8Jcufh8JaIa8NShoaIcefhIaoTmbxdkkcbh8Vina8Jcba8Jcb9kEcefh8UaEa8V:ZNgAaCNa8KMhYaAa8ANa8LMhHaAaLNa8MMhXcbhoindndnaPaEao:ZNgAahNaHMNgQ:lJbbb9p9DTmbaQ:Ohzxekcjjjj94hzkazce91gzaqazaq6EhzdndnaPaAa5NaYMNgQ:lJbbb9p9DTmbaQ:OhOxekcjjjj94hOkazaOce91gOaqaOaq6Ecefar2fcefar2hzdndnaPaAa8FNaXMNgA:lJbbb9p9DTmbaA:OhOxekcjjjj94hOkabaOce91gOaqaOaq6Efazfcefce86bba8Uaocefgo9hmbka8Jcufh8Ja8Va8NShoa8Vcefh8VaoTmbkkascifgsal6mbkkk:Nvezu8Jjjjjbcjd9Rgb8Kjjjjbcbheabcbcjdz:xjjjbhdc:W:H:cjbhbinabRbbgicC2glabcqf8Veb87e;4:L:cjbalabcdfgv8Peb83e;W:L:cjbaiabcefRbb86b;W;n:cjbadaifce86bbalavabcxfceaetc:F:d;avGEgi8Peb83e;6:L:cjbalai8Vew87e:c:M:cjbabcQfhbaecefgecK9hmbkcbhoinc;Y:L:cjbhrcbhvindnadavfgwRbbce9hmbavcC2c;W:L:cjbfhDcbhbcehqavc;W;n:cjbfhkinabcitc:G:H:cjbfhlcbhbcbheinaeavab4ceGalabfRbbtVheabcefgbcw9hmbkdnadaecFeGgxfgmRbbmbaxcC2c;W:L:cjbfhPcbhbcehsindnaDabcq2gif8VebgbTmbaraifheaPaifhiinaialabcl4csGfRbbcltalabcw4csGfRbbcwtValabcsGfRbbV87ebaicdfhiae8VebhbaecdfheabmbkkcehbasceGhecbhsaembkamce86bbaxakRbb86b;W;n:cjbkcehbaqceGhlcbhqalmbkawcd86bbkarcCfhravcefgvcjd9hmbkaocefgoci9hmbkcbhic;W:L:cjbhvincuhlavhbinalcefhlab8Vebheabcdfhbaembkaial86b;W;p:cjbavcCfhvaicefgicjd9hmbkadcjdf8Kjjjjbk9DeeuabcFeaicdtz:xjjjbhlcbhbdnadTmbindnalaeydbcdtfgiydbcu9hmbaiabBdbabcefhbkaeclfheadcufgdmbkkabk;Bidqui998Jjjjjbc;Wb9Rgl8Kjjjjbalcxfcbc;Kbz:xjjjb8Aadcd4adfhvcehoinaogrcethoarav6mbkalcuarcdtgoarcFFFFi0Ecbyd;y:L:cjbHjjjjbbgvBdxavcFeaoz:xjjjbhwdnadTmbaicd4hDarcufhqcbhkindndnawcbaeakaD2cdtfgrydlgiaicjjjj94SEgocH4ao7c:F:b:DD2cbarydbgxaxcjjjj94SEgocH4ao7c;D;O:B8J27cbarydwgmamcjjjj94SEgrcH4ar7c:3F;N8N27aqGgvcdtfgrydbgocuSmbam::hPai::hsax::hzcehiinaihrdnaeaoaD2cdtfgiIdbaz9CmbaiIdlas9CmbaiIdwaP9BmikarcefhiawavarfaqGgvcdtfgrydbgocu9hmbkkarakBdbakhokabakcdtfaoBdbakcefgkad9hmbkkalydxcbyd;C:L:cjbH:bjjjbbalc;Wbf8Kjjjjbk9teiucbcbyd;G:L:cjbgeabcifc98GfgbBd;G:L:cjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaik;LeeeudndnaeabVciGTmbabhixekdndnadcz9pmbabhixekabhiinaiaeydbBdbaiclfaeclfydbBdbaicwfaecwfydbBdbaicxfaecxfydbBdbaeczfheaiczfhiadc9Wfgdcs0mbkkadcl6mbinaiaeydbBdbaeclfheaiclfhiadc98fgdci0mbkkdnadTmbinaiaeRbb86bbaicefhiaecefheadcufgdmbkkabk;aeedudndnabciGTmbabhixekaecFeGc:b:c:ew2hldndnadcz9pmbabhixekabhiinaialBdbaicxfalBdbaicwfalBdbaiclfalBdbaiczfhiadc9Wfgdcs0mbkkadcl6mbinaialBdbaiclfhiadc98fgdci0mbkkdnadTmbinaiae86bbaicefhiadcufgdmbkkabk9teiucbcbyd;G:L:cjbgeabcrfc94GfgbBd;G:L:cjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaikTeeucbabcbyd;G:L:cjbge9Rcifc98GaefgbBd;G:L:cjbdnabZbcztge9nmbabae9RcFFifcz4nb8Akk6eiucbhidnadTmbdninabRbbglaeRbbgv9hmeaecefheabcefhbadcufgdmbxdkkalav9Rhikaikk;0vdbcj:Gdk;yvFFuuFFuuFFuuFFuFFFuFFFuFbbbbbbbbebbbdbbbbbbbebbbebbbdbbbbbbbbbbbeeeeeebebbeebbebbebbbeeebbbbebbbbbbbbbbbbbbbbbbbeeeeeeebebbbeeebbeebbbbbebbbbbebebbbbbbbbbbbbbbbdiorbelvlbodveribbbbbbbbbbbbbbbbbbbbbbebbbbbbbbbbbbbbbbbbbbbibbbbbbbbbbbbbbbbbbbbbobbbbbbbbbbbbbbbbbbbbbrbaebbbbbbbbbbbbbbbbbbsd8We8YbbbbbbbhiaebbbbbbQe8Ke9cebbbbbbbbbbbbbbbbLb8KebbbbbbbbbbbbbbbbbbKbbbbbbbbbbbbbbbbbbbbbYeJbilbbbbbbbbbbbbbbbbEe80e8WlbbbbbbzlAbbbbbbb5eJdnibbbbbbai8Kbbbbbbb8Ee9ce8Ylcibbbb8Yebbbbbbbb8FdOlAdbbbbbb80e8Ylbbbbbb88eTi8KiJv8Jlbbbbbbbbbbbb89e9td8Kv9qibbbbndlvaibbbbZd8Li8KvbbbbbbJdTibbbbbb9Pe81b9GvoiBvbbbbbbbbbbbb9Re9JbvoWibbbbvibbbbbbbb9VeWi9Gvbbbbbb8WvBbbbbbbb9:b9ceBvbbbbbbbbbbbbbbbbubWibbbbbbbbbbbbbbbbbb;Wd9hvSrbbbbbbWl9NvbbbbbbFbbbbbbbbbbbbbbbbbbbbbFFuuFFuuFFuuFFuFFFuFFFuFbc;y:Ldkxebbbdbbb;W:Obb",e=new Uint8Array([32,0,65,2,1,106,34,33,3,128,11,4,13,64,6,253,10,7,15,116,127,5,8,12,40,16,19,54,20,9,27,255,113,17,42,67,24,23,146,148,18,14,22,45,70,69,56,114,101,21,25,63,75,136,108,28,118,29,73,115]);if(typeof WebAssembly!="object")return{supported:!1};var t,a=WebAssembly.instantiate(n(i),{}).then(function(x){t=x.instance,t.exports.__wasm_call_ctors()});function n(x){for(var M=new Uint8Array(x.length),w=0;w<x.length;++w){var v=x.charCodeAt(w);M[w]=v>96?v-97:v>64?v-39:v+4}for(var S=0,w=0;w<x.length;++w)M[S++]=M[w]<60?e[M[w]]:(M[w]-60)*64+M[++w];return M.buffer.slice(0,S)}function s(x){if(!x)throw new Error("Assertion failed")}function r(x){return new Uint8Array(x.buffer,x.byteOffset,x.byteLength)}function c(x,M,w,v){var S=t.exports.sbrk,E=S(w*4),R=S(w*v*4),I=new Uint8Array(t.exports.memory.buffer);I.set(r(M),R),x(E,R,w,v*4),I=new Uint8Array(t.exports.memory.buffer);var N=new Uint32Array(w);return new Uint8Array(N.buffer).set(I.subarray(E,E+w*4)),S(E-S(0)),N}function o(x,M,w){var v=t.exports.sbrk,S=v(M.length*4),E=v(w*4),R=new Uint8Array(t.exports.memory.buffer),I=r(M);R.set(I,S);var N=x(E,S,M.length,w);R=new Uint8Array(t.exports.memory.buffer);var C=new Uint32Array(w);new Uint8Array(C.buffer).set(R.subarray(E,E+w*4)),v(S-v(0));for(var L=0;L<M.length;++L)M[L]=C[M[L]];return[C,N]}function h(x){for(var M=0,w=0;w<x.length;++w){var v=x[w];M=M<v?v:M}return M}function d(x,M,w,v,S,E,R,I,N){var C=t.exports.sbrk,L=C(4),F=C(w*4),U=C(S*E),D=C(w*4),H=new Uint8Array(t.exports.memory.buffer);H.set(r(v),U),H.set(r(M),D);var G=x(F,D,w,U,S,E,R,I,N,L);H=new Uint8Array(t.exports.memory.buffer);var V=new Uint32Array(G);r(V).set(H.subarray(F,F+G*4));var $=new Float32Array(1);return r($).set(H.subarray(L,L+4)),C(L-C(0)),[V,$[0]]}function b(x,M,w,v,S,E,R,I,N,C,L,F,U){var D=t.exports.sbrk,H=D(4),G=D(w*4),V=D(S*E),$=D(S*I),ne=D(N.length*4),Ie=D(w*4),P=C?D(S):0,X=new Uint8Array(t.exports.memory.buffer);X.set(r(v),V),X.set(r(R),$),X.set(r(N),ne),X.set(r(M),Ie),C&&X.set(r(C),P);var ae=x(G,Ie,w,V,S,E,$,I,ne,N.length,P,L,F,U,H);X=new Uint8Array(t.exports.memory.buffer);var be=new Uint32Array(ae);r(be).set(X.subarray(G,G+ae*4));var ie=new Float32Array(1);return r(ie).set(X.subarray(H,H+4)),D(H-D(0)),[be,ie[0]]}function m(x,M,w,v,S,E,R,I,N,C,L,F,U){var D=t.exports.sbrk,H=D(4),G=D(S*E),V=D(S*I),$=D(N.length*4),ne=D(w*4),Ie=C?D(S):0,P=new Uint8Array(t.exports.memory.buffer);P.set(r(v),G),P.set(r(R),V),P.set(r(N),$),P.set(r(M),ne),C&&P.set(r(C),Ie);var X=x(ne,w,G,S,E,V,I,$,N.length,Ie,L,F,U,H);P=new Uint8Array(t.exports.memory.buffer),r(M).set(P.subarray(ne,ne+X*4)),r(v).set(P.subarray(G,G+S*E)),r(R).set(P.subarray(V,V+S*I));var ae=new Float32Array(1);return r(ae).set(P.subarray(H,H+4)),D(H-D(0)),[X,ae[0]]}function u(x,M,w,v){var S=t.exports.sbrk,E=S(w*v),R=new Uint8Array(t.exports.memory.buffer);R.set(r(M),E);var I=x(E,w,v);return S(E-S(0)),I}function p(x,M,w,v,S,E,R,I){var N=t.exports.sbrk,C=N(I*4),L=N(w*v),F=S?N(w*E):0,U=new Uint8Array(t.exports.memory.buffer);U.set(r(M),L),S&&U.set(r(S),F);var D=x(C,L,w,v,F,E,R,I);U=new Uint8Array(t.exports.memory.buffer);var H=new Uint32Array(D);return r(H).set(U.subarray(C,C+D*4)),N(C-N(0)),H}function g(x,M,w,v,S,E,R,I,N){var C=t.exports.sbrk,L=C(4),F=C(w*4),U=C(S*E),D=C(w*4),H=R?C(S):0,G=new Uint8Array(t.exports.memory.buffer);G.set(r(v),U),G.set(r(M),D),R&&G.set(r(R),H);var V=x(F,D,w,U,S,E,H,I,N,L);G=new Uint8Array(t.exports.memory.buffer);var $=new Uint32Array(V);r($).set(G.subarray(F,F+V*4));var ne=new Float32Array(1);return r(ne).set(G.subarray(L,L+4)),C(L-C(0)),[$,ne[0]]}function f(x,M,w,v,S,E,R){var I=t.exports.sbrk,N=I(w*4),C=I(S*E),L=I(w*4),F=new Uint8Array(t.exports.memory.buffer);F.set(r(v),C),F.set(r(M),L);var U=x(N,L,w,C,S,E,R);F=new Uint8Array(t.exports.memory.buffer);var D=new Uint32Array(U);return r(D).set(F.subarray(N,N+U*4)),I(N-I(0)),D}function l(x,M,w,v,S,E){var R=t.exports.sbrk,I=R(w.byteLength),N=R(M.byteLength),C=new Uint8Array(t.exports.memory.buffer);C.set(r(w),I),C.set(r(M),N);var L=w.byteLength/v,F=x(0,0,N,M.length,I,L,v,S,E),U=R(F*9*4),D=x(U,F,N,M.length,I,L,v,S,E);s(D<=F),C=new Uint8Array(t.exports.memory.buffer);var H=new Float32Array(D*9);return r(H).set(C.subarray(U,U+H.byteLength)),R(I-R(0)),H}var y={LockBorder:1,Sparse:2,ErrorAbsolute:4,Prune:8,Regularize:16,Permissive:32,RegularizeLight:64,PreserveFolds:128,ErrorClamped:256,_InternalDebug:1<<30},_={Shell:1,Solve:2,Thicken:0,_InternalDebug:1<<30};return{ready:a,supported:!0,compactMesh:function(x){s(x instanceof Uint32Array||x instanceof Int32Array||x instanceof Uint16Array||x instanceof Int16Array),s(x.length%3==0);var M=x.BYTES_PER_ELEMENT==4?x:new Uint32Array(x),w=o(t.exports.meshopt_optimizeVertexFetchRemap,M,h(x)+1);if(x!==M)for(var v=0;v<M.length;++v)x[v]=M[v];return w},generatePositionRemap:function(x,M){return s(x instanceof Float32Array),s(x.length%M==0),s(M>=3),c(t.exports.meshopt_generatePositionRemap,x,x.length/M,M)},simplify:function(x,M,w,v,S,E){s(x instanceof Uint32Array||x instanceof Int32Array||x instanceof Uint16Array||x instanceof Int16Array),s(x.length%3==0),s(M instanceof Float32Array),s(M.length%w==0),s(w>=3),s(v>=0&&v<=x.length),s(v%3==0),s(S>=0);for(var R=0,I=0;I<(E?E.length:0);++I)s(E[I]in y),R|=y[E[I]];var N=x.BYTES_PER_ELEMENT==4?x:new Uint32Array(x),C=d(t.exports.meshopt_simplify,N,x.length,M,M.length/w,w*4,v,S,R);return C[0]=x instanceof Uint32Array?C[0]:new x.constructor(C[0]),C},simplifyWithAttributes:function(x,M,w,v,S,E,R,I,N,C){s(x instanceof Uint32Array||x instanceof Int32Array||x instanceof Uint16Array||x instanceof Int16Array),s(x.length%3==0),s(M instanceof Float32Array),s(M.length%w==0),s(w>=3),s(v instanceof Float32Array),s(v.length==S*(M.length/w)),s(S>=0),s(R==null||R instanceof Uint8Array),s(R==null||R.length==M.length/w),s(I>=0&&I<=x.length),s(I%3==0),s(N>=0),s(Array.isArray(E)),s(S>=E.length),s(E.length<=32);for(var L=0;L<E.length;++L)s(E[L]>=0);for(var F=0,L=0;L<(C?C.length:0);++L)s(C[L]in y),F|=y[C[L]];var U=x.BYTES_PER_ELEMENT==4?x:new Uint32Array(x),D=b(t.exports.meshopt_simplifyWithAttributes,U,x.length,M,M.length/w,w*4,v,S*4,new Float32Array(E),R,I,N,F);return D[0]=x instanceof Uint32Array?D[0]:new x.constructor(D[0]),D},simplifyWithUpdate:function(x,M,w,v,S,E,R,I,N,C){s(x instanceof Uint32Array||x instanceof Int32Array||x instanceof Uint16Array||x instanceof Int16Array),s(x.length%3==0),s(M instanceof Float32Array),s(M.length%w==0),s(w>=3),s(v instanceof Float32Array),s(v.length==S*(M.length/w)),s(S>=0),s(R==null||R instanceof Uint8Array),s(R==null||R.length==M.length/w),s(I>=0&&I<=x.length),s(I%3==0),s(N>=0),s(Array.isArray(E)),s(S>=E.length),s(E.length<=32);for(var L=0;L<E.length;++L)s(E[L]>=0);for(var F=0,L=0;L<(C?C.length:0);++L)s(C[L]in y),F|=y[C[L]];var U=x.BYTES_PER_ELEMENT==4?x:new Uint32Array(x),D=m(t.exports.meshopt_simplifyWithUpdate,U,x.length,M,M.length/w,w*4,v,S*4,new Float32Array(E),R,I,N,F);if(x!==U)for(var L=0;L<D[0];++L)x[L]=U[L];return D},getScale:function(x,M){return s(x instanceof Float32Array),s(x.length%M==0),s(M>=3),u(t.exports.meshopt_simplifyScale,x,x.length/M,M*4)},simplifyPoints:function(x,M,w,v,S,E){return s(x instanceof Float32Array),s(x.length%M==0),s(M>=3),s(w>=0&&w<=x.length/M),v?(s(v instanceof Float32Array),s(v.length%S==0),s(S>=3),s(x.length/M==v.length/S),p(t.exports.meshopt_simplifyPoints,x,x.length/M,M*4,v,S*4,E||0,w)):p(t.exports.meshopt_simplifyPoints,x,x.length/M,M*4,void 0,0,0,w)},simplifySloppy:function(x,M,w,v,S,E){s(x instanceof Uint32Array||x instanceof Int32Array||x instanceof Uint16Array||x instanceof Int16Array),s(x.length%3==0),s(M instanceof Float32Array),s(M.length%w==0),s(w>=3),s(v==null||v instanceof Uint8Array),s(v==null||v.length==M.length/w),s(S>=0&&S<=x.length),s(S%3==0),s(E>=0);var R=x.BYTES_PER_ELEMENT==4?x:new Uint32Array(x),I=g(t.exports.meshopt_simplifySloppy,R,x.length,M,M.length/w,w*4,v,S,E);return I[0]=x instanceof Uint32Array?I[0]:new x.constructor(I[0]),I},simplifyPrune:function(x,M,w,v){s(x instanceof Uint32Array||x instanceof Int32Array||x instanceof Uint16Array||x instanceof Int16Array),s(x.length%3==0),s(M instanceof Float32Array),s(M.length%w==0),s(w>=3),s(v>=0);var S=x.BYTES_PER_ELEMENT==4?x:new Uint32Array(x),E=f(t.exports.meshopt_simplifyPrune,S,x.length,M,M.length/w,w*4,v);return E=x instanceof Uint32Array?E:new x.constructor(E),E},remesh:function(x,M,w,v,S){s(x instanceof Uint32Array||x instanceof Int32Array||x instanceof Uint16Array||x instanceof Int16Array),s(x.length%3==0),s(M instanceof Float32Array),s(M.length%w==0),s(w>=3),s(v>=4&&v<=256);for(var E=0,R=0;R<(S?S.length:0);++R)s(S[R]in _),E|=_[S[R]];var I=x.BYTES_PER_ELEMENT==4?x:new Uint32Array(x);return l(t.exports.meshopt_remesh,I,M,w*4,v,E)}}})();var d1=(function(){var i="b9H79Tebbbe:neP9Geueu9Geub9Gbb9Giuuueu9Gmuuuuuuuuuuu9999eu9Gouuuuuueu9Gruuuuuuub9Gxuuuuuuuuuuuueu9Gxuuuuuuuuuuu99eu9GPuuuuuuuuuuuuu99b9Gouuuuuub9Gwuuuuuuuub9Gvuuuuub9GluuuubiQXdilvorwDqokoqxmbiibeilve9Weiiviebeoweuecj:Gdkr;Zeqo9TW9T9VV95dbH9F9F939H79T9F9J9H229F9Jt9VV7bb8A9TW79O9V9Wt9F9I919P29K9nW79O2Wt79c9V919U9KbeY9TW79O9V9Wt9F9I919P29K9nW79O2Wt7S2W94bd39TW79O9V9Wt9F9I919P29K9nW79O2Wt79t9W9Ht9P9H2bo39TW79O9V9Wt9F9J9V9T9W91tWJ2917tWV9c9V919U9K7bw39TW79O9V9Wt9F9J9V9T9W91tW9nW79O2Wt9c9V919U9K7bkE9TW79O9V9Wt9F9J9V9T9W91tW9t9W9OWVW9c9V919U9K7bxL9TW79O9V9Wt9F9V9Wt9P9T9P96W9nW79O2WtbPl79IV9RbsDwebcekdOAq;W:leXdbkIbabaec9:fgefcufae9Ugeabci9Uadfcufad9Ugbaeab0Ek:88JDPue99eux99due99euo99iu8Jjjjjbc:WD9Rgm8KjjjjbdndnalmbcbhPxekamc:Cwfcbc;Kbz:rjjjb8AcuaocdtgsaocFFFFi0Ehzcbyd;0:G:cjbhHdndnalcb9imbaoal9nmbamazaHHjjjjbbgHBd:CwamceBd;8wamazcbyd;0:G:cjbHjjjjbbgOBd:GwamcdBd;8wamcualcdtalcFFFFi0Ecbyd;0:G:cjbHjjjjbbgABd:KwamciBd;8waihzalhsinaHazydbcdtfcbBdbazclfhzascufgsmbkaihzalhsinaHazydbcdtfgCaCydbcefBdbazclfhzascufgsmbkaihzalhCcbhXindnaHazydbcdtgQfgsydbcb9imbaOaQfaXBdbasasydbgQcjjjj94VBdbaQaXfhXkazclfhzaCcufgCmbkalci9UhLdnalci6mbcbhzaihsinascwfydbhCasclfydbhXaOasydbcdtfgQaQydbgQcefBdbaAaQcdtfazBdbaOaXcdtfgXaXydbgXcefBdbaAaXcdtfazBdbaOaCcdtfgCaCydbgCcefBdbaAaCcdtfazBdbascxfhsaLazcefgz9hmbkkaihzalhsindnaHazydbcdtgCfgXydbgQcu9kmbaXaQcFFFFrGgQBdbaOaCfgCaCydbaQ9RBdbkazclfhzascufgsmbxdkkamazaHHjjjjbbgHBd:CwamceBd;8wamazcbyd;0:G:cjbHjjjjbbgOBd:GwamcdBd;8wamcualcdtalcFFFFi0Ecbyd;0:G:cjbHjjjjbbgABd:KwamciBd;8waHcbasz:rjjjbhXaihzalhsinaXazydbcdtfgCaCydbcefBdbazclfhzascufgsmbkalci9UhLdnaoTmbcbhzaOhsaXhCaohQinasazBdbasclfhsaCydbazfhzaCclfhCaQcufgQmbkkdnalci6mbcbhzaihsinascwfydbhCasclfydbhQaOasydbcdtfgKaKydbgKcefBdbaAaKcdtfazBdbaOaQcdtfgQaQydbgQcefBdbaAaQcdtfazBdbaOaCcdtfgCaCydbgCcefBdbaAaCcdtfazBdbascxfhsaLazcefgz9hmbkkaoTmbcbhzaohsinaOazfgCaCydbaXazfydb9RBdbazclfhzascufgsmbkkamaLcbyd;0:G:cjbHjjjjbbgzBd:OwamclBd;8wazcbaLz:rjjjbhYamcuaLcK2alcjjjjd0Ecbyd;0:G:cjbHjjjjbbg8ABd:SwamcvBd;8wJbbbbhEdnalci6g3mbarcd4hKaihsa8AhzaLhrJbbbbh5inavasclfydbaK2cdtfgCIdlh8EavasydbaK2cdtfgXIdlhEavascwfydbaK2cdtfgQIdlh8FaCIdwhaaXIdwhhaQIdwhgazaCIdbg8JaXIdbg8KMaQIdbg8LMJbbnn:vUdbazclfaXIdlaCIdlMaQIdlMJbbnn:vUdbaQIdwh8MaCIdwh8NaXIdwhyazcxfa8EaE:tg8Eagah:tggNaaah:tgaa8FaE:tghN:tgEJbbbbJbbjZa8Ja8K:tg8FahNa8Ea8La8K:tg8KN:tghahNaEaENaaa8KNa8FagN:tgEaENMMg8K:rg8E:va8KJbbbb9BEg8KNUdbazczfaEa8KNUdbazcCfaha8KNUdbazcwfa8Maya8NMMJbbnn:vUdba5a8EMh5ascxfhsazcKfhzarcufgrmbka5aL:Z:vJbbbZNhEkamcuaLcdtalcFFFF970Ecbyd;0:G:cjbHjjjjbbgCBd:WwamcoBd;8waq:Zhhdna3mbcbhzaChsinasazBdbasclfhsaLazcefgz9hmbkkaEahNhhamcuaLcltalcFFFFd0Ecbyd;0:G:cjbHjjjjbbg8PBd:0wamcrBd;8wcba8Pa8AaCaLcbz:djjjb8AJFFuuh8MJFFuuh8NJFFuuhydnalci6mbJFFuuhya8AhzaLhsJFFuuh8NJFFuuh8MinazcwfIdbgEa8Ma8MaE9EEh8MazclfIdbgEa8Na8NaE9EEh8NazIdbgEayayaE9EEhyazcKfhzascufgsmbkkah:rhEamaocetgzcuaocu9kEcbyd;0:G:cjbHjjjjbbgCBd:4wdndnaoal9nmbaihzalhsinaCazydbcetfcFFi87ebazclfhzascufgsmbxdkkaCcFeazz:rjjjb8AkaEJbbbZNh8JcuhIdnalci6mbcbhsJFFuuhEa8AhzcuhIinazcwfIdba8M:tghahNazIdbay:tghahNazclfIdba8N:tghahNMM:rghaEaIcuSahaE9DVgXEhEasaIaXEhIazcKfhzaLascefgs9hmbkkamczfcbcjwz:rjjjb8Aam9cb83iwam9cb83ibaxa8JNh8RJbbjZak:th8Lcbh8SJbbbbhRJbbbbh8UJbbbbh8VJbbbbh8WJbbbbh8XJbbbbh8Ycbh8ZcbhPinJbbbbhEdna8STmbJbbjZa8S:Z:vhEkJbbbbhhdna8Ya8YNa8Wa8WNa8Xa8XNMMg8KJbbbb9BmbJbbjZa8K:r:vhhka8VaENh8Ka8UaENh5aRaENh8EaIhLdndndndndna8SaPVTmbamydwg80Tmea8YahNh8Fa8XahNhaa8WahNhgaeamydbcdtfh81cbh3JFFuuhEcvhQcuhLindnaHa81a3cdtfydbcdtgzfydbgvTmbaAaOazfydbcdtfhsindndnaCaiasydbgKcx2fgzclfydbgrcetf8Vebcs4aCazydbgXcetf8Vebcs4faCazcwfydbglcetf8Vebcs4fgombcbhzxekcehzaHaXcdtfydbgXceSmbcehzaHarcdtfydbgrceSmbcehzaHalcdtfydbglceSmbdnarcdSaXcdSfalcdSfcd6mbaocefhzxekaocdfhzkdnazaQ9kmba8AaKcK2fgXIdwa8K:tghahNaXIdba8E:tghahNaXIdla5:tghahNMM:ra8J:va8LNJbbjZMJ9VO:d86JbbjZaXIdCa8FNaXIdxagNaaaXIdzNMMakN:tghahJ9VO:d869DENghaEazaQ6ahaE9DVgXEhEaKaLaXEhLazaQaXEhQkasclfhsavcufgvmbkka3cefg3a809hmbkkaLcu9hmekama8KUd:ODama5Ud:KDama8EUd:GDamcuBd:qDamcFFF;7rBdjDa8Pcba8AaYamc:GDfamc:qDfamcjDfz:ejjjbamyd:qDhLdndnaxJbbbb9ETmba8SaD6mbaLcuSmeceh3amIdjDa8R9EmixdkaLcu9hmekdna8STmbabaPcltfgHam8Piw83dwaHam8Pib83dbaPcefhPkc3hHinamc:CwfaHfydbcbyd;4:G:cjbH:bjjjbbaHc98fgHc989hmbxvkkcbh3a8Saq9pmbamydwaCaiaLcx2fgzydbcetf8Vebcs4aCazcwfydbcetf8Vebcs4faCazclfydbcetf8Vebcs4ffaw9nmekcbhzcbhsdna8ZTmbcbhsamczfhXinamczfascdtfaXydbgQBdbaXclfhXasaYaQfRbbTfhsa8Zcufg8ZmbkkamydwhlamydbhXam9cu83i:GDam9cu83i:ODam9cu83i:qDam9cu83i:yDinamcjDfazfcFFF;7rBdbazclfgzcz9hmbkasc;8easclfc:bd6Eg8Zcdth80dnalTmbaeaXcdtfhocbhrindnaHaoarcdtfydbcdtgzfydbgvTmbaAaOazfydbcdtfhscuhQcuhzinaHaiasydbgKcx2fgXclfydbcdtfydbaHaXydbcdtfydbfaHaXcwfydbcdtfydbfgXazaXaz6gXEhzaKaQaXEhQasclfhsavcufgvmbkaQcuSmba8AaQcK2fgsIdwa8M:tgEaENasIdbay:tgEaENasIdla8N:tgEaENMM:rhEcbhsindndnazamc:qDfasfgvydbgX6mbazaX9hmeaEamcjDfasfIdb9FTmekavazBdbamc:GDfasfaQBdbamcjDfasfaEUdbxdkasclfgscz9hmbkkarcefgral9hmbkkamczfa80fhQcbhzcbhsindnamc:GDfazfydbgXcuSmbaQascdtfaXBdbascefhskazclfgzcz9hmbkasa8Zfg8ZTmbJFFuuhhcuhKamczfhza8ZhvcuhQina8AazydbgXcK2fgsIdwa8M:tgEaENasIdbay:tgEaENasIdla8N:tgEaENMM:rhEdndnaHaiaXcx2fgsclfydbcdtfydbaHasydbcdtfydbfaHascwfydbcdtfydbfgsaQ6mbasaQ9hmeaEah9DTmekaEhhashQaXhKkazclfhzavcufgvmbkaKcuSmbaKhLkdnamaiaLcx2fgrydbarclfydbarcwfydbaCabaeadaPawaqa3z:fjjjbTmbaPcefhPJbbbbhRJbbbbh8UJbbbbh8VJbbbbh8WJbbbbh8XJbbbbh8YkcbhXinaAaOaraXcdtfydbcdtgsfydbcdtfgKhzaHasfgvydbgQhsdnaQTmbdninazydbaLSmeazclfhzascufgsTmdxbkkazaKaQcdtfc98fydbBdbavavydbcufBdbkaXcefgXci9hmbka8AaLcK2fgzIdbhEazIdlhhazIdwh8KazIdxh5azIdzh8EazIdCh8FaYaLfce86bba8Ya8FMh8Ya8Xa8EMh8Xa8Wa5Mh8Wa8Va8KMh8Va8UahMh8UaRaEMhRamydxh8Sxbkkamc:WDf8KjjjjbaPkjoivuv99lu8Jjjjjbca9Rgo8Kjjjjbdndnalcw0mbaiydbhraeabcitfgwalcdtciVBdlawarBdbdnalcd6mbaiclfhralcufhDawcxfhwinarydbhqawcuBdbawc98faqBdbawcwfhwarclfhraDcufgDmbkkalabfhwxekcbhqaocbBdKao9cb83izaocbBdwao9cb83ibJbbjZhkJbbjZhxinadaiaqcdtfydbcK2fhDcbhwinaoczfawfgraDawfIdbgmarIdbgP:tgsaxNaPMgPUdbaoawfgrasamaP:tNarIdbMUdbawclfgwcx9hmbkJbbjZakJbbjZMgk:vhxaqcefgqal9hmbkcbhradcbcecdaoIdlgmaoIdwgP9GEgwaoIdbgsaP9GEawasam9GEgzcdtgwfhHaoczfawfIdbhmaihwalhDinaiarcdtfgqydbhOaqawydbgABdbawaOBdbawclfhwaraHaAcK2fIdbam9DfhraDcufgDmbkdndnarcv6mbavc8X9kmbaralc98f6mekaiydbhraeabcitfgwalcdtciVBdlawarBdbaiclfhralcufhDawcxfhwinarydbhqawcuBdbawc98faqBdbawcwfhwarclfhraDcufgDmbkalabfhwxekaeabcitfgwamUdbawawydlc98GazVBdlabcefaeadaiaravcefgqz:djjjbhDawawydlciGaDabcu7fcdtVBdlaDaeadaiarcdtfalar9Raqz:djjjbhwkaocaf8Kjjjjbawk;Oddvue99dninabaecitfgrydlgwcd4gDTmednawciGgqci9hmbcihqdnawcl6mbabaecitfhbcbheawhqcehkindnaiabydbgDfRbbmbcbhkadaDcK2fgwIdwalIdw:tgxaxNawIdbalIdb:tgxaxNawIdlalIdl:tgxaxNMM:rgxaoIdb9DTmbaoaxUdbavaDBdbarydlhqkabcwfhbaecefgeaqcd46mbkakceGTmikaraqciGBdlskdnabcbaDalaqcdtfIdbarIdb:tgxJbbbb9FEgwaD7aecefgDfgecitfydlabawaDfgDcitfydlVci0mbaraqBdlkabaDadaialavaoz:ejjjbax:laoIdb9Fmbkkkjlevudndnabydwgxaladcetfgm8Vebcs4alaecetfgP8Vebgscs4falaicetfgz8Vebcs4ffaD0mbakmbcbhDabydxaq6mekavawcltfgxab8Pdw83dwaxab8Pdb83dbabydbhDdnabydwgwTmbaoaDcdtfhxawhsinalaxydbcetfcFFi87ebaxclfhxascufgsmbkkabaDawfBdbabydxhxab9cb83dwababydlaxci2fBdlaP8VebhscehDcbhxkdnascztcz91cu9kmbabaxcefBdwaPax87ebaoabydbcdtfaxcdtfaeBdbkdnam8Uebcu9kmbababydwgxcefBdwamax87ebaoabydbcdtfaxcdtfadBdbkdnaz8Uebcu9kmbababydwgxcefBdwazax87ebaoabydbcdtfaxcdtfaiBdbkarabydlfabydxci2faPRbb86bbarabydlfabydxci2fcefamRbb86bbarabydlfabydxci2fcdfazRbb86bbababydxcefBdxaDk:mPrHue99eue99eue99iu8Jjjjjbc;W;Gb9Rgx8KjjjjbdndnalmbcbhmxekcbhPaxc:m;Gbfcbc;Kbz:rjjjb8Aaxcualci9UgscltascjjjjiGEcbyd;0:G:cjbHjjjjbbgzBd:m9GaxceBd;S9GaxcuascK2gHcKfalcpFFFe0Ecbyd;0:G:cjbHjjjjbbgOBd:q9GaxcdBd;S9Gdnalci6gAmbarcd4hCascdthXaOhQazhLinavaiaPcx2fgrydwaC2cdtfhKavarydlaC2cdtfhYavarydbaC2cdtfh8AcbhraLhEinaQarfgma8Aarfg3Idbg5aYarfg8EIdbg8Fa5a8F9DEg5UdbamaKarfgaIdbg8Fa5a8Fa59DEg8FUdbamcxfgma3Idbg5a8EIdbgha5ah9EEg5UdbamaaIdbgha5aha59EEg5UdbaEa8Fa5MJbbbZNUdbaEaXfhEarclfgrcx9hmbkaQcKfhQaLclfhLaPcefgPas9hmbkkaOaHfgr9cb83dbar9cb83dzar9cb83dwaxcuascx2gralc:bjjjl0Ecbyd;0:G:cjbHjjjjbbgHBdN9GaxciBd;S9GascdthgazarfhvaxcwVhPaxclVhCaHh8Jazh8KcbhLinaxcbcj;Gbz:rjjjbhEaLas2cdthadnaAmba8Khrash3inaEarydbgmc8F91cjjjj94Vam7gmcQ4cx2fg8Ea8EydwcefBdwaEamcd4cFrGcx2fg8Ea8EydbcefBdbaEamcx4cFrGcx2fgmamydlcefBdlarclfhra3cufg3mbkkazaafh8AaHaafhXcbhmcbh3cbh8EcbhainaEamfgrydbhQara3BdbarcwfgKydbhYaKaaBdbarclfgrydbhKara8EBdbaQa3fh3aYaafhaaKa8Efh8Eamcxfgmcj;Gb9hmbkdnaAmbcbhravhminamarBdbamclfhmasarcefgr9hmbkavhrashminaEa8Aarydbg3cdtfydbg8Ec8F91a8E7cd4cFrGcx2fg8Ea8Eydbg8EcefBdbaXa8Ecdtfa3Bdbarclfhramcufgmmbka8JhrashminaCa8Aarydbg3cdtfydbg8Ec8F91a8E7cx4cFrGcx2fg8Ea8Eydbg8EcefBdbava8Ecdtfa3BdbarclfhramcufgmmbkavhrashminaPa8Aarydbg3cdtfydbg8Ec8F91cjjjj94Va8E7cQ4cx2fg8Ea8Eydbg8EcefBdbaXa8Ecdtfa3Bdbarclfhramcufgmmbkka8Jagfh8Ja8Kagfh8KaLcefgLci9hmbkaEaocetgrcuaocu9kEcbyd;0:G:cjbHjjjjbbgKBd:y9GaEclBd;S9Gdndnaoal9nmbaihralhminaKarydbcetfcFFi87ebarclfhramcufgmmbxdkkaKcFearz:rjjjb8Akcbh8EaEascbyd;0:G:cjbHjjjjbbg8ABd:C9GaOaHaHascdtfaHascitfa8AascbazaKaiawaDaqakz:hjjjbdndnalci6mba8Ahrashmina8EarRbbfh8EarcefhramcufgmmbkaE9cb83iwaE9cb83ibalawc9:fgrfcufar9UgrasaDfcufaD9Ugmaram0EhYcbhmcbhra8Ehaincbh3dnarTmba8AarfRbbceSh3kamaEaiaHydbcx2fgQydbaQclfydbaQcwfydbaKabaeadamawaqa3a3ce7a8EaY9nVaaamfaY6VGz:fjjjbfhmaHclfhHaaa8AarfRbb9Rhaasarcefgr9hmbkaEydxTmeabamcltfgraE8Piw83dwaraE8Pib83dbamcefhmxekaE9cb83iwaE9cb83ibcbhmkczhrinaEc:m;Gbfarfydbcbyd;4:G:cjbH:bjjjbbarc98fgrc989hmbkkaxc;W;Gbf8Kjjjjbamk:wKDQue99iue99iul9:euw99iu8Jjjjjbc;qb9RgP8Kjjjjbaxhsaxhzdndnavax0gHmbdnavTmbcbhOaehzavhAinawaDazydbcx2fgCcwfydbcetfgX8VebhQawaCclfydbcetfgL8VebhKawaCydbcetfgC8VebhYaXce87ebaLce87ebaCce87ebaOaKcs4aYcs4faQcs4ffhOazclfhzaAcufgAmbkaehzavhAinawaDazydbcx2fgCcwfydbcetfcFFi87ebawaCclfydbcetfcFFi87ebawaCydbcetfcFFi87ebazclfhzaAcufgAmbkcehzaqhsaOaq0mekalce86bbalcefcbavcufz:rjjjb8AxekaPaiBdxaPadBdwaPaeBdlavakaqci9Ug8Aaka8Aak6EaHEgK9RhEaxaK9Rh3aKcufh5aKceth8EaKcdtgCc98fh8FavcitgOaC9Rarfc98fhaascufhhavcufhgaraOfh8JJbbjZas:Y:vh8KcbazceakaxSEg8Lcdtg8M9Rh8NJFFuuhycuh8PcbhIcbh8RinaPclfa8RcdtfydbhQaPcb8Pd:y:G:cjbg8S83i9iaPcb8Pd:q:G:cjbgR83inaPcb8Pd1:G:cjbg8U83iUaPcb8Pdj:G:cjbg8V83i8WaPa8S83iyaPaR83iaaPa8U83iKaPa8V83izaQavcdtgYfh8WcbhXinabaQaXcdtgLfydbcK2fhAcbhzinaPc8WfazfgCaAazfgOIdbg8XaCIdbg8Ya8Xa8Y9DEUdbaCczfgCaOcxfIdbg8XaCIdbg8Ya8Xa8Y9EEUdbazclfgzcx9hmbkaba8WaXcu7cdtfydbcK2fhAcbhzaPIdUh8ZaPId9ih80aPId80h81aPId9ehBaPId8Wh83aPIdnhUinaPczfazfgCaAazfgOIdbg8XaCIdbg8Ya8Xa8Y9DEUdbaCczfgCaOcxfIdbg8XaCIdbg8Ya8Xa8Y9EEUdbazclfgzcx9hmbkaraLfgza80a8Z:tg8XaUa83:tg8YNa8YaBa81:tg8ZNa8Za8XNMMUdbazaYfaPIdyaPIdK:tg8XaPIdaaPIdz:tg8YNa8YaPId8KaPIdC:tg8ZNa8Za8XNMMUdbaXcefgXav9hmbkcbh85dnaHmbcbhAaQhza8JhCavhXinawaDazydbcx2fgOcwfydbcetfgL8Vebh8WawaOclfydbcetfg858Vebh86awaOydbcetfgO8Vebh87aLce87eba85ce87ebaOce87ebaCaAa86cs4a87cs4fa8Wcs4ffgABdbazclfhzaCclfhCaXcufgXmbkavhCinawaDaQydbcx2fgzcwfydbcetfcFFi87ebawazclfydbcetfcFFi87ebawazydbcetfcFFi87ebaQclfhQaCcufgCmbka8Jh85kdndndndndndndndndndndnava8E6mba8Eax9nmeavavaK9UgzaK29Raza320mda5aE9pmqa85Th87ceh8WaEhQxwka5ag9pmDa8Eax9nmixokavaK6mea5aE9pmwcehQaEhXa85Tmixlka5ag6mlxrka5ag9pmokcbhQaghXa85mekJFFuuh8XcbhLa5hzindnazcefgCaK6mbaQavaC9RgOaK6GmbarazcdtfIdbg8YaC:YNaravaz9RcdtfaYfc94fIdbg8ZaO:YNMg80a8X9Embdndna8KaOahf:YNg81:lJbbb9p9DTmba81:OhAxekcjjjj94hAka8ZasaA2aO9R:YNh8Zdndna8Kazasf:YNg81:lJbbb9p9DTmba81:OhOxekcjjjj94hOkamasaO2aC9R:Ya8YNa8ZMNa80Mg8Ya8Xa8Ya8X9DgOEh8XaCaLaOEhLkaza8LfgzaX6mbxlkkJFFuuh8XcbhLaEhCaahAa8FhOaKhzindnazaK6mbaQaCaK6GmbaraOfIdbg8Yaz:YNaAIdbg8ZaC:YNMg80a8X9Embdndna8Ka85aOfydbgYahf:YNg81:lJbbb9p9DTmba81:Oh8Wxekcjjjj94h8Wkamasa8W2aY9R:Yg81a8YNa8Za81NMNa80Mg8Ya8Xa8Ya8X9DgYEh8XazaLaYEhLkaCa8L9RhCaAa8NfhAaOa8MfhOaza8LfgzcufaX6mbxikka85Th87cbh8WaghQkJFFuuh8XcbhLaEhCaahAa8FhOaKhzindnazazaK9UgXaK29RaXa320mbdna8WTmbaCaCaK9UgXaK29RaXa320mekaraOfIdbg8Yaz:YNaAIdbg8ZaC:YNMg80a8X9EmbazhXaChYdna87mba85aOfydbgXhYkdndna8KaYahf:YNg81:lJbbb9p9DTmba81:Oh86xekcjjjj94h86ka8Zasa862aY9R:YNh8Zdndna8KaXahf:YNg81:lJbbb9p9DTmba81:OhYxekcjjjj94hYkamasaY2aX9R:Ya8YNa8ZMNa80Mg8Ya8Xa8Ya8X9DgXEh8XazaLaXEhLkaCa8L9RhCaAa8NfhAaOa8MfhOaza8LfgzcufaQ6mbkkaLTmba8Xay9DTmba8XhyaLhIa8Rh8Pka8Rcefg8Rci9hmbkdndnaoc8X9kmba8Pcb9omeka8Acufh85cbhYindndndnavaY9RaxaYaxfav0Eg8WTmbcbhAaeaYcdtfgzhCa8WhXinawaDaCydbcx2fgOcwfydbcetfgQ8VebhbawaOclfydbcetfgL8VebhrawaOydbcetfgO8VebhKaQce87ebaLce87ebaOce87ebaAarcs4aKcs4fabcs4ffhAaCclfhCaXcufgXmbka8WhOinawaDazydbcx2fgCcwfydbcetfcFFi87ebawaCclfydbcetfcFFi87ebawaCydbcetfcFFi87ebazclfhzaOcufgOmbkaAaq0mekalaYfgzce86bbazcefcba8Wcufz:rjjjb8AxekalaYfgzce86bbazcefcba85z:rjjjb8Aa8Ah8Wka8WaYfgYav9pmdxbkkaravcdtg8WfhLdnaITmbaPclfa8PcdtfydbhzaIhCinaLazydbfcb86bbazclfhzaCcufgCmbkkdnavaI9nmbaPclfa8PcdtfydbaIcdtfhzavaI9RhCinaLazydbfce86bbazclfhzaCcufgCmbkkcbhYindnaYa8PSmbcbhzaraPclfaYcdtfydbgKa8Wz:qjjjbhCavhXaIhOinaKaOazaLaCydbgQfRbbgAEcdtfaQBdbaCclfhCaOaAfhOazaA9RcefhzaXcufgXmbkkaYcefgYci9hmbkabaeadaialaIaocefgCarawaDaqakaxamz:hjjjbabaeaIcdtgzfadazfaiazfalaIfavaI9RaCarawaDaqakaxamz:hjjjbkaPc;qbf8Kjjjjbk:Seeru8Jjjjjbc:q;ab9Rgo8Kjjjjbaoc:q8WfcFecjzz:rjjjb8AcbhrdnadTmbaehwadhDinaoarcdtfawydbgqBdbaoc:q8WfaqcFiGcdtfgkydbhxakaqBdbawclfhwaraxaq9hfhraDcufgDmbkkabaeadaoaraiavz:jjjjbaoc:q;abf8Kjjjjbk;Sqloud99euD998Jjjjjbc:W;ab9Rgr8KjjjjbdndnadTmbaocd4hwcbhDcbhqindnavaeclfydbaw2cdtfgkIdbavaeydbaw2cdtfgxIdbgm:tgPavaecwfydbaw2cdtfgsIdlaxIdlgz:tgHNakIdlaz:tgOasIdbam:tgAN:tgCaCNaOasIdwaxIdwgX:tgQNakIdwaX:tgOaHN:tgHaHNaOaANaPaQN:tgPaPNMMgOJbbbb9Bmbarc8WfaDcltfgkaCaO:rgO:vgCUdwakaPaO:vgPUdlakaHaO:vgHUdbakaCaXNaHamNazaPNMM:mUdxaDcefhDkaecxfheaqcifgqad6mbkab9cb83dyab9cb83daab9cb83dKab9cb83dzab9cb83dwab9cb83dbaDTmearcbBd8Sar9cb83iKar9cb83izarczfavalaoarc8Sfcbcraiz:kjjjbarIdKhQarIdChLarIdzhKar9cb83iwar9cb83ibararc8WfaDczarc8Sfcbcicbz:kjjjbJbbbbhmdnarIdwgzazNarIdbgHaHNarIdlgXaXNMMgCJbbbb9BmbJbbjZaC:r:vhmkazamNhCaXamNhXaHamNhHJbbjZhmarc8WfheaDhvinaecwfIdbaCNaeIdbaHNaXaeclfIdbNMMgzamazam9DEhmaeczfheavcufgvmbkabaQUdwabaLUdlabaKUdbabarId3UdxdndnamJ;n;m;m899FmbJbbbbhzarc8WfheinaecxfIdbaQaecwfIdbgPNaKaeIdbgONaLaeclfIdbgANMMMaCaPNaHaONaXaANMM:vgPazaPaz9EEhzaeczfheaDcufgDmbkabaCUd8KabaXUdaabaHUd3abaQaCazN:tUdKabaLaXazN:tUdCabaKaHazN:tUdzabJbbjZamamN:t:rgmUdydndnaCJbbj:;aCJbbj:;9GEgzJbbjZazJbbjZ9FEJbb;:9cNJbbbZJbbb:;aCJbbbb9GEMgz:lJbbb9p9DTmbaz:Ohexekcjjjj94hekabae86b8UdndnaXJbbj:;aXJbbj:;9GEgzJbbjZazJbbjZ9FEJbb;:9cNJbbbZJbbb:;aXJbbbb9GEMgz:lJbbb9p9DTmbaz:Ohvxekcjjjj94hvkabav86bRdndnaHJbbj:;aHJbbj:;9GEgzJbbjZazJbbjZ9FEJbb;:9cNJbbbZJbbb:;aHJbbbb9GEMgz:lJbbb9p9DTmbaz:Ohwxekcjjjj94hwkabaw86b8SdndnaecKtcK91:YJbb;:9c:vaC:t:lavcKtcK91:YJbb;:9c:vaX:t:lawcKtcK91:YJbb;:9c:vaH:t:lamMMMJbb;:9cNJbbjZMgm:lJbbb9p9DTmbam:Ohexekcjjjj94hekaecFbaecFb9iEhexekabcjjj;8iBdycFbhekabae86b8Vxekab9cb83dyab9cb83daab9cb83dKab9cb83dzab9cb83dwab9cb83dbkarc:W;abf8Kjjjjbk;7woDuo99eue99euv998Jjjjjbcje9Rgw8Kjjjjbawc;abfcbaocdtgDz:rjjjb8Aawc;GbfcbaDz:rjjjb8AawcafhDawhqaohkinaqcFFF97BdbaDcFFF;7rBdbaqclfhqaDclfhDakcufgkmbkavcd4hxaicd4hmdnadTmbaocx2hPcbhsinashzdnarTmbarascdtfydbhzkaeazam2cdtfgDIdwhHaDIdlhOaDIdbhAalazax2cdtfIdbhCcbhDawcafhqawc;Gbfhvawhkawc;abfhiinaCaDc:O:G:cjbfIdbaHNaDc:G:G:cjbfIdbaANaDc:K:G:cjbfIdbaONMMgXMhQazhLdnaXaC:tgXaqIdbgK9DgYmbavydbhLkavaLBdbazhLdnaQakIdbg8A9EmbaiydbhLa8AhQkaiaLBdbakaQUdbaqaXaKaYEUdbaiclfhiakclfhkavclfhvaqclfhqaPaDcxfgD9hmbkascefgsad9hmbkkJbbbbhQcbhLawc;GbfhDawc;abfhqcbhkinalaqydbgvax2cdtfIdbalaDydbgiax2cdtfIdbaeavam2cdtfgvIdwaeaiam2cdtfgiIdw:tgCaCNavIdbaiIdb:tgCaCNavIdlaiIdl:tgCaCNMM:rMMgCaQaCaQ9EgvEhQakaLavEhLaqclfhqaDclfhDaoakcefgk9hmbkJbbbbhCdnaeawc;abfaLcdtgqfydbgkam2cdtfgDIdwaeawc;Gbfaqfydbgvam2cdtfgqIdwgH:tgXaXNaDIdbaqIdbgA:tg8Aa8ANaDIdlaqIdlgE:tgOaONMMgKJbbbb9ETmbaK:rgCalakax2cdtfIdbMalavax2cdtfIdb:taCaCM:vhCkaQJbbbZNhKaXaCNaHMhHaOaCNaEMhOa8AaCNaAMhAdnadTmbcbhqarhkinaqhDdnarTmbakydbhDkdnalaDax2cdtfIdbg3aeaDam2cdtfgDIdwaH:tgQaQNaDIdbaA:tgCaCNaDIdlaO:tgXaXNMMg5:rgEMg8EaK9ETmbJbbbbh8Adna5Jbbbb9ETmba8EaK:taEaEM:vh8Aka8AaQNaHMhHa8AaXNaOMhOa8AaCNaAMhAa3aKaEMMJbbbZNhKkakclfhkadaqcefgq9hmbkkabaKUdxabaHUdwabaOUdlabaAUdbawcjef8Kjjjjbk:reevu8Jjjjjbcj8W9Rgr8Kjjjjbaici2hwcbhDdnaiTmbarhiawhqinaiaeadRbbgkcdtfydbBdbaDakcefgkaDak0EhDaiclfhiadcefhdaqcufgqmbkkabarawaeaDalaoz:jjjjbarcj8Wf8Kjjjjbk:Eeeeu8Jjjjjbca9Rgo8Kjjjjbab9cb83dyab9cb83daab9cb83dKab9cb83dzab9cb83dwab9cb83dbdnadTmbaocbBd3ao9cb83iwao9cb83ibaoaeadaialaoc3falEavcbalEcrcbz:kjjjbabao8Pib83dbabao8Piw83dwkaocaf8Kjjjjbk::meQu8Jjjjjbcjz9Rgv8KjjjjbcbhoavcjPfcbaez:rjjjb8Aavcjxfcbaez:rjjjb8AdnaiTmbadhoaihrinavcjxfaoRbbfgwawRbbcef86bbavcjxfaocefRbbfgwawRbbcef86bbavcjxfaocdfRbbfgwawRbbcef86bbaocifhoarcufgrmbkcbhDcjehoadhqcehkindndnalTmbcbhxcuhmaqhrakhwcuhPinawcufamaoavcjPfarcefRbbgsfRbb9RcFeGgzci6aoavcjPfarRbbgHfRbb9RcFeGgOci6faoavcjPfarcdfRbbgAfRbb9RcFeGgCci6fgXcOtaOcFr7azaCf9RcwtVavcjxfaAfRbbgzavcjxfaHfRbbgHavcjxfasfRbbgsaHas6Egsazas6EcFe7VgsaP9kgzEhmaXcd6gHaxcefgOal9iVce9hmdasaPazEhPaxaOaHEhxarcifhrawai6hsawcefhwasmbxdkkcuhmaqhrakhwcuhxinawcufamaoavcjPfarcefRbbfRbb9RcFeGci6aoavcjPfarRbbfRbb9RcFeGci6faoavcjPfarcdfRbbfRbb9RcFeGci6fgPax9kgsEhmaPce0meaPaxasEhxarcifhrawai6hPawcefhwaPmbkkadamci2fgrcdfRbbhwarcefRbbhxarRbbhPadaDci2fgrcifaramaD9Rci2zNjjjb8AaPavcjPffaocefgo86bbaPavcjxffgmamRbbcuf86bbaxavcjPffao86bbaxavcjxffgmamRbbcuf86bbarcdfaw86bbarcefax86bbaraP86bbawavcjPffao86bbawavcjxffgrarRbbcuf86bbaqcifhqakcefhkaDcefgDai9hmbkcbhzdnalcb9mmbcbhsavcjPfcbaez:rjjjb8Aadcvfhlinadasci2fgxcefgDRbbhoaxcdfgqRbbhrdndnavcjPfaxRbbgmfRbbmbavcjPfarfRbbhwdndndnavcjPfaofRbbTmbawcFeGTmexikawcFeGmdascefgAai9pmdasc980mdascifhQcbhLarcFeGhCamcFeGhXalhwcbhKcbhYinawcufRbbhPawRbbhOcehkdndnawc9:fRbbgHao9hmbaPcFeGamSmekdnaPcFeGao9hmbaOcFeGamSmekaHamSaOcFeGaoSGhkkceh8AaYceGhYdndnaHar9hmbaPcFeGaoSmekdnaPcFeGar9hmbaOcFeGaoSmekaHaoSaOcFeGarSGh8AkakaYVhYaLaHcFeGgHaXSaPcFeGgPaCSGaPaXSaOcFeGgPaCSGVaHaCSaPaXSGVVhLa8AaKceGVhKdnaAcefgPai9pmbawcifhwaAaQ6hHaPhAaHmekkaYTmeaKmekarhwaohPaohHarhOamhrxdkdnaYTaLVceGTmbaYaKTVaLVceGmekamhwarhParhHamhOaohrxekaohwamhPamhHaohOkavcjPfarfce86bbavcjPfawfce86bbaxaH86bbaqar86bbaDaO86bbavcjPfaPfce86bbalcifhlascefgsai9hmbkkavcFeaecetz:rjjjbhwaici2hrindnawadRbbgmcetfgx8Uebgocu9kmbaxaz87ebawcjlfazcdtfabamcdtfydbBdbazhoazcefhzkadao86bbadcefhdarcufgrmbkazcdthokabavcjlfaoz:qjjjb8Aavcjzf8KjjjjbkObabaiaeadcbz:njjjbk9teiucbcbyd;8:G:cjbgeabcifc98GfgbBd;8:G:cjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaik;LeeeudndnaeabVciGTmbabhixekdndnadcz9pmbabhixekabhiinaiaeydbBdbaiclfaeclfydbBdbaicwfaecwfydbBdbaicxfaecxfydbBdbaeczfheaiczfhiadc9Wfgdcs0mbkkadcl6mbinaiaeydbBdbaeclfheaiclfhiadc98fgdci0mbkkdnadTmbinaiaeRbb86bbaicefhiaecefheadcufgdmbkkabk;aeedudndnabciGTmbabhixekaecFeGc:b:c:ew2hldndnadcz9pmbabhixekabhiinaialBdbaicxfalBdbaicwfalBdbaiclfalBdbaiczfhiadc9Wfgdcs0mbkkadcl6mbinaialBdbaiclfhiadc98fgdci0mbkkdnadTmbinaiae86bbaicefhiadcufgdmbkkabk9teiucbcbyd;8:G:cjbgeabcrfc94GfgbBd;8:G:cjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaikTeeucbabcbyd;8:G:cjbge9Rcifc98GaefgbBd;8:G:cjbdnabZbcztge9nmbabae9RcFFifcz4nb8Akk:3qeludndnadch6mbadTmeabaead;8qbbabskabaeSmbdnaeadabfgi9Rcbadcet9R0mbadTmeabaead;8qbbabskaeab7ciGhldndndnabae9pmbdnalTmbadhvabhixikdnabciGmbadhvabhixdkadTmiabaeRbb86bbadcufhvdnabcefgiciGmbaecefhexdkavTmiabaeRbe86beadc9:fhvdnabcdfgiciGmbaecdfhexdkavTmiabaeRbd86bdadc99fhvdnabcifgiciGmbaecifhexdkavTmiabaeRbi86biabclfhiaeclfheadc98fhvxekdnalmbdnaiciGTmbadTmlabadcufgifglaeaifRbb86bbdnalciGmbaihdxekaiTmlabadc9:fgifglaeaifRbb86bbdnalciGmbaihdxekaiTmlabadc99fgifglaeaifRbb86bbdnalciGmbaihdxekaiTmlabadc98fgdfaeadfRbb86bbkadcl6mbdnadc98fgocxGcxSmbaocd4cefciGhiaec98fhlabc98fhvinavadfaladfydbBdbadc98fhdaicufgimbkkaocx6mbaec9Wfhvabc9WfhoinaoadfgicxfavadfglcxfydbBdbaicwfalcwfydbBdbaiclfalclfydbBdbaialydbBdbadc9Wfgdci0mbkkadTmdadhidnadciGglTmbaecufhvabcufhoadhiinaoaifavaifRbb86bbaicufhialcufglmbkkadcl6mdaec98fhlabc98fhvinavaifgecifalaifgdcifRbb86bbaecdfadcdfRbb86bbaecefadcefRbb86bbaeadRbb86bbaic98fgimbxikkavcl6mbdnavc98fglc3Gc3Smbavalcd4cefcrGgdcdt9RhvinaiaeydbBdbaeclfheaiclfhiadcufgdmbkkalc36mbinaiaeydbBdbaiclfaeclfydbBdbaicwfaecwfydbBdbaicxfaecxfydbBdbaiczfaeczfydbBdbaicCfaecCfydbBdbaicKfaecKfydbBdbaic3faec3fydbBdbaecafheaicafhiavc9Gfgvci0mbkkavTmbdndnavcrGgdmbavhlxekavc94GhlinaiaeRbb86bbaicefhiaecefheadcufgdmbkkavcw6mbinaiaeRbb86bbaicefaecefRbb86bbaicdfaecdfRbb86bbaicifaecifRbb86bbaiclfaeclfRbb86bbaicvfaecvfRbb86bbaicofaecofRbb86bbaicrfaecrfRbb86bbaicwfhiaecwfhealc94fglmbkkabkk:pedbcj:GdktFFuuFFuuFFuubbbbFFuFFFuFFFuFbbbbbbjZbbbbbbbbbbbbbbjZbbbbbbbbbbbbbbjZ86;nAZ86;nAZ86;nAZ86;nA:;86;nAZ86;nAZ86;nAZ86;nA:;86;nAZ86;nAZ86;nAZ86;nA:;bc;0:Gdkxebbbdbbbj:qbb",e=new Uint8Array([32,0,65,2,1,106,34,33,3,128,11,4,13,64,6,253,10,7,15,116,127,5,8,12,40,16,19,54,20,9,27,255,113,17,42,67,24,23,146,148,18,14,22,45,70,69,56,114,101,21,25,63,75,136,108,28,118,29,73,115]);if(typeof WebAssembly!="object")return{supported:!1};var t,a=WebAssembly.instantiate(n(i),{}).then(function(g){t=g.instance,t.exports.__wasm_call_ctors()});function n(g){for(var f=new Uint8Array(g.length),l=0;l<g.length;++l){var y=g.charCodeAt(l);f[l]=y>96?y-97:y>64?y-39:y+4}for(var _=0,l=0;l<g.length;++l)f[_++]=f[l]<60?e[f[l]]:(f[l]-60)*64+f[++l];return f.buffer.slice(0,_)}function s(g){if(!g)throw new Error("Assertion failed")}function r(g){return new Uint8Array(g.buffer,g.byteOffset,g.byteLength)}var c=48,o=16;function h(g,f){var l=g.meshlets[f*4+0],y=g.meshlets[f*4+1],_=g.meshlets[f*4+2],x=g.meshlets[f*4+3];return{vertices:g.vertices.subarray(l,l+_),triangles:g.triangles.subarray(y,y+x*3)}}function d(g,f,l,y,_,x,M,w,v,S){var E=t.exports.sbrk,R=t.exports.meshopt_buildMeshletsBound(f.length,x,M),I=E(R*o),N=E(f.length*4),C=E(f.length),L=E(f.byteLength),F=E(l.byteLength),U=new Uint8Array(t.exports.memory.buffer);U.set(r(f),L),U.set(r(l),F);var D=g(I,N,C,L,f.length,F,y,_,x,M,w,v,S);U=new Uint8Array(t.exports.memory.buffer);for(var H=U.subarray(I,I+D*o),G=new Uint32Array(H.buffer,H.byteOffset,H.byteLength/4).slice(),V=0;V<D;++V){var $=G[V*4+0],ne=G[V*4+1],y=G[V*4+2],Ie=G[V*4+3];t.exports.meshopt_optimizeMeshlet(N+$*4,C+ne,Ie,y)}var P=D?G[(D-1)*4+0]+G[(D-1)*4+2]:0,X=D?G[(D-1)*4+1]+G[(D-1)*4+3]*3:0,ae={meshlets:G,vertices:new Uint32Array(U.buffer,N,P).slice(),triangles:new Uint8Array(U.buffer,C,X).slice(),meshletCount:D};return E(I-E(0)),ae}function b(g){var f=new Float32Array(t.exports.memory.buffer,g,c/4);return{centerX:f[0],centerY:f[1],centerZ:f[2],radius:f[3],coneApexX:f[4],coneApexY:f[5],coneApexZ:f[6],coneAxisX:f[7],coneAxisY:f[8],coneAxisZ:f[9],coneCutoff:f[10]}}function m(g,f,l,y){var _=t.exports.sbrk,x=[],M=_(f.byteLength),w=_(g.vertices.byteLength),v=_(g.triangles.byteLength),S=_(c),E=new Uint8Array(t.exports.memory.buffer);E.set(r(f),M),E.set(r(g.vertices),w),E.set(r(g.triangles),v);for(var R=0;R<g.meshletCount;++R){var I=g.meshlets[R*4+0],N=g.meshlets[R*4+1],C=g.meshlets[R*4+3];t.exports.meshopt_computeMeshletBounds(S,w+I*4,v+N,C,M,l,y),x.push(b(S))}return _(M-_(0)),x}function u(g,f,l,y){var _=t.exports.sbrk,x=_(c),M=_(g.byteLength),w=_(f.byteLength),v=new Uint8Array(t.exports.memory.buffer);v.set(r(g),M),v.set(r(f),w),t.exports.meshopt_computeClusterBounds(x,M,g.length,w,l,y);var S=b(x);return _(x-_(0)),S}function p(g,f,l,y,_){var x=t.exports.sbrk,M=x(c),w=x(g.byteLength),v=y?x(y.byteLength):0,S=new Uint8Array(t.exports.memory.buffer);S.set(r(g),w),y&&S.set(r(y),v),t.exports.meshopt_computeSphereBounds(M,w,f,l,v,y?_:0);var E=b(M);return x(M-x(0)),E}return{ready:a,supported:!0,buildMeshlets:function(g,f,l,y,_,x){s(g.length%3==0),s(f instanceof Float32Array),s(f.length%l==0),s(l>=3),s(y>=3&&y<=256),s(_>=1&&_<=512),x=x||0;var M=g.BYTES_PER_ELEMENT==4?g:new Uint32Array(g);return d(t.exports.meshopt_buildMeshletsFlex,M,f,f.length/l,l*4,y,_,_,x,0)},buildMeshletsFlex:function(g,f,l,y,_,x,M,w){s(g.length%3==0),s(f instanceof Float32Array),s(f.length%l==0),s(l>=3),s(y>=3&&y<=256),s(_>=1&&x<=512),s(_<=x),M=M||0,w=w||0;var v=g.BYTES_PER_ELEMENT==4?g:new Uint32Array(g);return d(t.exports.meshopt_buildMeshletsFlex,v,f,f.length/l,l*4,y,_,x,M,w)},buildMeshletsSpatial:function(g,f,l,y,_,x,M){s(g.length%3==0),s(f instanceof Float32Array),s(f.length%l==0),s(l>=3),s(y>=3&&y<=256),s(_>=1&&x<=512),s(_<=x),M=M||0;var w=g.BYTES_PER_ELEMENT==4?g:new Uint32Array(g);return d(t.exports.meshopt_buildMeshletsSpatial,w,f,f.length/l,l*4,y,_,x,M)},extractMeshlet:function(g,f){return s(f>=0&&f<g.meshletCount),h(g,f)},computeClusterBounds:function(g,f,l){s(g.length%3==0),s(g.length/3<=512),s(f instanceof Float32Array),s(f.length%l==0),s(l>=3);var y=g.BYTES_PER_ELEMENT==4?g:new Uint32Array(g);return u(y,f,f.length/l,l*4)},computeMeshletBounds:function(g,f,l){return s(f instanceof Float32Array),s(f.length%l==0),s(l>=3),m(g,f,f.length/l,l*4)},computeSphereBounds:function(g,f,l,y){return s(g instanceof Float32Array),s(g.length%f==0),s(f>=3),s(!l||l instanceof Float32Array),s(!l||l.length%y==0),s(!l||y>=1),s(!l||g.length/f==l.length/y),y=y||0,p(g,g.length/f,f*4,l,y*4)}}})();var u1=(function(){var i="b9H79Tebbbe9vx9Geueu9Geub9Gbb9Gkuuuuuuuuuuub9Gouuuuuub9Gwuuuuuu9999b9Giuuueu9Ge98e999Gvuuuuueu9Gd99ueu9Ge99e999Gd98ue98isPdilvboberrwDqklve9Weiiviebeoweuecj:Gdkr9Avo9TW9T9VV95dbH9F9F939H79T9F9J9H229F9Jt9VV7bbK9TW79O9V9Wt9F9NW9UWV9HtW9u9H9U9NW9Ut7beL9TW79O9V9Wt9F9NW9UWV9HtW9o9VV9T9H27bil79IV9RblDwebcekdorq;X9PPdbk;e8EvHuw99euv99wu8Jjjjjbc;Wb9Rgk8Kjjjjbakcxfcbc;Kbz:fjjjb8AakcualcdtalcFFFFi0Ecbyd:W:2:cjbHjjjjbbgxBdxakceBd2adci9Uhmalcd4alfhPcehsinasgzcethsazaP6mbkakcuazcdtgsazcFFFFi0Ecbyd:W:2:cjbHjjjjbbgPBdzakcdBd2aPcFeasz:fjjjbhHaDcd4hOarcd4hAavcd4hCdnalTmbazcufhrcbhvindndnaHcbaiavaC2cdtfgzydlgDaDcjjjj94SEgPcH4cbaoavaA2cdtfgsydlgXcs4aXcjjjj94SE7aP7c:F:b:DD2cbazydbgQaQcjjjj94SEgPcH4cbasydbgLcs4aLcjjjj94SE7aP7c;D;O:B8J27cbazydwgKaKcjjjj94SEgzcH4cbasydwgYcs4aYcjjjj94SE7az7c:3F;N8N27awavaO2cdtfgzydlg8AazydbgE7cFFFFrGgzcm4az7c:fjjK27arGgPcdtfgzydbgscuSmba8A::h3aE::h5aY::h8EaX::h8FaL::haaK::hhaD::hgaQ::h8JcehDinaDhzdnaiasaC2cdtfgDIdba8J9CmbaDIdlag9CmbaDIdwah9CmbaoasaA2cdtfgDIdbaa9CmbaDIdla8F9CmbaDIdwa8E9CmbawasaO2cdtfgDIdba59CmbaDIdla39BmikazcefhDaHaPazfarGgPcdtfgzydbgscu9hmbkkazavBdbavhskaxavcdtfasBdbavcefgval9hmbkkcbhPaHcbyd:0:2:cjbH:bjjjbbakceBd2ak9cb83ibakaeadaxalakcxfz:cjjjbcuamcltadcFFFFd0Ecbyd:W:2:cjbHjjjjbbh8Kakcxfakyd2gKcdtfa8KBdbakaKcefgYBd2dnadci6mbaehsa8KhzamhvindndnaeTmbascwfydbhDasclfydbhHasydbhrxekaPcdfhDaPcefhHaPhrkJbbbbh8JJbbbbJbbbbJbbbbJbbbbJbbjZJbbj:;awaHaO2cdtfgXIdbawaraO2cdtfgQIdbga:tawaDaO2cdtfgLIdlaQIdlgh:tggNaXIdlah:tghaLIdbaa:tN:tgaJbbbb9EEaaJbbbb9BEg5aiaraC2cdtfgrIdwgaaiaHaC2cdtfgHIdwg39BEa5arIdlg8FaHIdlg8L9BEa5arIdbg8EaHIdbg8M9BEg5aaaiaDaC2cdtfgDIdwg8N9BEa5a8FaDIdlgy9BEa5a8EaDIdbg8P9BEg5a3a8N9BEa5a8Lay9BEa5a8Ma8P9BEh5dnaga3aa:tNaha8Naa:tN:tgaaaNaga8Ma8E:tNaha8Pa8E:tN:tg8Ea8ENaga8La8F:tNahaya8F:tN:tggagNMMghJbbbb9Bmba5ah:r:vh8Jkazcxfa5Udbazcwfaaa8JNUdbazclfaga8JNUdbaza8Ea8JNUdbascxfhsazczfhzaPcifhPavcufgvmbkkcbhzakcxfaYcdtfcuadcdtadcFFFFi0Ecbyd:W:2:cjbHjjjjbbgDBdbakaKcdfgPBd2dnadTmbaDhsinasazBdbasclfhsadazcefgz9hmbkkakcxfaPcdtfcuamcdtadcFFFF970Ecbyd:W:2:cjbHjjjjbbgvBdbakaKcifgzBd2akcxfazcdtfamcbyd:W:2:cjbHjjjjbbgYBdbakaKclfBd2dnadci6mba8KcxfhsavhPcbhzinaPazBdbaYazfcdcbasIdbg8JJbbbb9DEa8JJbbbb9EV86bbaPclfhPasczfhsamazcefgz9hmbkkdnalTmbcbhIakydlh8Rakydbh8SinaIcdthzdna8SaIcefgIcdtfydbgsa8SazfydbgzSmbasaz9RhQa8RazcdtfhLcbhRinaLaRcdtfg8Uydbgzcd4g8Vci2g8WazciGcdtgsyd:e:G:cjbfhza8Wasydj:G:cjbfhsdnaeTmbaeazcdtfydbhzaeascdtfydbhskdnaRcefgRaQ9pmbaxazcdtfydbhKaxascdtfydbhEaYa8Vfh8Aava8Vcdtfh8XaRhwinaLawcdtfgXydbgzcd4gsci2gOazciGcdtgzyd:e:G:cjbfhPaOazydj:G:cjbfhzdnaeTmbaeaPcdtfydbhPaeazcdtfydbhzkdndnaxazcdtfydbaKSmbaxaPcdtfydbaE9hmekaYasfRbbgza8ARbbgPVciSmbdnazaPGmba8VhPdna8Va8XydbgzSmba8XhHinaHavazgPcdtfgrydbgzBdbarhHaPaz9hmbkkdnasavascdtfgHydbgzSmbinaHavazgscdtfgrydbgzBdbarhHasaz9hmbkkaPasSmbaYasfgHRbbaYaPfgzRbbVciSmeavascdtfaPBdbazazRbbaHRbbV86bbkdna8UydbciGa8WfgsaDascdtfgPydbgzSmbinaPaDazgscdtfgHydbgzBdbaHhPasaz9hmbkkdnaXydbciGaOfgPaDaPcdtfgHydbgzSmbinaHaDazgPcdtfgrydbgzBdbarhHaPaz9hmbkkasaPSmbaDaPcdtfasBdbkawcefgwaQ9hmbkkaRaQ9hmbkkaIal9hmbkkdnadTmbcbhrinarhsdnaraDarcdtfgwydbgzSmbawhPinaPaDazgscdtfgHydbgzBdbaHhPasaz9hmbkkawasBdbarcefgrad9hmbkcbh8Vabcbadcltz:fjjjbhQdnadci6mbaqceGhKaDhLaeh8Acbh8Windna8Ka8WcltfgPIdxJbbbb9Bmbaea8Wci2gEcdtfhXcbhsa8VhwinaQaLasfydbcltfhzdndnaeTmba8AasfydbhHaXasc:e:G:cjbfydbcdtfydbhOaXascj:G:cjbfydbcdtfydbhxxekasc:e:G:cjbfydbaEfhOascj:G:cjbfydbaEfhxawhHkazaPIdbghaoaHaA2cdtfgrIdbg8JaPIdwg8EarIdwggNaha8JNaPIdlg5arIdlghNMMgaN:tg8FJbbbbJbbjZa8EagaaN:tg8Ea8ENa8Fa8FNa5ahaaN:tgaaaNMMg8F:r:va8FJbbbb9BEJ;As6nJbbjZaiaxaC2cdtfgrIdwaiaHaC2cdtfgHIdwg3:tg8Faga8FagNarIdbaHIdbg8L:tg8Ma8JNaharIdlaHIdlg8N:tgyNMMg8FN:tg5aiaOaC2cdtfgHIdwa3:tg3aga3agNaHIdba8L:tg8Pa8JNahaHIdla8N:tg8NNMMg3N:tggNa8Ma8Ja8FN:tg8La8Pa8Ja3N:tg8JNayaha8FN:tg8Fa8Naha3N:tghNMMJbbbbJbbjZa5a5Na8La8LNa8Fa8FNMMagagNa8Ja8JNahahNMMNg8J:rgg:va8JJbbbb9BENgh:lg8Ja8JJbbjZ9EEg8Ja8JJ7;A9s89NJ:L9t9s::MNJ;ob;jZMJbbjZa8J:t:rNg8J:ta8JahJbbbb9DENg8Jaga8JNaKEg8JNazIdbMUdbazaaa8JNazIdlMUdlaza8Ea8JNazIdwMUdwawcefhwasclfgscx9hmbkkaLcxfhLa8Acxfh8Aa8Vcifh8Va8Wcefg8Wam9hmbkcbhrinarhsdnaravarcdtfgPydbgzSmbinaPavazgscdtfgHydbgzBdbaHhPasaz9hmbkkaQarc8W2fgzc3fJbbjZJbbj:;aYasfRbbceGEg8JUdbazc8Sfa8JUdbaza8JUdxarcefgram9hmbkkaqcdGhvcbhsaDhPaQhzindnasaPydb9hmbdndnazcwfgHIdbg8Ja8JNazIdbggagNazclfgrIdbghahNMMgaJbbbb9BmbaHa8JJbbjZaa:r:vgaNUdbarahaaNUdbazagaaNg8JUdbxekaHa8JJbbbbNUdbarahJbbbbNUdbazagJbbbbNg8JUdba8JJbbjZavEh8Jkaza8JUdbkaPclfhPazczfhzadascefgs9hmbkcbhzaQhsindnazaDydbgPSmbasaQaPcltfgPydwBdwasaP8Pdb83dbkaDclfhDasczfhsadazcefgz9hmbkkdnakyd2gsTmbascdtakcxffc98fhzinazydbcbyd:0:2:cjbH:bjjjbbazc98fhzascufgsmbkkakc;Wbf8Kjjjjbk;:levucualcefgocdtaocFFFFi0Ecbyd:W:2:cjbHjjjjbbhoavavyd9GgrcdtfaoBdbavarcefBd9GabaoBdbcuadcdtadcFFFFi0Ecbyd:W:2:cjbHjjjjbbhoavavyd9GgrcdtfaoBdbavarcefBd9GabaoBdlabydbclfcbalcdtz:fjjjbhoadci9UhwdnadTmbdnaeTmbaehvadhrinaoaiavydbcdtfydbcdtfgDaDydbcefBdbavclfhvarcufgrmbxdkkadhraihvinaoavydbcdtfgDaDydbcefBdbavclfhvarcufgrmbkkdnalTmbcbhraohvinavydbhDavarBdbavclfhvaDarfhralcufglmbkkdnadci6mbabydlhrcbhlcdhvindndnaeTmbaiaealfgqydbcdtfhDaiaqcwfydbcdtfhdaiaqclfydbcdtfhqxekaialfgDcwfhdaDclfhqkadydbhdaqydbhqaoaDydbcdtfgDaDydbgDcefBdbaraDcdtfavc9:fBdbaoaqcdtfgDaDydbgDcefBdbaraDcdtfavcufBdbaoadcdtfgDaDydbgDcefBdbaraDcdtfavBdbalcxfhlavclfhvawcufgwmbkkabydbcbBdbk:SEvxui99duv99xu8Jjjjjbc;Wb9Rgw8Kjjjjbawcxfcbc;Kbz:fjjjb8AawcualcdtalcFFFFi0Ecbyd:W:2:cjbHjjjjbbgDBdxawceBd2adci9Uhqalcd4alfhkaoz:mjjjbhocehxinaxgmcethxamak6mbkawcuamcdtgxamcFFFFi0Ecbyd:W:2:cjbHjjjjbbgkBdzawcdBd2akcFeaxz:fjjjbhPavcd4hsdnalTmbamcufhzcbhHindndnaPcbaiaHas2cdtfgmydlgvavcjjjj94SEgxcH4ax7c:F:b:DD2cbamydbgOaOcjjjj94SEgxcH4ax7c;D;O:B8J27cbamydwgAaAcjjjj94SEgmcH4am7c:3F;N8N27azGgkcdtfgmydbgxcuSmbaA::hCav::hXaO::hQcehvinavhmdnaiaxas2cdtfgvIdbaQ9CmbavIdlaX9CmbavIdwaC9BmikamcefhvaPakamfazGgkcdtfgmydbgxcu9hmbkkamaHBdbaHhxkaDaHcdtfaxBdbaHcefgHal9hmbkkcbhkaPcbyd:0:2:cjbH:bjjjbbawceBd2aw9cb83ibawaeadaDalawcxfz:cjjjbcuaqcltadcFFFFd0Ecbyd:W:2:cjbHjjjjbbhLawcxfawyd2gKcdtfaLBdbawaKcefgOBd2dnadci6mbaehxaLhmaqhHindndnaeTmbaxcwfydbhzaxclfydbhvaxydbhPxekakcdfhzakcefhvakhPkJbbbbhQdnaiavas2cdtfgvIdbaiaPas2cdtfgPIdbgX:tgYaiazas2cdtfgzIdlaPIdlgC:tg8ANavIdlaC:tgCazIdbaX:tgEN:tgXaXNaCazIdwaPIdwg3:tg5NavIdwa3:tg3a8AN:tgCaCNa3aENaYa5N:tgYaYNMMg8AJbbbb9BmbJbbjZa8A:r:vhQkamcxfa8AJbbbb9CBdbamcwfaXaQNUdbamclfaYaQNUdbamaCaQNUdbaxcxfhxamczfhmakcifhkaHcufgHmbkkcbhmawcxfaOcdtfcuadcdtg8EadcFFFFi0Ecbyd:W:2:cjbHjjjjbbgvBdbawaKcdfg8FBd2dnadTmbavhxinaxamBdbaxclfhxadamcefgm9hmbkkdnalTmbcbhaawydlhhawydbhginaacdthmdnagaacefgacdtfydbgxagamfydbgmSmbaxam9RhAahamcdtfh8Jcbh8Kina8Ja8Kcdtfg8Lydbgmcd4gkci2g8MamciGcdtgxyd:e:G:cjbfhma8Maxydj:G:cjbfhxdnaeTmbaeamcdtfydbhmaeaxcdtfydbhxkdna8Kcefg8KaA9pmbaLakcltfhOaDamcdtfydbh8NaDaxcdtfydbhya8KhHina8JaHcdtfg8Pydbgmcd4gkci2gzamciGgPcdtgmyd:e:G:cjbfhxazamydj:G:cjbfhmdnaeTmbaeaxcdtfydbhxaeamcdtfydbhmkdndnaDamcdtfydba8NSmbaDaxcdtfydbay9hmekaOIdwaLakcltfgmIdwNaOIdbamIdbNaOIdlamIdlNMMao9ETmbaOydxamydx9hmbdna8LydbciGa8MfgxavaxcdtfgkydbgmSmbinakavamgxcdtfgPydbgmBdbaPhkaxam9hmbka8PydbciGhPkdnaPazfgkavakcdtfgPydbgmSmbinaPavamgkcdtfgzydbgmBdbazhPakam9hmbkkaxakSmbavakcdtfaxBdbkaHcefgHaA9hmbkka8KaA9hmbkkaaal9hmbkkdndndnadTmbcbhzinazhxdnazavazcdtfgHydbgmSmbaHhkinakavamgxcdtfgPydbgmBdbaPhkaxam9hmbkkaHaxBdbazcefgzad9hmbkcbh8Mabcbadcx2z:fjjjbh8Padcd9nmeavhAaeh8NcbhyinaLaycltfhkaeayci2g8JcdtfhDcbhxa8MhHina8PaAaxfydbcx2fhmdndnaeTmba8NaxfydbhzaDaxc:e:G:cjbfydbcdtfydbhOaDaxcj:G:cjbfydbcdtfydbhPxekaxc:e:G:cjbfydba8JfhOaxcj:G:cjbfydba8JfhPaHhzkamakIdbaiaPas2cdtfgPIdwaiazas2cdtfgzIdwgC:tgoaoNaPIdbazIdbgY:tgQaQNaPIdlazIdlg8A:tgXaXNMMaiaOas2cdtfgPIdwaC:tgCaCNaPIdbaY:tgYaYNaPIdla8A:tg8Aa8ANMMNgE:rg3J;As6nJbbjZaoaCNaQaYNaXa8ANMMJbbbbJbbjZa3:vaEJbbbb9BENgQ:lgoaoJbbjZ9EEgoaoJ7;A9s89NJ:L9t9s::MNJ;ob;jZMJbbjZao:t:rNgo:taoaQJbbbb9DENgoNamIdbMUdbamakIdlaoNamIdlMUdlamakIdwaoNamIdwMUdwaHcefhHaxclfgxcx9hmbkaAcxfhAa8Ncxfh8Na8Mcifh8MaycefgyaqSmdxbkkabcbadcx2z:fjjjb8Axekcbhxavhka8Phmindnaxakydb9hmbJbbbbhodnamcwfgPIdbgQaQNamIdbgXaXNamclfgzIdbgCaCNMMgYJbbbb9BmbJbbjZaY:r:vhokaPaQaoNUdbazaCaoNUdbamaXaoNUdbkakclfhkamcxfhmadaxcefgx9hmbkkdnarJbbbb9ETmbawcxfa8Fcdtfcuadcltg8Pa8EcFFFFi0Ecbyd:W:2:cjbHjjjjbbg8JBdbdndnar:ngo:lJbbb9p9DTmbao:Ohmxekcjjjj94hmkaKcifh8Famce9imbamcqamcq9iEh8Nadci6hLcbhAina8Jcba8Pz:fjjjbhPdnaLmbcbhDavhOinavaDcx2fhecbhxinabaOaxfydbgzcx2fgmIdwhoabaeaxcj:G:cjbfydbcdtfydbgHcx2fgkIdwhQamIdbhXakIdbhCamIdlhYakIdlh8AaPazcltfgmamIdxJbbjZMUdxamamIdbaCaX:taoaQNaXaCNaYa8ANMMgXaXNJbbbbaXJbbbb9EEgXNgCMUdbamamIdla8AaY:taXNgYMUdlamaQao:taXNgoamIdwMUdwaPaHcltfgmamIdxJbbjZMUdxamamIdbaC:tUdbamamIdlaY:tUdlamamIdwao:tUdwaxclfgxcx9hmbkaOcxfhOaDcefgDaq9hmbkkdnadTmbaraA:Z:tgoJbbjZaoJbbjZ9DEJbbbZNh8AcbhxavhkabhzaPhmindnaxakydb9hmbamcxfIdbgQJbbbb9ETmbJbbbbhodnamcwfIdba8AaQ:vgQNazcwfgPIdbMgXaXNamIdbaQNazIdbMgCaCNamclfIdbaQNazclfgHIdbMgQaQNMMgYJbbbb9BmbJbbjZaY:r:vhokaPaXaoNUdbaHaQaoNUdbazaCaoNUdbkakclfhkazcxfhzamczfhmadaxcefgx9hmbkkaAcefgAa8N9hmbkkdnadTmbcbhmabhxindnamavydbgkSmbaxabakcx2fgkydwBdwaxak8Pdb83dbkavclfhvaxcxfhxadamcefgm9hmbkkdna8FTmba8Fcdtawcxffc98fhminamydbcbyd:0:2:cjbH:bjjjbbamc98fhma8Fcufg8Fmbkkawc;Wbf8Kjjjjbk9teiucbcbyd:4:2:cjbgeabcifc98GfgbBd:4:2:cjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaik;aeedudndnabciGTmbabhixekaecFeGc:b:c:ew2hldndnadcz9pmbabhixekabhiinaialBdbaicxfalBdbaicwfalBdbaiclfalBdbaiczfhiadc9Wfgdcs0mbkkadcl6mbinaialBdbaiclfhiadc98fgdci0mbkkdnadTmbinaiae86bbaicefhiadcufgdmbkkabk9teiucbcbyd:4:2:cjbgeabcrfc94GfgbBd:4:2:cjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaikTeeucbabcbyd:4:2:cjbge9Rcifc98GaefgbBd:4:2:cjbdnabZbcztge9nmbabae9RcFFifcz4nb8Akk9pee98abab:Igbabab:Ige:Iab9e9P9q;U;G9c:t;58::I9e8N8Es;O:h;a9w:;:G:Iae9e9c86v;H9t9v:LZ:Iab9e:b9ExpFF;F:;:I9ebbbbbb;WZ:G:G:G:2k0ed98ababab:Ige:Igdaeae:I:Iae9e:NS87:m:h;n;g8::I9et;N;k;I;5bI:;:G:Iadae9e:Y;79U:jzH:bZ:I9e93:S;l9u9v9v;f:;:G:Iab:G:G:2k:K8Flqud98zul988Jjjjjbc:Wl9Rgv8Kjjjjbcbhoadc99fcK9Tgrcbarcb9kEgwc9O2adfhDdnalcdtc:q:G:cjbfydbgqaicufgkfgdcb9imbawak9RhxdnadTmbaqaifgdceGhmawcdtaicdt9Rc:O:G:cjbfhradc9:GhPavc;adfhdcbhoin9ebbbbbbbbhs9ebbbbbbbbhzdnaxaofgHcb9imbarc98fydb:3hzkadaz85ibdnaHcu9imbarydb:3hskadcwfas85ibadczfhdarcwfhraPaocdfgo9hmbkamTmeaxaofhxkdndnaxcb9omb9ebbbbbbbbhzxekaxcdtyd:G:G:cjb:3hzkavc;adfaocitfaz85ibkaDc9OfhOcbhdaqcbaqcb9kEhmaic;:FFFrGhHaiceGhAaicitavc;adffc9WfhPinadhxdndnaice9omb9ebbbbbbbbhzxekcbhr9ebbbbbbbbhzdnakTmbaPhdabhoinaocwf8Ribad8Rib:Iao8Ribadcwf8Rib:Iaz:G:Ghzadc9WfhdaoczfhoaHarcdfgr9hmbkaATmekabarcitf8Ribavc;adfaxakfar9Rcitf8Rib:Iaz:Ghzkavaxcitfaz85ibaPcwfhPaxcefhdaxam9hmbkaic;:FFFrGhHaiceGhCc8VaD9RhXc8WaD9RhQavc;Gifc98fgLaqcdtfhKawcdtc:G:G:cjbfhwavc;adfc94fhYavc;Gifc9Wfh8Aavc9WfhEaDc9Nfh3aqhxdninavaxcitgdf8Ribhzdnaxce9imbcbhrdndnaxce9hmbaxhdxekaxceGhmaxc;:FFFrGhPaEadfhdcbhravc;Gifhoinaoaz9ebbbbbb9W8::I;8d:3gs9ebbbbbb9W;b:Iaz:G;8dBdbaoclfadcwf8Ribas:Ggz9ebbbbbb9W8::I;8d:3gs9ebbbbbb9W;b:Iaz:G;8dBdbad8Ribas:Ghzaocwfhoadc9WfhdaParcdfgr9hmbkamTmeaxar9Rhdkavc;Gifarcdtfaz9ebbbbbb9W8::I;8d:3gs9ebbbbbb9W;b:Iaz:G;8dBdbavadcitfc94f8Ribas:GhzkazaOz:njjjbgz9ebbbbbb;aZ:I:C9ebbbbbba;a:Iaz:Ggzaz;8dg5:3:HhzdndndndndnaOce9ig8Embavc;Gifaxcdtfc98fgdadydbgdadaQ91gdaQt9RgoBdbaoaX91h8Fada5fh5xekaOmeavc;Gifaxcdtfc98fydbcL91h8Fka8Fce9imdxekcdh8Faz9ebbbbbb;GZ9Mmbcbh8Fxekcehodnaxce9imbcbhrcbhPdnaxceSmbaxceGhaaxc;:FFFrGhAcbhravc;GifhdcbhPinadydbhodndndndnaPTmbcFFFrhPxekaoTmecjjjwhPkadaPao9RBdbcbhPxekcehPkadclfgmydbhodndndndnaPmbcFFFrhPxekaoTmecjjjwhPkamaPao9RBdbcehPcbhoxekcbhPcehokadcwfhdaAarcdfgr9hmbkaaTmekavc;GifarcdtfgrydbhddndnaPTmbcFFFrhoxekcehoadTmecjjjwhokaraoad9RBdbcbhokdna8EmbcFFFihddndna3PdebdkcFFFehdkavc;Gifaxcdtfc98fgrarydbadGBdbka5cefh5a8Fcd9hmb9ebbbbbb;WZaz:Hhzcdh8Faombaz9ebbbbbb;WZaOz:njjjb:Hhzkdnaz9ebbbbbbbb9Imbdnaxaq9mmbaxaq9RgdciGhrcbhoaxhPdndnaqax9Rc980mbadc98Ghma8AaxcdtfhdcbhoaxhPinadydbadclfydbadcwfydbadcxfydbaoVVVVhoadc9WfhdaPc98fhPamc98fgmmbkarTmekaLaPcdtfhdinadydbaoVhoadc98fhdarcufgrmbkkaoTmbavc;Gifaxcdtfc98fhdinaxcufhxaOc9OfhOadydbhoadc98fhdaoTmbxlkkaKhdaxhPinaPcefhPadydbhoadc98fhdaoTmbkaYaiaxfcitfhminavc;adfaxaifgAcitfawaxcefgxcdtfydb:385ibdndnaice9omb9ebbbbbbbbhzxekcbhr9ebbbbbbbbhzdnakTmbamhdabhoinaocwf8Ribad8Rib:Iao8Ribadcwf8Rib:Iaz:G:Ghzadc9WfhdaoczfhoaHarcdfgr9hmbkaCTmekabarcitf8Ribavc;adfaAar9Rcitf8Rib:Iaz:Ghzkavaxcitfaz85ibamcwfhmaxaP9imbkaPhxxekkdndnazcKaD9Rz:njjjbgz9ebbbbbb9Wc9MTmbavc;Gifaxcdtfaz9ebbbbbb9W8::I;8dgd:39ebbbbbb9W;b:Iaz:G;8dBdbaxcefhxaDhOxekaz;8dhdkavc;GifaxcdtfadBdbkdnaxcb9imb9ebbbbbb;WZaOz:njjjbhzdndnaxceGTmbaxhoxekavaxcitfazavc;Gifaxcdtfydb:3:I85ibaxcufhoaz9ebbbbbb9W8::IhzkdnaxTmbaocefhraocdtavc;Giffc98fhdaocitavfc94fhoinaoaz9ebbbbbb9W8::Igsadydb:3:I85ibaocwfazadclfydb:3:I85ibadc94fhdaoc9Wfhoas9ebbbbbb9W8::Ihzarc9:fgrmbkkavaxcitfhHaxhdindndnaqaxadgi9RgAaqaA9iEgdcb9omb9ebbbbbbbbhzxekadcefgociGhrdndnadci9pmbcbhd9ebbbbbbbbhzxekcbhPcbaoc98G9Rhm9ebbbbbbbbhzcbhdinadc1:2:cjbf8RibaHadfgocKf8Rib:Iadcj:2:cjbf8Ribaoczf8Rib:Iadc;4:1:cjbf8Ribaocwf8Rib:Iadc;W:1:cjbf8Ribao8Rib:Iaz:G:G:G:GhzadcafhdamaPc98fgP9hmbkarTmecbaP9Rhdkadcithdinadc;W:1:cjbf8RibaHadf8Rib:Iaz:Ghzadcwfhdarcufgrmbkkavc:GefaAcitfaz85ibaHc94fhHaicufhdaicb9kmbkkdndndndndnalPleddblk9ebbbbbbbbhhdnaxce9imbaxhddnaxceGTmbavc:Gefaxcitfgdc94fgoao8Ribgzad8Ribgs:Ggg85ibadasazag:H:G85ibaxcufhdkaxceSmbadcdfhoadcitavc:Geffc9Wfhdinadad8Ribgsadcwfgr8RibggadczfgH8Ribg8J:Ggz:Gg8K85ibaHa8Jagaz:H:G85ibarazasa8K:H:G85ibadc9Wfhdaoc9:fgocd9kmbkaxceSmbaxcefhoaxcitavc:Geffc94fhdinadad8Ribgzadcwfgr8Ribgs:Ggg85ibarasazag:H:G85ibadc94fhdaocufgocd0mbkaxcefhoavc:Gefaxcitfhd9ebbbbbbbbhhinahad8Rib:Ghhadc94fhdaocufgocd0mbkkav8Ri:Gehza8Fmdaeaz85ibaeah85izaeav8Ri:Oe85iwxikdndnaxcb9omb9ebbbbbbbbhzxekdndnaxciGci9hmb9ebbbbbbbbhzaxhoxekaxcefciGhravc:Gefaxcitfhd9ebbbbbbbbhzaxhoinaocufhoazad8Rib:Ghzadc94fhdarcufgrmbkkaxci6mbaocefhraocitavc:Geffc9OfhdinazadcKf8Rib:Gadczf8Rib:Gadcwf8Rib:Gad8Rib:Ghzadc9Gfhdarc98fgrmbkkaeaz:Aaza8FE85ibxdkdndnaxcb9omb9ebbbbbbbbhzxekdndnaxciGci9hmb9ebbbbbbbbhzaxhoxekaxcefciGhravc:Gefaxcitfhd9ebbbbbbbbhzaxhoinaocufhoazad8Rib:Ghzadc94fhdarcufgrmbkkaxci6mbaocefhraocitavc:Geffc9OfhdinazadcKf8Rib:Gadczf8Rib:Gadcwf8Rib:Gad8Rib:Ghzadc9Gfhdarc98fgrmbkkaeaz:Aaza8FE85ibav8Ri:Geaz:Hhzcehddnaxce9imbaxciGhodnaxcufci6mbaxc;8FFFrGhHavc:Gefcafhdcbhrinazadc9Of8Rib:Gadc9Wf8Rib:Gadc94f8Rib:Gad8Rib:GhzadcafhdaHarclfgr9hmbkaoTmearcefhdkavc:Gefadcitfhdinazad8Rib:Ghzadcwfhdaocufgombkkaeaz:Aaza8FE85iwxekaeaz:A85ibaeah:A85izaeav8Ri:Oe:A85iwkavc:Wlf8Kjjjjba5crGk:ediiue98eu8Jjjjjbcz9Rgd8Kjjjjbdndnab:8gicFFFFrGglc;A:F:K;Ul0mbaeab:7gvav9e:d;i;j9T8W9F;KZ:I9ebbbbbbUJ:G9ebbbbbbU;d:Ggv9ebbb9q;7h;5:;:I:Gav9e9J9I8A9H:0z9r:::I:G85ibav;8dhlxekdnalcjjj;8r6mbaeabab:t:785ibcbhlxekadalalcL4c;Q9:fgocLt9R:::785iwadcwfadaocecbz:kjjjbhlad8Ribhvdnaicu9kmbaeav:A85ibcbal9Rhlxekaeav85ibkadczf8Kjjjjbalk;piiiue99e988Jjjjjbcz9Rge8Kjjjjbdndnab:8gdcFFFFrGgic;A:F:K;6i0mbJbbjZhlaicjjj;mi6meab:7z1jjjbhlxekdnaic;r:N;T:dl0mbdnaic;K:x;Bjl6mb9eKR9e9u;7hDn9eKR9e9u;7hD;aadcb9iEab:7:Gz1jjjb:mhlxdkab:7hvdnadcu9kmbav9eKR9e9u;7h;5Z:Gz:jjjjbhlxdk9eKR9e9u;7h;5Zav:Hz:jjjjbhlxekdnaic;v;J1:hl0mbdnaic;G;B:;:fl6mb9eKR9e9u;7hYn9eKR9e9u;7hY;aadcb9iEab:7:Gz1jjjbhlxdkdnadcu9kmb9e;sh8Zu98;zO;aab:7:Hz:jjjjbhlxdkab:79e;sh8Zu98;zO;a:Gz:jjjjbhlxekdnaicjjj;8r6mbabab:thlxekabaecwfz:ljjjbhiae8RiwhvdndndndnaiciGPlbedibkavz1jjjbhlxikav:Az:jjjjbhlxdkavz1jjjb:mhlxekavz:jjjjbhlkaeczf8Kjjjjbalk:Uebdndnaecjw9imbab9ebbbbbb;Gu:IhbdnaecFs9pmbaec:b94fhexdkab9ebbbbbb;Gu:IhbaecpLaecpL6Ec:c9Wfhexekaec:b949kmbab9ebbbbbb9Gi:Ihbdnaec:49W9nmbaec;jrfhexekab9ebbbbbb9Gi:Ihbaec;W9Oaec;W9O0EcMsfhekabaecFrf:T9c80:g:;:Ikk;mQdbcj:Gdk:WQebbbdbbbbbbbebbbibbblbbblbbbobbb:d;5:Ib9e9o9Ub;88PXb;r9x8Nb;D80;1b9I;B;ab88:z:vbc:qJb9J9r;:b:7;E:Rb:39H;fb869U8Kb;s9n9cb6o;GbD;Q8Ub3M;rb;R5;:b8P:X3b;O8::Nb;181:cb9e:78Ub:C;P:eb:08M9Wbc9:9Fb;w:r85b9t:d85b:C;085b:l9F:eby;5:9b;48F87b;EF:xbs:yvbH8V;Vbq9A:lb9T8F9Tb;p9:BbD;l8NbS9p:3b:E9MZbR;Q9Fb:68N91b;L;R;hb8997;Xb;385rbM9s:kb;79R;Qb8F:X9Fbw9D:nb8Wi9wb97;8Sb;W:R9Rba:8;pbB;0:Ab;J:P5b9E9H:rbwE;Mb:f:zWb:GC9Fb:nn9Obj;yFb8N79nboo8Xb;k9wXb;j:O7b97;I9Gb9R:m;abY;e9hb;n9N;dbD;O;Cb9z:dIb:l4;eb:M3:wb9e:V;DbY9x;rb:L8:vbvrFb8Z9:Zb;c8Y;Ob:y9p;Eb:7998Yb8M89;db8E9R;Vb:F;49Eb818F86bu;Y;kb;X:h5b98:qhbf8K98b;v9U;6b8WR93bX87Jb:1C;gb;dY:Db:T;e;cb8S9ncbxb9Db:g99Sb;JGRb:B;g:Ab8Z9Ibb:0;s98b:0:N:xb839v;vb;x8:;2b:JzKb9n4;8b9K:DIb9W;x:Rb9J98;4b96:W9xbLX;Nb;a69wb87;w;zb:N:eUb8K8J;lb;w:k93b9A9u8Jbb8F:5b;XqEbY;o;Fb:F8XFb9M8Efb:z9x9Hb:S;79hb9:u;ybgW:3b8Y;O:jb;M:;9Gb;V;e;nb2BDb9DZ;ubQ;E;xb9y87;Eb;E:BMb;sgyby:g;Ob;I9y9nb;g;k8Ybw;JQb;G99;lbL;a9qb;Z5:NbK;G9Bb8UA80b:dO9Ib:d9ieb;1:o9Bb:T:Wub8E;P;Yb9i9kJbz9N;tb:Q;D;yb:U9F9cbf9H;obqy:Kb;t:z:0bo:M;Yb9C93ub:J;c:db9H881b:k794b:V:m9Ab9V;x:9bR:M9Jb;0:;;lb:n:b;Vb8M;b9Nb9v;kTb;k;zBby:O;sb;c9H:nbO;j93bl8MCbOS:Bb;e9z;eb;i;f9eb9n:Y:rbbL;Zb;uJ:Tb8P6;Lbp;vzbb::;8b8EN;mb9W;o;UbA8:;1b;S;Xjb:Z;N;db;h;4yb:tvNb;bG8:b8UD:ZbkT;Zb1O:Cb:Ra97b8U:1:Fb9hM;cb978Y8Vbx9v9TbV:N:qb9R;N8Fb8X;l:wb95Q9kbc95;Ib;0;F:jb;ON:xb;I;M:eb:z8X:xb1;T9Rb9F9FBb:7pPb9i:A:0b9N:K2bGV9cb:n9D8Yb:FX:4b:8;LDb:n8X8Lb;3t85b8Wv3bmxeb0w9Ob8S;U9yb9h:Q:qbt;Ndb:9;w8Kb;399:Mb9U9iVb:FQ;Vb:oN:Mb:0:r;2b;r9t9rb;pq;Yba:y8Zb;109:b:Y9J9Ob;D8:9Fbn9Dib:f:jub9v9s8Pb839K;ab9T;yzb8Y9i8Yb9B9m91b9oG;ubT9u9UbkD;bbI;19PbC9M;vb8Nr:Db9Dl9qb:087;Bb;Q4;fb:h;5Lb69R99b58N:6b:w9P8Pb;g;m:Sb:TC9ub:q;Ifb1;z:jb8SV9qbl:K::b93rNb;Z8W9Wbb;88Nb;QG:Ob9M;c6b9K;G89b:x;D:db:JZ:xbJNpbm:g:mb8Xc;EbM85:Db;D9W:mbL:3;Nbw;F87bX838Rb9Cj:Gb9Aj:tbzHMbs;O;yb2j:Vb;BF0bU:qsb9zK4b9I:LXb9H;l:7b;h:j:5bzn:9b;s;Ylb6918Nb;R:2;2b;Bg:7bqC:Qb:j8M8Vb9K:d4bD878ZbPN8Ab9r86:Qb5:J;cb:V;T:Ub9C8MOb9T;c9nbR96:Cb;a9w:xbiZ:dbD;W;2b8Rn:mb9T8X:zb85:0rbxaXb;y;d9Bb;1M;eb;g:T0b9o;k:Lb:N83;nb;M:PBb:RMNb;D9c9ObY9J;Eb4:m;Vb9O:l9sb;8;B83b:U:H:Rb;FX8Xbb:U:Hbx;7;Ab9K9n9Mb;Tv:3b8PW8Wb9x9w:;b9hF86bf;5:5b91::;Zby:t;Fb:Rj8Wb9M:m;2bl;lXb;6gob;z;K5b89:Z:Kb9xE:pbB;nDb9o9c;PbA:::Kb8Z8J:1b;W:Q8Ab9pW:Ob;s;b:LbkZsb9B94;nb8J;54b97:llb:jLVb;g:M9tb9V9U;Ib;V;Rbb:B9k9yb;e;A:3b:Q9M:6b4;p;pb;rd5b:X;XRb:m:z;bb;d:T93b:g9i;Ab;39D:Gb;gj;0b:S;W8Vb;D;S:AbZ9C:8b;q;E9Tb:q;h8FbI;B:2b:J8L86bb:V:Ab:T9t:tb:29xlb8PR:0b0j9:b;Ar:Nb4:QPb979z:HbQOIb;C:3Rb;6;Lpb:j;B;:b:j::pb;K42bo:P;8b8:j9Wb:f9UXbp:hFby8:rb9H9N8ZbIK:gb9n:9;Qb:Z;N:Vb:p9T9Ub:v9N85b8X:;9Bb:e;x9ib8W;FQb;hRJb8L9H81b;j9W;ob8W;l:4b:;2pb:Kb:Ibv2;Kb9A;D:Gbh9V9hb9IO;sb:59C:eb9W9H6b9R9w;Gb:z9seb9q9v83b8E;v:3b8Z;X;ebA9U9Fb9D8W;Kb:f8U:Pb5:Y;db:H8YBbw:3:Kb;Q:X;ubQ;3hb:p9P;Kb8NF93bxijb:nnRb9p;n:Gba:L:zb:Z:I;tb8V9Dqb:0;59cbH;A;lb99::;qb:B;B;bb:RL:9b;k:I:bbwf9Cb8U9vLb8Nb9vbuC;Wb;Hr:gbCk9Kb:wc:nb:h::;Eb;ApIb9R8L:2b97:j80bv;Z;:b:5:;:Eb9Of9pb9kI:Ob9p;e9AbR;4:8b;x9A:yb;0;h:vbm9n:nba86:Mb:K9x9FbCZ:XbjU:vb;maebG;D:gb;j;E:2b:;9G;1b9nWHber9Rb:m:W:Sb:Y;a;qb9r9v9ib8E;7Pb:vV;db:Jo87b;an81bo;C97b;GT;mb9o8P;6b;w;k;ib;O;Zcb989K;Eb:B9K;yb;z::8Xb:K:x;db939y;ub9P;J;fb;W;AAb:68688bSKSb9v919Fb;s:9;1b9UM;gb:S8U9DbP9e;Tb38:9cb9H;e:hb8Pp;Pb;N;w;Zbg98;kb9V:r81bw;G;fbF;x:nb9Uf;Ib:Wp;gb:tw;bb989Dtb9R:T:Yb;n9U:Db8:V97b;gHfb;3;p:Pb8P7;Fb:1;j:6b:3b9rb;I:Ymbt:68Kb;L999Gbt;y:kbmX8Sb:bKxb9:9MNbe8PQb:F964bpp::b9wT;Vb;z9:Bb;S;zAb:l:6:5b;e:x;8b8X:O8Nb;X9U;dbN;fBb;y:O9wb:0:O:1b;p;mPbO:jRb9V9x80b8S9w:jb:z;o;Jb;wa:5b9R9E:Qb8:I:CbH9F;mbpk9kb;H;0;7b:o879Tb;I:g8Sb;P;u:eb;8:0:Pb;V;U;rb8U81;jb8V859HbUh9ebE;z;ib:b;8qb;79kfb8V3;yb9t:0:eb9o:z:mb9ug;mbI9v;Cb;a;g;wbkY:wb8A9W:4b9P:v9Kb8M9A9GbZ9s;UbuHsb;0:1Hb;8;l;1b80:8Rb80:8;Ub;O9D;mb;D9E9Gb9N:o:BbM8Z;Vb;jL:4b9H9y:Bb;H9x:8b9r:d;gb;y8:zb;DG9ibR3;Db:VK:Hbh8SSb9z;Z;xb;z96:yb:E9u;ab9p:g;6b9wo;8b;L95:Ub:jgBbU:Tgb9N:t;Cb9v;O:Qb:c8MUb;k;N:Bb9rm:Kb:z8Z:Xb:P;xPb9Pv9ibW:Y;Wbu1:Nb19m:xb;5;rBbhM:Zb97:c9kb:y;phbn:F;Cb;C9h9vb;Ht86b9N;R9cb;::D;Fb9E;u9Fb979N:Kb:6:S96b9v;2:Ib8R18Jbc:69vb9z9UwbhI:gb859h:db:j;J;Mb;L:E;ub6;7nbF9w;Pb3s;kb;f9z:kbN;68Rb;t;b;fbs;f;pb;B9A:Ub9h;f:gb:fJ9Ibh:g87b8S95Nbz9H:hbI9m97bj8S8AbJ:;Ob18M:qb9488:jb:O;e;Kb;L;B97b;e86;cb8M;0;Qb;39N:kbmM:;bW:J8Rb89:t:Xb:998kb:K9r;Cb8N;D9Jb9P;H;Db:ANYb:O8P:vb9O;oybD;T:0b9e:Fab9o:y;kb9W:c9Jb9:988Jbs:58Yb:N;1:obC9w;Nbh;Xwb:1:DIb9V9:9nb:LY9rb:1;5:Rb:c;F;wb:w;D9HbQBdb;e86:Fb:d:I:HbV;T9Tb85:n96b:c:4:Pb9R8Y9CbS8N9Bbb80;Tb;sb93b;8;09vbe9z9nb;GGjbbbbbbbbbbbbn;7h;5ZbbbbR9et8:bbbj:yS;488bbb9G9r;m9487bbbj:dE;W85bbbna8L96Ubbbjg:c;JBbbbb5;Z9P81bc:W:2dkxebbbdbbbn:Bbb",e=new Uint8Array([32,0,65,2,1,106,34,33,3,128,11,4,13,64,6,253,10,7,15,116,127,5,8,12,40,16,19,54,20,9,27,255,113,17,42,67,24,23,146,148,18,14,22,45,70,69,56,114,101,21,25,63,75,136,108,28,118,29,73,115]);if(typeof WebAssembly!="object")return{supported:!1};var t,a=WebAssembly.instantiate(n(i),{}).then(function(d){t=d.instance,t.exports.__wasm_call_ctors()});function n(d){for(var b=new Uint8Array(d.length),m=0;m<d.length;++m){var u=d.charCodeAt(m);b[m]=u>96?u-97:u>64?u-39:u+4}for(var p=0,m=0;m<d.length;++m)b[p++]=b[m]<60?e[b[m]]:(b[m]-60)*64+b[++m];return b.buffer.slice(0,p)}function s(d){if(!d)throw new Error("Assertion failed")}function r(d){return new Uint8Array(d.buffer,d.byteOffset,d.byteLength)}function c(d,b,m,u,p,g,f,l,y,_){var x=t.exports.sbrk,M=x(b*16),w=d?x(d.byteLength):0,v=x(m.byteLength),S=x(g.byteLength),E=x(l.byteLength),R=new Uint8Array(t.exports.memory.buffer);d&&R.set(r(d),w),R.set(r(m),v),R.set(r(g),S),R.set(r(l),E),t.exports.meshopt_generateTangents(M,w,b,v,u,p*4,S,f*4,E,y*4,_),R=new Uint8Array(t.exports.memory.buffer);var I=new Float32Array(R.buffer,M,b*4).slice();return x(M-x(0)),I}function o(d,b,m,u,p,g,f){var l=t.exports.sbrk,y=l(b*12),_=d?l(d.byteLength):0,x=l(m.byteLength),M=new Uint8Array(t.exports.memory.buffer);d&&M.set(r(d),_),M.set(r(m),x),t.exports.meshopt_generateNormals(y,_,b,x,u,p*4,g,f),M=new Uint8Array(t.exports.memory.buffer);var w=new Float32Array(M.buffer,y,b*3).slice();return l(y-l(0)),w}var h={Compatible:1,ZeroFallback:2};return{ready:a,supported:!0,generateTangents:function(d,b,m,u,p,g,f,l){s(d===null||d instanceof Uint32Array||d instanceof Int32Array||d instanceof Uint16Array||d instanceof Int16Array),s(d===null||d.length%3==0),s(b instanceof Float32Array),s(b.length%m==0),s(m>=3),s(u instanceof Float32Array),s(u.length%p==0),s(p>=3),s(g instanceof Float32Array),s(g.length%f==0),s(f>=2),s(b.length/m==u.length/p),s(b.length/m==g.length/f),s(d!==null||b.length/m%3==0);for(var y=0,_=0;_<(l?l.length:0);++_)s(l[_]in h),y|=h[l[_]];var x=b.length/m,M=d?d.length:x,w=d===null||d.BYTES_PER_ELEMENT==4?d:new Uint32Array(d);return c(w,M,b,x,m,u,p,g,f,y)},generateNormals:function(d,b,m,u,p){s(d===null||d instanceof Uint32Array||d instanceof Int32Array||d instanceof Uint16Array||d instanceof Int16Array),s(d===null||d.length%3==0),s(b instanceof Float32Array),s(b.length%m==0),s(m>=3),s(d!==null||b.length/m%3==0),s(u>=0&&u<=Math.PI),p=p||0;var g=b.length/m,f=d?d.length:g,l=d===null||d.BYTES_PER_ELEMENT==4?d:new Uint32Array(d);return o(l,f,b,g,m,u,p)}}})();var ii=window.__A||{},Pf={},Tx=async i=>new Uint8Array(await(await fetch(i)).arrayBuffer()),si={};async function xn(i,e,t){let a=await createImageBitmap(await(await fetch(i)).blob(),{imageOrientation:"flipY",colorSpaceConversion:"none",premultiplyAlpha:"none"}),n=new Ut(a);return n.anisotropy=8,n.generateMipmaps=!0,n.minFilter=ga,n.colorSpace=e?Xt:Kt,t&&(n.wrapS=n.wrapT=Va),n.needsUpdate=!0,n}async function Rx(i){await lc.ready;let e=await Tx(ii["m_"+i]),t=new DataView(e.buffer).getUint32(0,!0),a=JSON.parse(new TextDecoder().decode(e.subarray(4,4+t))),n=4+t;si[i]=a;let s=new Uint8Array(a.v*a.st);lc.decodeVertexBuffer(s,a.v,a.st,e.subarray(n,n+a.vl)),n+=a.vl;let r=(l,y)=>{let _=new Uint8Array(l*4);lc.decodeIndexBuffer(_,l,4,e.subarray(n,n+y)),n+=y;let x=new Uint32Array(_.buffer);return new Nt(a.v<65536?new Uint16Array(x):x,1)},c=r(a.i,a.il),o=r(a.n1,a.l1),h=r(a.n2,a.l2),d=a.v,b=new Int16Array(d*4),m=new Int8Array(d*4),u=new DataView(s.buffer),p=a.col?new Uint8Array(d*4):null,g=a.col?new Float32Array(d*2):new Uint16Array(d*2);for(let l=0;l<d;l++){let y=l*a.st;b[l*4]=u.getInt16(y,!0),b[l*4+1]=u.getInt16(y+2,!0),b[l*4+2]=u.getInt16(y+4,!0),b[l*4+3]=32767;let _=u.getInt8(y+6)/127,x=u.getInt8(y+7)/127,M=1-Math.abs(_)-Math.abs(x);if(M<0){let v=(1-Math.abs(x))*(_>=0?1:-1),S=(1-Math.abs(_))*(x>=0?1:-1);_=v,x=S}let w=127/Math.hypot(_,x,M);if(m[l*4]=_*w,m[l*4+1]=x*w,m[l*4+2]=M*w,p){g[l*2]=u.getFloat32(y+8,!0),g[l*2+1]=u.getFloat32(y+12,!0);for(let v=0;v<4;v++)p[l*4+v]=s[y+16+v]}else g[l*2]=u.getUint16(y+8,!0),g[l*2+1]=u.getUint16(y+10,!0)}let f=new yt;return f.setAttribute("position",new Nt(b,4,!0)),f.setAttribute("normal",new Nt(m,4,!0)),f.setAttribute("uv",new Nt(g,2,!a.col)),p&&f.setAttribute("aCol",new Nt(p,4,!0)),[c,o,h].map(l=>{let y=new yt;for(let _ in f.attributes)y.setAttribute(_,f.attributes[_]);return y.setIndex(l),y.boundingSphere=new Ja(new O,1.75),y})}var Ix={bootie:{sheen:.5,sheenRoughness:.7},pennant:{sheen:.55,sheenRoughness:.6},handle:{clearcoat:.55,clearcoatRoughness:.1},slider:{clearcoat:.55,clearcoatRoughness:.1},bobber:{clearcoat:.5,clearcoatRoughness:.05},badge:{clearcoat:.35,clearcoatRoughness:.08},house:{clearcoat:.12,clearcoatRoughness:.2},umbrella:{sheen:.25,sheenRoughness:.5},acorn:{clearcoat:.18,clearcoatRoughness:.14},wheel:{clearcoat:.4,clearcoatRoughness:.14}},Nf={will:[7,.2,.2],taxes:[7,.1,.12],acorn:[6,.07,.12],badge:[6,.03,.1],plate:[6,.06,.16],house:[6,.14,.16],umbrella:[9,.16,.08],pennant:[9,.22,0],bobber:[5,.012,.05],handle:[5,.018,.07],plumb:[5,.03,.12],star:[5,.05,.16],wheel:[10,.1,.18],key:[5,.04,.12]};function ri(i){return Pf[i]=Pf[i]||(async()=>{let[e,t,a,n]=await Promise.all([Rx(i),ii["c_"+i]&&xn(ii["c_"+i],!0),ii["o_"+i]&&xn(ii["o_"+i]),ii["n_"+i]&&xn(ii["n_"+i])]),s=Ix[i]||{},r=e[0],c;return r.attributes.aCol?c=Mt(new pt({color:16777215,roughness:.88,sheenColor:new Ke("#fff3e0"),...s,side:Dt}),{key:"yarn",vh:"attribute vec4 aCol; varying vec4 vC; varying vec2 vY;",vb:"vC=vec4(pow(aCol.rgb,vec3(2.2)),aCol.a); vY=uv;",fh:"varying vec4 vC; varying vec2 vY; float gAO;",fc:"float pl=sin((vY.x+vY.y)*12.566); float pw=fwidth((vY.x+vY.y)*12.566); pl*=1.-smoothstep(1.2,3.,pw); gAO=vC.a; diffuseColor.rgb=vC.rgb*(.90+.13*pl)*mix(.42,1.,gAO);",fo:"outgoingLight*=mix(.55,1.,gAO);"}):c=Mt(new pt({map:t||null,normalMap:n||null,roughnessMap:a||null,metalnessMap:a||null,aoMap:a||null,roughness:1,metalness:a?1:0,aoMapIntensity:1,sheenColor:new Ke("#ffffff"),...s,side:Dt}),t&&Nf[i]?{key:"std",uniforms:{uDt:{value:new O(...Nf[i])}},fh:"uniform vec3 uDt;",fr:"roughnessFactor=clamp(roughnessFactor+(texture(uPl,vMapUv*uDt.x*1.7).z-.5)*uDt.z,.03,1.);",fn:"{ vec3 dn=texture(uPl,vMapUv*uDt.x).rgb+texture(uPl,vMapUv.yx*uDt.x*2.9).rgb-1.; normal=normalize(normal+vec3(dn.xy,0.)*uDt.y); }"}:{key:"std"}),i==="wheel"&&c.color.setScalar(1.4),{g:r,gs:e,m:c,h:si[i]}})()}async function Wi(i,e=0){let t=await ri(i),a=new lt(t.gs[e],t.m);a.userData.lod=t.gs[2],a.scale.setScalar(t.h.R);let n=new ba;return n.add(a),n.userData.h=t.h,n.name=i,n}var Ff={day:[[.47,.435,.375],[.555,.568,.592],[1,1,1],[-.56,.52,.645],.56,0],noon:[[.46,.44,.4],[.565,.575,.59],[1,1,1],[-.4,.64,.655],.92,0],after:[[.5,.442,.345],[.535,.552,.588],[1,.99,.97],[-.64,.43,.64],.44,0],gold:[[.66,.47,.245],[.43,.45,.515],[1,.93,.87],[-.79,.27,.55],.22,0],sunset:[[.4,.185,.062],[.185,.185,.27],[.46,.38,.42],[-.85,.16,.5],.12,0],blue:[[.01,.012,.018],[.03,.07,.115],[.16,.22,.33],[-.85,.16,.5],.12,.45],blue2:[[.01,.012,.018],[.03,.07,.115],[.16,.22,.33],[-.48,.58,.66],.8,.45],night:[[6e-4,.0095,.0175],[9e-4,.029,.0445],[.085,.15,.215],[-.48,.58,.66],.8,1],dawn:[[.36,.19,.135],[.27,.275,.355],[.58,.55,.64],[-.86,.13,.5],.1,0],morning:[[.53,.43,.335],[.495,.525,.6],[.96,.97,1.04],[-.72,.35,.6],.36,0]},Gs=new O,Df=new O,Lf=5e-4,il=(i,e,t,a)=>i.set(...e.map((n,s)=>Math.exp(Math.log(Math.max(n,Lf))*(1-a)+Math.log(Math.max(t[s],Lf))*a))),dc=(i,e=0,t=1)=>Math.min(t,Math.max(e,i)),fc=class{constructor(e){this.c=e,this.keys=[],this.n=0}layout(){this.by=Object.fromEntries(this.c.S.map(r=>[r.id,r]));let e=this.c,t=e.hb=Math.min(e.H,920*e.s),a=e.ho=(e.H-t)/2,n=(r,c)=>this.by[r].top+(c-1)*t-a,s=(r,c)=>{let o=this.by[r];return o.top+o.h-t+c*t-a};this.keys=[[0,"day"],[n("services",1),"day"],[n("more",.4),"noon"],[n("fee",1),"day"],[n("pricing",1),"after"],[n("advisors",.7),"after"],[s("advisors",0),"gold"],[n("homes",.1),"gold"],[n("homes",.36),"sunset"],[n("homes",.56),"blue"],[n("homes",.6),"blue2"],[n("homes",.86),"night"],[s("homes",.16),"night"],[n("press",.34),"blue2"],[n("press",.38),"blue"],[n("press",.6),"dawn"],[n("press",.98),"morning"],[n("faq",.8),"day"],[1e9,"day"]],this.last=null;for(let r=1;r<this.keys.length;r++)this.keys[r][0]=Math.max(this.keys[r][0],this.keys[r-1][0]+1)}fx(e){let t=this.c,a=t.s,n=t.H,s=h=>{let d=this.by[h];return(e+n-d.top)/n},r=n/a,c=dc((s("more")-.07)/.92);Oe.uPour.value.set(c>=1?-1:t.bk.more,c<=0?-600:-34+(r+190)*c**2.05,34+118*Math.sin(Math.PI*dc(c*1.12))**.6,0),c=dc((s("fee")-.07)/.95),this.roll=c<=0?-200:(r+130)*c**1.72,Oe.uRoll.value.set(c>=1?-1:t.bk.fee,this.by.fee.top+this.roll*a,0,0),this.rolling=c>0&&c<1,c=dc((s("end")-.13)/.66),Oe.uTurn.value.set(c>=1?-2:t.bk.end,c,63,0),this.turn=c;let o=c<.42?1:0;o!==this.sh&&(this.sh=o,this.by.end.el.classList.toggle("shut",!!o))}set(e){if(e===this.last)return;this.last=e;let t=this.keys,a=0;for(;a<t.length-2&&e>=t[a+1][0];)a++;let n=Ff[t[a][1]],s=Ff[t[a+1][1]],r=Math.min(1,Math.max(0,(e-t[a][0])/(t[a+1][0]-t[a][0]))),c=r*r*(3-2*r);il(Oe.uSunC.value,n[0],s[0],r),il(Oe.uAmb.value,n[1],s[1],r),il(Oe.uEnvG.value,n[2],s[2],r),Gs.set(...n[3]).normalize(),Df.set(...s[3]).normalize(),Gs.lerp(Df,c),this.c.st.sun(Gs.x,Gs.y,Gs.z),Oe.uSlope.value=n[4]+(s[4]-n[4])*c,Oe.uDim.value=n[5]+(s[5]-n[5])*c,this.fx(e);let o=Oe.uAmb.value.y+Oe.uSunC.value.y*.7,h=o<.17?1:0;h!==this.n&&(this.n=h,document.documentElement.classList.toggle("night",!!h))}};var Hs=new O;function Ta(i,e,t,a,n,s){let r=2*Math.PI*n/4,c=Math.max(s-2*n,0),o=Math.PI/4;Hs.copy(e),Hs[a]=0,Hs.normalize();let h=.5*r/(r+c),d=1-Hs.angleTo(i)/o;return Math.sign(Hs[t])===1?d*h:c/(r+c)+h+h*(1-d)}var uc=class i extends Ka{constructor(e=1,t=1,a=1,n=2,s=.1){let r=n*2+1;if(s=Math.min(e/2,t/2,a/2,s),super(1,1,1,r,r,r),this.type="RoundedBoxGeometry",this.parameters={width:e,height:t,depth:a,segments:n,radius:s},r===1)return;let c=this.toNonIndexed();this.index=null,this.attributes.position=c.attributes.position,this.attributes.normal=c.attributes.normal,this.attributes.uv=c.attributes.uv;let o=new O,h=new O,d=new O(e,t,a).divideScalar(2).subScalar(s),b=this.attributes.position.array,m=this.attributes.normal.array,u=this.attributes.uv.array,p=b.length/6,g=new O,f=.5/r;for(let l=0,y=0;l<b.length;l+=3,y+=2)switch(o.fromArray(b,l),h.copy(o),h.x-=Math.sign(h.x)*f,h.y-=Math.sign(h.y)*f,h.z-=Math.sign(h.z)*f,h.normalize(),b[l+0]=d.x*Math.sign(o.x)+h.x*s,b[l+1]=d.y*Math.sign(o.y)+h.y*s,b[l+2]=d.z*Math.sign(o.z)+h.z*s,m[l+0]=h.x,m[l+1]=h.y,m[l+2]=h.z,Math.floor(l/p)){case 0:g.set(1,0,0),u[y+0]=Ta(g,h,"z","y",s,a),u[y+1]=1-Ta(g,h,"y","z",s,t);break;case 1:g.set(-1,0,0),u[y+0]=1-Ta(g,h,"z","y",s,a),u[y+1]=1-Ta(g,h,"y","z",s,t);break;case 2:g.set(0,1,0),u[y+0]=1-Ta(g,h,"x","z",s,e),u[y+1]=Ta(g,h,"z","x",s,a);break;case 3:g.set(0,-1,0),u[y+0]=1-Ta(g,h,"x","z",s,e),u[y+1]=1-Ta(g,h,"z","x",s,a);break;case 4:g.set(0,0,1),u[y+0]=1-Ta(g,h,"x","y",s,e),u[y+1]=1-Ta(g,h,"y","x",s,t);break;case 5:g.set(0,0,-1),u[y+0]=Ta(g,h,"x","y",s,e),u[y+1]=1-Ta(g,h,"y","x",s,t);break}}static fromJSON(e){return new i(e.width,e.height,e.depth,e.segments,e.radius)}};var bc=class{constructor(){this.p=[],this.c=[],this.loads=[],this.arms=[],this.cords=[],this.floorY=-1/0,this.floor=null,this.wind={x:0,y:0,z:0},this.asleep=!1,this.still=0,this.t=0,this.minZ=24,this.damp=.62,this.vm=1900,this.lev=0,this.rig=0,this.fv={x:0,y:0},this.x0=-1/0}part(e,t,a,n,s=0){let r={x:e,y:t,z:a,px:e,py:t,pz:a,vx:0,vy:0,vz:0,w:n>0?1/n:0,m:n,r:s,fx:0,fy:0,fz:0,drag:1};return this.p.push(r),r}link(e,t,a,n=!1){let s={a:e,b:t,len:a,one:n};return this.c.push(s),s}wake(){this.asleep=!1,this.still=0}hang(e,t,a,n,s=0){let r=this.part(t,a,n,s);r.fixed=!0;let c=this._weigh(e);return this._place(c,r,t,a,n,0),{root:r,tree:c}}_weigh(e){if(e.kids){e.kids.forEach(n=>this._weigh(n));let t=e.kids[0].W,a=e.kids[1].W;e.W=t+a+(this.rig||.42),e.bal=e.s??a/(t+a)}else e.W=e.m||1;return e}_place(e,t,a,n,s,r){let c=e.cord??60;if(e.kids){let o=e.h??12,h=e.arm,d=e.yaw||0,b=Math.cos(d),m=Math.sin(d),u=n-c,p=this.rig,g=p||.3,f=this.part(a,u,s,p?0:.12),l=h*e.bal,y=h-l,_=this.part(a-l*b,u-o,s-l*m,g*(1-e.bal)),x=this.part(a+y*b,u-o,s+y*m,g*e.bal);_.eye=x.eye=1;let M={A:_,B:x,P:f,len:h,h:o,yaw:d,s:e.bal,bal:e.bal,spec:e,kY:e.kY??1.7,cY:e.cY??.32,mA:e.kids[0].W,mB:e.kids[1].W,depth:r};M.cAB=this.link(_,x,h),p||(M.cA=this.link(_,f,Math.hypot(l,o)),M.cB=this.link(x,f,Math.hypot(y,o))),M.cord=this.cord(t,f,c,e.thick,e.color),p&&(M.cord.rig=M),this.arms.push(M),e.ref=M,this._place(e.kids[0],_,_.x,_.y,_.z,r+1),this._place(e.kids[1],x,x.x,x.y,x.z,r+1),M.ka=e.kids[0].ref.cord,M.kb=e.kids[1].ref.cord}else{let o=e.off||0,h=n-c-o,d=this.part(a,h,s,e.m||1,e.r||0);d.drag=e.drag??1;let b={p:d,spec:e,off:o,from:t,yaw:e.yaw||0,yawV:0,yaw0:e.yaw||0,ky:e.kYaw??1.6,cy:e.cYaw??.55,tx:0,tz:0,up:{x:0,y:1,z:0},taut:1,name:e.load};b.cord=this.cord(t,d,c+o,e.thick,e.color),b.cord.off=o,b.cord.load=b,this.loads.push(b),e.ref=b}}cord(e,t,a,n=1.7,s=0){let r=this.link(e,t,a,!0);return r.thick=n,r.color=s,this.cords.push(r),r}setPivot(e,t){e.s=t;let a=e.len*t,n=e.len-a;e.cA.len=Math.hypot(a,e.h),e.cB.len=Math.hypot(n,e.h)}step(e){if(this.asleep)return!1;this.lag=Math.min((this.lag||0)+e,1/25);let t=1/600,a=Math.floor(this.lag/t+1e-6);if(a<2)return!0;this.lag-=a*t,e=a*t;let n=this.p,s=this.c,r=this.wind;this.t+=e;for(let m of n)m.qx=m.x,m.qy=m.y,m.qz=m.z;let c=Math.exp(-(this.damp+(this.mv0<7?5:this.mv0<18?1.5:0))*t),o=n.length,h=this.fv,d=this.vm;if(!this.rig)for(let m of this.arms)this._tors(m,0);for(let m of this.loads)if(m.goal){let u=m.p,p=420*u.m,g=34*u.m;u.fx+=(m.goal.x-u.x)*p-u.vx*g,u.fy+=(m.goal.y-u.y)*p-u.vy*g+2600*u.m,u.fz+=(m.goal.z-u.z)*p*.4-u.vz*g}for(let m=0;m<a;m++){if(this.sub&&this.sub(t,(m+1)/a),this.rig)for(let u of this.arms)this._tors(u,t);for(let u=0;u<o;u++){let p=n[u];if(!p.w){p.px=p.x,p.py=p.y,p.pz=p.z;continue}let g=p.drag*.9;p.vx+=(p.fx*p.w+(r.x-p.vx)*g*(r.on||0))*t,p.vy+=(-2600+p.fy*p.w+r.y*g)*t,p.vz+=(p.fz*p.w+(r.z-p.vz)*g*(r.on||0))*t,p.vx=h.x+(p.vx-h.x)*c,p.vy=h.y+(p.vy-h.y)*c,p.vz*=c,p.px=p.x,p.py=p.y,p.pz=p.z,p.x+=p.vx*t,p.y+=p.vy*t,p.z+=p.vz*t}for(let u=0;u<3;u++){let p=u&1;for(let g=0;g<s.length;g++){let f=s[p?s.length-1-g:g];if(f.rig){this._rig(f,f.rig);continue}let l=f.a,y=f.b,_=y.x-l.x,x=y.y-l.y,M=y.z-l.z,w=Math.sqrt(_*_+x*x+M*M)||1e-6;if(f.one&&(w<=f.len||y.kin))continue;let v=l.w+y.w;if(!v)continue;let S=(w-f.len)/w/v;l.x+=_*S*l.w,l.y+=x*S*l.w,l.z+=M*S*l.w,y.x-=_*S*y.w,y.y-=x*S*y.w,y.z-=M*S*y.w}this._touch()}for(let u=0;u<o;u++){let p=n[u];if(!p.w)continue;let g=(p.x-p.px)/t,f=(p.y-p.py)/t,l=(p.z-p.pz)/t,y=g*g+f*f+l*l;if(y>d*d){let _=d/Math.sqrt(y);g*=_,f*=_,l*=_}p.vx=g,p.vy=f,p.vz=l}}let b=0;for(let m=0;m<o;m++){let u=n[m];u.fx=u.fy=u.fz=0,u.w&&(b=Math.max(b,(Math.abs(u.x-u.qx)+Math.abs(u.y-u.qy)+Math.abs(u.z-u.qz))/e))}for(let m of this.loads)b=Math.max(b,this._pose(m,e));if(this.mv0=b,b<2.6&&!r.on){if(this.still+=e,this.still>.35){this.asleep=!0;for(let m of n)m.vx=m.vy=m.vz=0}}else this.still=0;return!0}_tors(e,t){if(e.lie>=1)return;let a=e.B.x-e.A.x,n=e.B.z-e.A.z,s=Math.hypot(a,n)||1,r=Math.cos(e.yaw),c=Math.sin(e.yaw),o=-n/s,h=a/s,d=v=>{let S=v.b;if(S.kin)return 0;let E=S.x-v.a.x,R=S.y-v.a.y,I=S.z-v.a.z;return E*E+R*R+I*I>v.len*v.len*.96?1:0},b=d(e.ka),m=d(e.kb),u=.15+b*e.mA,p=.15+m*e.mB,g=b+m?e.cY:Math.max(e.cY,.85),f=Math.atan2(a*c-n*r,a*r+n*c),l=e.len*e.s,y=e.len-l,_=((e.B.vx-e.A.vx)*o+(e.B.vz-e.A.vz)*h)/s,x=e.kY*e.kY*f-2*g*e.kY*_,M=-x*l*u,w=x*y*p;if(t){let v=e.A,S=e.B,E=M*v.w*t,R=w*S.w*t;v.vx+=o*E,v.vz+=h*E,S.vx+=o*R,S.vz+=h*R}else e.A.fx+=o*M,e.A.fz+=h*M,e.B.fx+=o*w,e.B.fz+=h*w;if(this.lev){let v=Math.atan2(e.B.y-e.A.y,s),S=(e.B.vy-e.A.vy)/e.len,E=this.lev*this.lev*v+2*.45*this.lev*S;e.A.fy+=E*l*u,e.B.fy-=E*y*p}}_rig(e,t){let a=t.A,n=t.B,s=e.a,r=t.P,c=t.s,o=n.x-a.x,h=n.y-a.y,d=n.z-a.z,b=Math.sqrt(o*o+h*h+d*d)||1e-6;o/=b,h/=b,d/=b;let m=t.h/Math.sqrt(Math.max(1e-4,1-h*h));r.x=a.x+o*b*c-o*h*m,r.y=a.y+h*b*c+(1-h*h)*m,r.z=a.z+d*b*c-d*h*m;let u=r.x-s.x,p=r.y-s.y,g=r.z-s.z,f=Math.sqrt(u*u+p*p+g*g)||1e-6;if(f<=e.len)return;u/=f,p/=f,g/=f;let l=t.h/b*(u*o+p*h+g*d),y=1-c,_=y*p+l,x=c*p-l,M=u*u+g*g,w=s.w+a.w*(y*y*M+_*_)+n.w*(c*c*M+x*x);if(!w)return;let v=(f-e.len)/w,S=v*a.w,E=v*n.w;s.x+=u*v*s.w,s.y+=p*v*s.w,s.z+=g*v*s.w,a.x-=u*y*S,a.y-=_*S,a.z-=g*y*S,n.x-=u*c*E,n.y-=x*E,n.z-=g*c*E}_touch(){let e=this.loads,t=this.floor;for(let a=0;a<e.length;a++){let n=e[a].p;if(n.z<this.minZ+n.r*.5&&(n.z=this.minZ+n.r*.5),n.w&&n.x-n.r<this.x0&&(n.x+=(this.x0-n.x+n.r)*.06),t&&n.y-e[a].fr<t.y){n.y=t.y+e[a].fr;let s=t.mu??.5;n.x+=(n.px-n.x)*s,n.z+=(n.pz-n.z)*s}if(n.r)for(let s=a+1;s<e.length;s++){let r=e[s].p;if(!r.r)continue;let c=r.x-n.x,o=r.y-n.y,h=r.z-n.z,d=(n.r+r.r)*(this.soft??1),b=c*c+o*o+h*h;if(b>=d*d||b<1e-6)continue;let m=n.w+r.w;if(!m)continue;let u=Math.sqrt(b),p=(u-d)/u/m*.5;n.x+=c*p*n.w,n.y+=o*p*n.w,n.z+=h*p*n.w,r.x-=c*p*r.w,r.y-=o*p*r.w,r.z-=h*p*r.w}}if(t)for(let a of this.arms)for(let n of[a.A,a.B,a.P])n.w&&n.y<t.y+6&&(n.y=t.y+6)}_pose(e,t){let a=e.p,n=e.from,s=n.x-a.x,r=n.y-a.y,c=n.z-a.z,o=Math.hypot(s,r,c)||1,h=1-Math.exp(-t*26);e.taut=o/e.cord.len;let d=e.taut>.985?1:0,b=e.up,m=d?s/o:0,u=d?r/o:1,p=d?c/o:0;b.x+=(m-b.x)*h,b.y+=(u-b.y)*h,b.z+=(p-b.z)*h;let g=e.armYaw?e.armYaw():0,f=e.yaw-e.yaw0-g;return e.wrap&&(f=Math.atan2(Math.sin(f),Math.cos(f))),e.yawV+=(-f*e.ky*e.ky*4-e.yawV*e.cy*2.2+(e.tw||0))*t,e.tw=0,e.yaw+=e.yawV*t,Math.abs(e.yawV)*30}};var vn=(i,e,t,a)=>{let n=new oa(new Float32Array(a*t),t);return n.setUsage(ti),i.setAttribute(e,n),n},Ua=["#0b3b47","#FF6B1A","#F3EEE4","#B98A45","#00303C","#e9e2d6"].map(da),zf="uniform float uFl; attribute vec3 aE; attribute vec3 iA; attribute vec3 iB; attribute vec4 iP; attribute vec3 iC; varying vec4 vCd; varying vec3 vCc;",sl="vec3 cA=iA,cB=iB; float cR=max(iP.x,1.1),cK=min(5.*cR/max(length(cB-cA),1.),.22),ct=aE.x<-.5?cK*aE.y:aE.x>.5?1.-cK*aE.y:mix(cK,1.-cK,position.y); vec3 cc=mix(cA,cB,ct); cc.y-=iP.y*4.*ct*(1.-ct); vec3 td=normalize(cB-cA+vec3(1e-5)); td.y-=iP.y*4.*(1.-2.*ct)/max(length(cB-cA),1.); if(cc.y<uFl+iP.x){ cc.y=uFl+iP.x; td.y=0.; td.x+=1e-4; } td=normalize(td); vec3 s1=normalize(cross(td,vec3(.02,.05,1.))); vec3 s2=cross(s1,td);",pc=class{constructor(e=80){let t=[[-1,0,1],[-1,.1,1.75],[-1,.82,1.75],[-1,1,1]],a=[...t,...Array.from({length:19},(p,g)=>[0,0,1,(g+1)/20]),...t.slice().reverse().map(([,p,g])=>[1,p,g])],n=9,s=[],r=[],c=[],o=[];a.forEach(([p,g,f,l=p<0?0:1],y)=>{for(let _=0;_<=n;_++){let x=_/n*2*Math.PI,M=Math.sin(x),w=Math.cos(x);if(s.push(M,l,w),r.push(M,0,w),c.push(p,g,f),y&&_<n){let v=y*(n+1)+_,S=v-n-1;o.push(S,S+1,v,v,S+1,v+1)}}});let h=new Ni;h.setIndex(o),h.setAttribute("position",new Ue(s,3)),h.setAttribute("normal",new Ue(r,3)),h.setAttribute("aE",new Ue(c,3)),this.a=vn(h,"iA",3,e),this.b=vn(h,"iB",3,e),this.p=vn(h,"iP",4,e),this.c=vn(h,"iC",3,e),this.g=h,this.n=0,this.max=e;let d=sl+"transformed=cc+(s1*position.x+s2*position.z)*(aE.z>1.?mix(cR*aE.z,iP.x,iP.w):iP.x); vCd=vec4(ct*length(cB-cA),atan(position.z,position.x),iP.x,iP.z); vCc=iC;",b=sl+"objectNormal=normalize(s1*position.x+s2*position.z);";this.fl={value:-1e5};let m=Mt(new pt({color:16777215,roughness:.78,clearcoat:.001}),{key:"cord",lite:1,uniforms:{uFl:this.fl},vh:zf,vb:d.replace(sl,""),vn:b,fh:"varying vec4 vCd; varying vec3 vCc;",fc:"float ph=vCd.x*1.55/max(vCd.z,.6), tw=sin(ph+vCd.y*2.)*(1.-smoothstep(.9,2.4,fwidth(ph))); diffuseColor.rgb=vCc*(.88+.18*tw);"});this.mesh=new lt(h,m),this.mesh.frustumCulled=!1;let u=Ln({vh:zf,vb:d,vn:"",uniforms:{uFl:this.fl}});this.mesh.userData.depthMat=u.depthMat,this.mesh.userData.maskMat=u.maskMat}begin(){this.n=0}add(e,t,a,n,s,r,c,o=1.2,h=Ua[0],d=0){let b=this.n++;if(b>=this.max)return;this.a.setXYZ(b,e,t,a),this.b.setXYZ(b,n,s,r);let m=Math.hypot(e-n,t-s,a-r),u=c>m*1.004?Math.min(Math.sqrt(.375*m*(c-m))||0,m*.22+10):0;this.p.setXYZW(b,o,u,0,d),this.c.setXYZ(b,h.x,h.y,h.z)}end(){this.g.instanceCount=Math.min(this.n,this.max);for(let e of[this.a,this.b,this.p,this.c,this.u].filter(Boolean))e.needsUpdate=!0}},Uf=`attribute vec4 aR; attribute vec3 iA; attribute vec3 iB; attribute vec4 iP; attribute vec3 iC; attribute vec3 iU; varying vec3 vCc;
vec3 rodAt(float u,out vec3 t){ vec3 d=iB-iA; float L=length(d); vec3 dx=d/L; vec3 up=normalize(iU-dx*dot(iU,dx)); float s=iP.y,h=iP.x; float k=u<s?(1.-u/max(s,.02)):((u-s)/max(1.-s,.02)); float arch=iP.w; float y=h*(1.-k*k)*arch; float dy=(u<s?2.*k/max(s,.02):-2.*k/max(1.-s,.02))*h*arch/L; t=normalize(dx+up*dy); return iA+d*u+up*y; }`,Of="vec3 rt; vec3 rc; { float L=length(iB-iA); float sl=2.*iP.x*iP.w/(max(aR.x<.5?iP.y:1.-iP.y,.02)*L); float u=aR.x+aR.y/(L*sqrt(1.+sl*sl)); rc=rodAt(clamp(u,0.,1.),rt); } vec3 rs=normalize(cross(rt,iU+vec3(0.,0.,1e-4))); vec3 ru=cross(rs,rt); objectNormal=normalize(rt*normal.x+ru*normal.y+rs*normal.z);",Bf="float ex=aR.z; transformed=rc+rt*ex+(ru*position.y+rs*position.z)*mix(1.,iP.z,aR.w); vCc=iC;",mc=class{constructor(e=24,t){let a=[],n=[],s=[],r=[];for(let m=0;m<=72;m++){let u=m/72,p=.74+.26*Math.pow(Math.sin(Math.PI*Math.min(1,Math.max(0,u))),.5);for(let g=0;g<=14;g++){let f=g/14*2*Math.PI;a.push(0,Math.cos(f)*p,Math.sin(f)*p),n.push(0,Math.cos(f),Math.sin(f)),s.push(u,(1-2*u)*5.6,0,1)}}for(let m=0;m<72;m++)for(let u=0;u<14;u++){let p=m*15+u,g=p+14+1;r.push(p,p+1,g,g,p+1,g+1)}for(let m of[0,1]){let u=new Za(4.6,1.75,12,28),p=a.length/3,g=m?1:-1;for(let f=0;f<u.attributes.position.count;f++)a.push(0,u.attributes.position.getY(f),u.attributes.position.getZ(f)),n.push(u.attributes.normal.getX(f),u.attributes.normal.getY(f),u.attributes.normal.getZ(f)),s.push(m,0,u.attributes.position.getX(f),0);for(let f of u.index.array)r.push(f+p)}let h=new Ni;h.setAttribute("position",new Ue(a,3)),h.setAttribute("normal",new Ue(n,3)),h.setAttribute("aR",new Ue(s,4)),h.setIndex(r),this.a=vn(h,"iA",3,e),this.b=vn(h,"iB",3,e),this.p=vn(h,"iP",4,e),this.c=vn(h,"iC",3,e),this.u=vn(h,"iU",3,e),this.g=h,this.max=e,this.n=0,this.color=t||Ua[0];let d=Mt(new pt({color:16777215,roughness:.42,metalness:0,clearcoat:.7,clearcoatRoughness:.16}),{key:"arm",lite:1,vh:Uf,vn:Of,vb:Bf,fh:"varying vec3 vCc;",fc:"diffuseColor.rgb=vCc;"});this.mesh=new lt(h,d),this.mesh.frustumCulled=!1;let b=Ln({vh:Uf,vn:Of,vb:Bf});this.mesh.userData.depthMat=b.depthMat,this.mesh.userData.maskMat=b.maskMat}begin(){this.n=0}add(e,t,a,n,s=2.6,r=this.color,c=1,o=null){let h=this.n++;if(!(h>=this.max)){if(o){let d=t.x-e.x,b=t.y-e.y,m=t.z-e.z,u=o.x-e.x-d*n,p=o.y-e.y-b*n,g=o.z-e.z-m*n,f=(u*d+p*b+g*m)/(d*d+b*b+m*m||1);this.u.setXYZ(h,u,p,g),a=Math.min(a*1.6,Math.max(a*.7,Math.hypot(u-d*f,p-b*f,g-m*f)))}else this.u.setXYZ(h,0,1,0);this.a.setXYZ(h,e.x,e.y,e.z),this.b.setXYZ(h,t.x,t.y,t.z),this.p.setXYZW(h,a,n,s,c),this.c.setXYZ(h,r.x,r.y,r.z)}}end(){this.g.instanceCount=Math.min(this.n,this.max);for(let e of[this.a,this.b,this.p,this.c,this.u].filter(Boolean))e.needsUpdate=!0}};function rl(i,e,t={}){let a=new Ya,n=t.r??8,s=t.clip||0,r=-i/2,c=-e/2;a.moveTo(r+n,c),a.lineTo(r+i-n,c),a.quadraticCurveTo(r+i,c,r+i,c+n),s?(a.lineTo(r+i,c+e-s),a.lineTo(r+i-s,c+e),a.lineTo(r+s,c+e),a.lineTo(r,c+e-s)):(a.lineTo(r+i,c+e-n),a.quadraticCurveTo(r+i,c+e,r+i-n,c+e),a.lineTo(r+n,c+e),a.quadraticCurveTo(r,c+e,r,c+e-n)),a.lineTo(r,c+n),a.quadraticCurveTo(r,c,r+n,c);for(let g of t.holes||[]){let f=new un;f.absellipse(g[0],g[1],g[2],g[2],0,Math.PI*2,!0),a.holes.push(f)}let o=t.d??2,h=Math.min(o*.32,.8),d=new bn(a,{depth:o-2*h,bevelEnabled:!0,bevelThickness:h,bevelSize:h,bevelOffset:-h,bevelSegments:2,curveSegments:28});d.translate(0,0,-(o-2*h)/2);let b=d.attributes.position,m=d.attributes.normal,u=new Float32Array(b.count*2);if(t.curl)for(let g=0;g<b.count;g++)b.setZ(g,b.getZ(g)+t.curl*((b.getY(g)/e*2)**2-.3));for(let g=0;g<b.count;g++){let f=b.getX(g)/i+.5;u[g*2]=m.getZ(g)<-.5?1-f:f,u[g*2+1]=b.getY(g)/e+.5}d.setAttribute("uv",new Nt(u,2));let p=new Float32Array(b.count);for(let g=0;g<b.count;g++)p[g]=m.getZ(g)>.5?1:m.getZ(g)<-.5?-1:0;return d.setAttribute("aSide",new Nt(p,1)),d}var qi=(i,e,t=0,a=0,n=0)=>{let s=new Za(i,e,14,48);return s.translate(t,a,n),s},Cx="vec3 fb=texture(uPl,vUv0*vec2(1.7,2.3)+vI0*.37).rgb,fb2=texture(uPl,vUv0.yx*7.1+vI0*.71).rgb; float fh=(fb.z-.5)*.10+(fb2.z-.5)*.16;";function ol(i={}){let e=i.atlas;return Mt(new pt({color:i.color||16777215,roughness:i.rough??.82,metalness:0,clearcoat:.001,specularIntensity:.35}),{key:"stock"+(e?"a":"")+(i.map?"m":"")+(i.key||""),env:1.3,uniforms:{uAt:{value:i.map||null},uAn:{value:e||new se(1,1)},uBk:{value:new Ke(i.back||i.color||"#fff")}},vh:`attribute float aSide; ${e?"attribute vec2 aCell; attribute vec3 aTint;":""} varying vec2 vUv0; varying float vSd; varying vec2 vCe; varying float vI0; varying vec3 vTi;`,vb:`vUv0=uv; vSd=aSide; vCe=${e?"aCell":"vec2(0.)"}; vTi=${e?"aTint":"vec3(1.)"}; vI0=${e?"aCell.x*3.1+aCell.y":"0."};`,fh:"uniform sampler2D uAt; uniform vec2 uAn; uniform vec3 uBk; varying vec2 vUv0; varying float vSd; varying vec2 vCe; varying float vI0; varying vec3 vTi;",fc:Cx+`diffuseColor.rgb*=vTi; ${i.map?`{ vec2 a=(vCe+vec2(vUv0.x,1.-vUv0.y))/uAn; a.y=1.-a.y; vec4 tx=texture(uAt,a); if(vSd>.4) diffuseColor.rgb=mix(diffuseColor.rgb,tx.rgb,tx.a); ${i.backMap||""} }`:""} if(vSd<-.4&&${i.useBack?"true":"false"}) diffuseColor.rgb=uBk; diffuseColor.rgb*=1.+fh; if(abs(vSd)<.4) diffuseColor.rgb*=.90;`,fr:"roughnessFactor=clamp(roughnessFactor+fh*.8,0.,1.);"})}var Oa=(i,e=.24,t="")=>Mt(new pt({color:i,roughness:e,metalness:1}),{key:"metal"}),jf=()=>Mt(new pt({color:"#e6b06a",roughness:.24,metalness:1}),{key:"peg",vh:"varying vec3 vL;",vb:"vL=position;",fh:"varying vec3 vL;",fc:"float bz=texture(uPl,vec2(vL.z*.021,.37)).z*.6+texture(uPl,vec2(vL.z*.13,.11)).z*.4; float an=atan(vL.y,vL.x)/6.2832; float ft=smoothstep(3.,64.,vL.z); diffuseColor.rgb*=(.80+.34*bz)*mix(.40,1.,length(vL.xy)>10.?1.:ft);",fr:"roughnessFactor=clamp(roughnessFactor+(bz-.5)*.36,.08,1.);",fo:"outgoingLight*=mix(.55,1.,length(vL.xy)>10.?1.:ft);"}),Gf=(i=150)=>{let e=[[0,0],[17,0],[17.6,1],[17,2.8],[12.5,4.6],[9,6.4],[7.2,9.5],[6.4,15],[6,i-16],[6.6,i-9],[6.6,i-7],[4.9,i-4.5],[4.4,i],[4.9,i+4.5],[6.8,i+7],[9.8,i+8.6],[12,i+12],[12.6,i+15.5],[11.8,i+19],[9,i+22],[4.6,i+23.6],[0,i+24]],t=[];for(let n=0;n<e.length-1;n++)for(let s=0;s<4;s++)t.push(new se(e[n][0]+(e[n+1][0]-e[n][0])*s/4,e[n][1]+(e[n+1][1]-e[n][1])*s/4));t.push(new se(...e.at(-1)));let a=new Ss(t,56);return a.rotateX(Math.PI/2),a};function cl(i,e,t,a,n){let s=document.createElement("canvas");s.width=i*t,s.height=e*a;let r=s.getContext("2d");for(let o=0;o<t*a;o++)r.save(),r.translate(o%t*i,(o/t|0)*e),r.beginPath(),r.rect(0,0,i,e),r.clip(),n(r,o,i,e),r.restore();let c=new fn(s);return c.colorSpace=Xt,c.anisotropy=8,c.generateMipmaps=!0,c.minFilter=ga,c}var ya=(i,e,t)=>{let a=new Kn(i,e,t);return a.frustumCulled=!1,a.instanceMatrix.setUsage(ti),a},hl=(i,e,t,a)=>{i.setAttribute(e,new oa(new Float32Array(t),a))};var Hf,ll=new O(0,1,0),yn=new O,Vf=new Wt,Vs=new Wt,Le=(i,e=0,t=1)=>Math.min(t,Math.max(e,i)),St=(i,e,t)=>i+(e-i)*t,Tt=(i,e,t)=>{let a=Le((t-i)/(e-i));return a*a*(3-2*a)},ra=class{constructor(e,t,a={}){this.c=e,this.el=t,this.g=new ba,this.g.visible=!1,e.st.scene.add(this.g),this.w=new bc,this.top=0,this.h=800,this.p=0,this.objs=new Map,this.awake=0,a.cords!==0&&(this.cords=new pc(a.cords||60),this.g.add(this.cords.mesh),e.st.cast(this.cords.mesh)),a.arms!==0&&(this.arms=new mc(a.arms||16,a.armCol),this.g.add(this.arms.mesh),e.st.cast(this.arms.mesh)),this.cc=a.cordCol||Ua[0],this.cr=a.cordR||1.25,this.ar=a.armR||2.7}async init(){}add(e,t=!0){return this.g.add(e),t&&this.c.st.cast(e),e}async load(e){let t=await Wi(e.spec.load,this.lv||0),a=e.spec.s||1;return t.scale.setScalar(a),this.objs.set(e,t),this.add(t),t}async loads(){await Promise.all(this.w.loads.filter(e=>e.spec.load&&!e.spec.own).map(e=>this.load(e)))}pin(e,t,a){let n=new lt(Gf(a),Hf=Hf||jf());return n.position.set(e,t,0),this.add(n),n}static off(e,t){return(e.top||0)*t}place(e,t){t.position.set(e.p.x,e.p.y,e.p.z),Vf.setFromUnitVectors(ll,yn.set(e.up.x,e.up.y,e.up.z).normalize()),Vs.setFromAxisAngle(ll,e.yaw),t.quaternion.copy(Vf).multiply(Vs),e.lie>0&&t.quaternion.slerp(e.restQ,e.lie)}sync(){let e=this.w;if(this.cords){this.cords.begin();for(let t of e.cords){if(t.hide)continue;let a=t.load&&t.load.vp||t.b,n=a.x,s=a.y,r=a.z,c=t.len;if(t.off){let b=t.load;if(b){let m=this.objs.get(b);m?Vs.copy(m.quaternion):Vs.setFromUnitVectors(ll,yn.set(b.up.x,b.up.y,b.up.z).normalize()),yn.set(0,t.off,0).applyQuaternion(Vs),n+=yn.x,s+=yn.y,r+=yn.z,c-=t.off}}let o=t.a.x,h=t.a.y,d=t.a.z;if(t.a.eye){let b=4.6*(e.floor?Le((h-e.floor.y-8)/24):1);h-=b,c-=b}if(t.under){let[b,m]=t.under;yn.set(0,10-m,-5).applyQuaternion(this.objs.get(b).quaternion);let u=b.p.y+yn.y,p=Le((h-u)/Math.max(1,h-s));o+=(n-o)*p,h+=(s-h)*p,d=b.p.z+yn.z,c*=1-p}this.cords.add(o,h,d,n,s,r,c,t.thick?this.cr*t.thick:this.cr,t.col||this.cc,t.plain)}this.extra&&this.extra(),this.cords.end()}if(this.arms){this.arms.begin();for(let t of e.arms)this.arms.add(t.A,t.B,t.h,t.s,t.r||this.ar,t.col||this.arms.color,t.arch??1,t.P);this.arms.end()}}pose(){for(let[e,t]of this.objs)this.place(e,t)}layout(){this.g.scale.setScalar(this.c.s),this.g.position.y=-this.top,this.H=(this.hs||this.c.H)/this.c.s,this.W=this.c.W/this.c.s}near(e){return e+this.c.H>this.top-260*this.c.s&&e<this.top+this.h+60}prog(){return this.p}step(e){return this.w.step(e)}update(e){return this.step(e)}proj(e,t,a){let n=this.c,s=n.D/(n.D-a*n.s),r=n.st.ex,c=n.st.ey,o=-this.top+t*n.s+n.v+n.H/2;return{x:n.W/2+r+(e*n.s-r)*s,y:n.H/2-c-(o-c)*s,k:s*n.s}}unproj(e,t,a){let n=this.c,s=n.D/(n.D-a*n.s),r=n.st.ex,c=n.st.ey;return{x:((e-n.W/2-r)/s+r)/n.s,y:((n.H/2-t-c)/s+c-n.v-n.H/2+this.top)/n.s}}pick(e,t){let a=null,n=1e9;for(let s of this.w.loads){if(s.nopick)continue;let r=s.vp||s.p,c=this.proj(r.x,r.y,r.z),o=(s.pr||s.p.r||40)*c.k*1.08,h=Math.hypot(c.x-e,c.y-t);h<o&&h/o-s.p.z*.002<n&&(n=h/o-s.p.z*.002,a=s)}return a}breeze(e,t,a,n){let s=!1;for(let r of this.w.loads){if(r.lie>=1)continue;let c=r.vp||r.p,o=this.proj(c.x,c.y,c.z),h=(r.p.r||40)*o.k+40,d=Math.hypot(o.x-e,o.y-t);if(d<h){let b=(1-d/h)*r.p.m*9;r.p.fx+=Le(a,-900,900)*b*.1,r.p.fy+=Le(n,-900,900)*b*.04,r.tw=(r.tw||0)+Le(a,-900,900)*.01*(1-d/h),s=!0}}return s&&this.w.wake(),s}take(e,t){e.z0=e.p.z,e.hx=e.p.x,e.hy0=e.p.y;let a=this.unproj(t.x,t.y,e.p.z);e.gx=e.p.x-a.x,e.gy=e.p.y-a.y,e.goal={x:e.p.x,y:e.p.y,z:e.p.z},this.w.wake()}drag(e,t,a){let n=this.unproj(t.x,t.y,e.z0),s=n.x+e.gx*.6-e.hx,r=n.y+e.gy*.6-e.hy0,c=Math.hypot(s,r)||1,o=this.reach||180,h=o*(1-Math.exp(-c/o))/c;e.goal.x=e.hx+s*h,e.goal.y=e.hy0+r*h,e.goal.z=e.z0+30,e.tw=(e.tw||0)+Le(a,-2400,2400)*.055,this.w.wake()}release(e){e.goal=null,this.w.wake()}gust(e){let t=this.w;if(Math.abs(e)<40){t.wind.on=0;return}let a=1700*Math.tanh(e/this.c.s/1700)*(this.gk||1),n=t.t;t.wind.on=.55,t.wind.x=a*.055*Math.sin(n*2.1),t.wind.z=Math.abs(a)*.02*Math.sin(n*1.7+1),t.wind.y=a*.1/(this.gk||1);for(let s=0;s<t.loads.length;s++){let r=t.loads[s];r.tw=(r.tw||0)+a*.0011*Math.sin(s*2.4+1)/Math.sqrt(this.gk||1)}t.wake()}};var qt=(i,e,t,a)=>({x0:i,x1:e,y0:t,y1:a}),gc=[{w:8.4,d:6.6,h:9.6,r:17.6,o:1.9,f:[{...qt(-1.7,1.7,0,5.9),arch:1},qt(-6.4,-3.5,3.4,6.9),qt(3.5,6.4,3.4,6.9),{c:[0,12.2,1.55]}],s:[qt(-4.4,-1.7,3.4,6.9),qt(1.7,4.4,3.4,6.9)]},{w:6.7,d:5.7,h:14.6,r:21.4,o:1.6,f:[qt(-4.6,-1.7,0,5.4),qt(1.4,4.3,2.6,6),qt(-4.4,-1.6,8.9,12.4),qt(1.5,4.3,8.9,12.4),qt(-1.1,1.1,15.3,17.6)],s:[qt(-1.4,1.4,2.6,6),qt(-3.6,-1.2,8.9,12.4),qt(1.2,3.6,8.9,12.4)]},{w:10.4,d:6,h:7.9,r:14.4,o:1.8,ch:[4.6,-1.2,1.35,17],f:[qt(-3.4,-.4,0,5.2),qt(-8.2,-5.2,2.6,5.8),qt(1.8,4.4,2.6,5.8),qt(5.6,8.2,2.6,5.8),{c:[0,10.3,1.2]}],s:[qt(-1.7,1.7,2.6,5.8)]}];function dl(i,e){let t=[],a=[],n=[],s=(l,y,_,x,M)=>{let w=y.clone().sub(l),v=_.clone().sub(l),S=M||w.cross(v).normalize();for(let E of[l,y,_])t.push(E.x,E.y,E.z),a.push(S.x,S.y,S.z),n.push(x)},r=(l,y,_)=>new O(l,y,_),c=(l,y,_,x,M)=>{s(l,y,_,M),s(l,_,x,M)},h=(l,y,_,x,M,w,v)=>{let S=(E,R,I)=>r(E?y:l,R?x:_,I?w:M);c(S(0,0,1),S(1,0,1),S(1,1,1),S(0,1,1),v),c(S(1,0,0),S(0,0,0),S(0,1,0),S(1,1,0),v),c(S(1,0,1),S(1,0,0),S(1,1,0),S(1,1,1),v),c(S(0,0,0),S(0,0,1),S(0,1,1),S(0,1,0),v),c(S(0,1,1),S(1,1,1),S(1,1,0),S(0,1,0),v)},{w:d,d:b,h:m,r:u,o:p}=i,g=(u-m)/d;if(e){let l=[[-d,0],[d,0],[d,m],[0,u],[-d,m]];for(let y of[b,-b]){let _=l.map(x=>r(x[0],x[1],y));y<0&&_.reverse(),s(_[0],_[1],_[2],0),s(_[0],_[2],_[4],0),s(_[2],_[3],_[4],0)}c(r(d,0,b),r(d,0,-b),r(d,m,-b),r(d,m,b),0),c(r(-d,0,-b),r(-d,0,b),r(-d,m,b),r(-d,m,-b),0)}else{let l=(E,R,I,N)=>{let C=new Ya(E.map(V=>new se(...V)));for(let V of R){let $=new un;if(V.c)$.absellipse(V.c[0],V.c[1],V.c[2],V.c[2],0,Math.PI*2,!0);else if(V.arch){let ne=(V.x0+V.x1)/2,Ie=(V.x1-V.x0)/2;$.moveTo(V.x0,V.y0+.01),$.lineTo(V.x0,V.y1-Ie),$.absarc(ne,V.y1-Ie,Ie,Math.PI,0,!0),$.lineTo(V.x1,V.y0+.01),$.closePath()}else{let ne=Math.max(V.y0,.01);$.moveTo(V.x0,ne),$.lineTo(V.x0,V.y1),$.lineTo(V.x1,V.y1),$.lineTo(V.x1,ne),$.closePath()}C.holes.push($)}let L=new bn(C,{depth:.85,bevelEnabled:!1,curveSegments:7}),F=L.index?L.toNonIndexed():L,U=F.attributes.position,D=r(),H=r(),G=r();for(let V=0;V<U.count;V+=3){D.fromBufferAttribute(U,V),H.fromBufferAttribute(U,V+1),G.fromBufferAttribute(U,V+2);let $=(D.x+H.x+G.x)/3,ne=(D.y+H.y+G.y)/3,P=Math.abs(D.z-H.z)+Math.abs(H.z-G.z)>.1&&R.some(X=>X.c?Math.hypot($-X.c[0],ne-X.c[1])<X.c[2]+.05:$>X.x0-.05&&$<X.x1+.05&&ne>X.y0-.05&&ne<X.y1+.05);s(D.clone().applyMatrix4(N),H.clone().applyMatrix4(N),G.clone().applyMatrix4(N),P?3:0)}},y=[[-d,0],[d,0],[d,m],[0,u],[-d,m]],_=[[-b+.85,0],[b-.85,0],[b-.85,m],[-b+.85,m]],x=(E,R,I)=>new ht().makeRotationY(I).setPosition(E,0,R);l(y,i.f,0,x(0,b-.85,0)),l(_,i.s,0,x(d-.85,0,Math.PI/2)),l(_,i.s,0,x(-d+.85,0,-Math.PI/2));let M=2.6,w=d-1.1,v=m-.1,S=u-1.3;for(let E of[b-M]){let I=r(-1*w,0,E),N=r(1*w,0,E),C=r(1*w,v,E),L=r(0,S,E),F=r(-1*w,v,E);s(I,N,C,2),s(I,C,F,2),s(F,C,L,2)}c(r(d-M,0,b-1),r(d-M,0,-b+1),r(d-M,m,-b+1),r(d-M,m,b-1),2),c(r(-d+M,0,-b+1),r(-d+M,0,b-1),r(-d+M,m,b-1),r(-d+M,m,-b+1),2)}{let l=b+p,y=d+p,_=e?.2:.95,x=g/Math.hypot(1,g),M=1/Math.hypot(1,g),w=v=>u-Math.abs(v)*g+.02;for(let v of[1,-1]){let S=r(0,w(0),0),E=r(v*y,w(y),0),R=r(v*x*_,M*_,0),I=E.clone().add(R),N=r(0,w(0)+_/M,0),C=(F,U)=>F.clone().setZ(U),L=(F,U,D,H,G)=>v>0?c(F,U,D,H,G):c(H,D,U,F,G);L(C(N,l),C(I,l),C(I,-l),C(N,-l),1),L(C(S,-l),C(E,-l),C(E,l),C(S,l),1),L(C(E,l),C(E,-l),C(I,-l),C(I,l),1),L(C(S,l),C(E,l),C(I,l),C(N,l),1),L(C(N,-l),C(I,-l),C(E,-l),C(S,-l),1)}if(i.ch){let[v,S,E,R]=i.ch;h(v-E,v+E,u-v*g-1,R,S-E,S+E,1)}}for(let l=1;l<t.length;l+=3)t[l]-=9;let f=new yt;return f.setAttribute("position",new Ue(t,3)),f.setAttribute("normal",new Ue(a,3)),f.setAttribute("aP",new Ue(n,1)),f}var Ws={value:0},Wf=()=>Mt(new pt({color:16777215,roughness:.86,side:Qa,specularIntensity:.5}),{key:"lodge",lite:1,uniforms:{uLamp:Ws},vh:"attribute vec3 aT,aR; attribute vec4 aL; attribute float aP; varying vec3 vT; varying float vP; varying vec3 vO; varying vec4 vL;",vb:"vT=aP>.5&&aP<1.5?aR:aT; vP=aP; vO=position; vL=aL;",fh:"varying vec3 vT; varying float vP; varying vec3 vO; varying vec4 vL; uniform float uLamp;",fc:"vec3 fb=texture(uPl,vO.xy*.021+vL.xy*3.1).rgb; diffuseColor.rgb=vT*(.965+.07*(fb.z-.5)+.05*(texture(uPl,vO.zy*.05+vL.yx*5.).z-.5)); float lamp=smoothstep(vL.x,vL.x+.035,uLamp)*vL.y; bool pane=vP>1.5&&vP<2.5; if(pane) diffuseColor.rgb=vec3(.035,.030,.026);",fo:"vec3 wm=mix(vec3(1.,.47,.13),vec3(1.,.66,.34),vL.z); float dl=length(vec3(vO.x,vO.y+4.2,vO.z*.6)); if(pane) outgoingLight+=wm*lamp*(1.15+3.1*exp(-dl*dl*.028)); else { float in_=gl_FrontFacing?0.:1.; outgoingLight+=vT*wm*lamp*(vP>2.5?1.05:.17*exp(-dl*dl*.010)*(vP>.5?.55:1.)+in_*.7); outgoingLight+=vT*wm*min(uLamp,1.)*.040*(.6+.8*fb.y); if(!gl_FrontFacing) outgoingLight*=.8; }"}),qf=()=>new Ft({glslVersion:za,transparent:!0,depthWrite:!1,blending:ia,blendEquation:sa,blendSrc:Bt,blendDst:Bt,blendSrcAlpha:Pn,blendDstAlpha:Bt,toneMapped:!1,uniforms:{uLamp:Ws,uS:Oe.uS,uK:{value:1}},vertexShader:"in vec4 aL; uniform float uLamp,uS; out vec2 vU; flat out vec3 vC; void main(){ vU=uv*2.-1.; float on=smoothstep(aL.x,aL.x+.035,uLamp)*aL.y; vC=mix(vec3(1.,.44,.12),vec3(1.,.62,.30),aL.z)*on; vec4 c=modelMatrix*instanceMatrix*vec4(0.,-3.,9.,1.); vec4 v=viewMatrix*c; v.xy+=vU*21.*uS*step(.01,on)*aL.w; gl_Position=projectionMatrix*v; }",fragmentShader:"precision highp float; in vec2 vU; flat in vec3 vC; uniform float uK; layout(location=0) out vec4 o; void main(){ float r=length(vU); float g=exp(-r*r*4.2)*.30+exp(-r*r*1.8)*.06; g*=smoothstep(1.,.7,r); o=vec4(vC*g*uK,0.); }"});var Xf={D:[[12.55,20.69],[13.07,20.64],[14.17,20.49],[15.15,20.3],[15.67,20.17],[16.74,19.87],[17.68,19.55],[18.18,19.36],[19.2,18.92],[20.1,18.46],[20.57,18.21],[21.48,17.66],[22.36,17.06],[23.25,16.38],[24.02,15.72],[24.42,15.36],[25.21,14.56],[25.9,13.8],[26.24,13.38],[26.93,12.49],[27.52,11.64],[27.81,11.18],[28.37,10.2],[28.84,9.28],[29.07,8.78],[29.51,7.73],[29.86,6.75],[30.03,6.23],[30.32,5.18],[30.55,4.11],[30.74,2.98],[30.86,1.94],[30.91,1.39],[30.95,.25],[30.93,-.85],[30.91,-1.39],[30.81,-2.44],[30.65,-3.57],[30.55,-4.11],[30.33,-5.13],[30.03,-6.23],[29.86,-6.75],[29.51,-7.73],[29.07,-8.78],[28.84,-9.28],[28.37,-10.2],[27.83,-11.14],[27.24,-12.04],[26.61,-12.92],[26.24,-13.38],[25.58,-14.16],[24.84,-14.95],[24.06,-15.68],[23.25,-16.38],[22.4,-17.03],[21.52,-17.63],[20.61,-18.18],[19.68,-18.68],[18.72,-19.13],[17.74,-19.53],[16.74,-19.87],[16.18,-20.04],[15.15,-20.3],[14.64,-20.4],[13.65,-20.57],[12.55,-20.69],[11.5,-20.74],[-9.43,-20.75],[-9.86,-20.7],[-10.28,-20.56],[-10.65,-20.33],[-10.96,-20.03],[-11.1,-19.86],[-11.3,-19.47],[-11.41,-19.05],[-11.42,-18.61],[-11.35,-18.18],[-11.18,-17.78],[9.73,19.72],[9.85,19.9],[9.99,20.08],[10.14,20.23],[10.31,20.37],[10.5,20.49],[10.7,20.59],[10.91,20.66],[11.12,20.71],[11.34,20.74],[11.56,20.74]],T:[[-15,19.48],[-14.8,19.87],[-14.52,20.2],[-14.17,20.46],[-13.78,20.64],[-13.57,20.7],[-13.14,20.75],[4.79,20.75],[5.01,20.74],[5.23,20.7],[5.45,20.64],[5.65,20.55],[5.85,20.45],[6.03,20.32],[6.2,20.17],[6.35,20],[6.48,19.82],[6.58,19.62],[6.67,19.42],[6.73,19.2],[6.77,18.98],[6.79,18.76],[6.78,18.54],[6.74,18.32],[6.68,18.1],[6.59,17.89],[6.49,17.7],[6.36,17.51],[6.21,17.35],[-23.64,-12.97],[-23.81,-13.12],[-24,-13.26],[-24.2,-13.37],[-24.41,-13.46],[-24.63,-13.52],[-24.85,-13.56],[-25.08,-13.57],[-25.31,-13.55],[-25.53,-13.51],[-25.75,-13.45],[-25.96,-13.36],[-26.16,-13.24],[-26.34,-13.11],[-26.51,-12.96],[-26.66,-12.78],[-26.79,-12.59],[-26.89,-12.39],[-26.98,-12.18],[-27.03,-11.96],[-27.06,-11.73],[-27.07,-11.5],[-27.05,-11.28],[-27,-11.05],[-26.93,-10.84]]};function Jf(i,e,t){let a=e.length,n=new oa(new Float32Array(a*16),16);n.setUsage(ti);let s=[],r=[],c=(o,h,d,b)=>{let m=new Kn(o,h,a);return m.instanceMatrix=n,m.frustumCulled=!1,b&&(m.userData.lod=b),s.push(m),r.push([m,d]),m};{let o=[[t-4.4,1],[t-4,3],[t-2.4,5.6],[t-1.2,6.3],[t+.4,6.4],[t+1.4,5.7],[t+1.7,4.6],[t+2.5,3.9],[t+3.3,3],[t+3.5,1.6],[t+3.5,-1.6],[t+3.3,-3],[t+2.5,-3.9],[t+1,-4.6],[t-2.4,-4.8],[t-4,-3.6],[t-4.6,-2.2]],h=288,d=[],b=[],m=[],u=[],p=0,g=o.map((y,_)=>{let x=o[Math.max(0,_-1)],M=o[Math.min(o.length-1,_+1)],w=M[0]-x[0],v=M[1]-x[1],S=Math.hypot(w,v);return[-v/S,w/S]});o.forEach(([y,_],x)=>{x&&(p+=Math.hypot(y-o[x-1][0],_-o[x-1][1]));let M=x>=8&&x<=11?1:0;for(let w=0;w<=h;w++){let v=w/h*2*Math.PI,S=M*(w%2?-.55:.1),E=Math.cos(v),R=Math.sin(v);if(d.push((y+S)*E,(y+S)*R,_),b.push(-g[x][0]*E,-g[x][0]*R,-g[x][1]),u.push(p,v),x&&w<h){let I=x*(h+1)+w,N=I-h-1;m.push(N,I,N+1,N+1,I,I+1)}}});let f=new yt;f.setAttribute("position",new Ue(d,3)),f.setAttribute("normal",new Ue(b,3)),f.setAttribute("aE",new Ue(u,2)),f.setIndex(m);let l=new Sa(t+3,t+3,4.6,40,1);l.rotateX(Math.PI/2),l.translate(0,0,-2.4),c(f,Mt(new pt({color:"#f2bb70",roughness:.2,metalness:1,side:Dt}),{key:"case",vh:"attribute vec2 aE; varying vec2 vE; varying vec3 vL;",vb:"vE=aE; vL=position;",fh:"varying vec2 vE; varying vec3 vL;",fc:"float li=texture(uPl,vec2(vE.x*.31,vE.y*.05)).z*.6+texture(uPl,vec2(vE.x*1.3+.2,vE.y*.11)).z*.4; diffuseColor.rgb*=.86+.28*li; float rr=length(vL.xy); diffuseColor.rgb*=mix(.42,1.,smoothstep(0.,2.2,abs(rr-float("+(t-4.4).toFixed(1)+"))+max(vL.z-1.,0.)*.35))*mix(.55,1.,smoothstep(.0,.9,abs(vL.z-4.6)+step(rr,float("+(t+.5).toFixed(1)+"))));",fr:"roughnessFactor=clamp(roughnessFactor+(li-.5)*.42,.08,1.);"}),!0,l)}{let o=new Ci(t-3.6,72);o.translate(0,0,1.1),o.setAttribute("aCell",new oa(new Float32Array(e.flat()),2)),c(o,Mt(new pt({color:16777215,roughness:.6,specularIntensity:.3}),{key:"photo",env:1.12,uniforms:{uAt:{value:i}},vh:"attribute vec2 aCell; varying vec2 vU; flat varying vec2 vCe;".replace("flat varying","varying"),vb:"vU=uv; vCe=aCell;",fh:"varying vec2 vU; varying vec2 vCe; uniform sampler2D uAt;",fc:"vec2 q=(vU-.5)*.965+.5; vec2 a=(floor(vCe+.5)+vec2(q.x,1.-q.y))/4.; a.y=1.-a.y; diffuseColor.rgb=textureGrad(uAt,a,dFdx(vU)*.241,dFdy(vU)*.241).rgb; vec2 d=vU*2.-1.; float r=length(d), rs=length(d-vec2(.055,-.05)); diffuseColor.rgb*=mix(1.,.50,smoothstep(.93,1.03,rs))*mix(1.,.72,smoothstep(.80,1.,r));",fn:"normal=normalize(mix(normal,vec3(0.,0.,normal.z<0.?-1.:1.),.62)); // a face keeps its light while the case turns"}),!1)}{let o=new Ci(t-4,72);o.rotateY(Math.PI),o.translate(0,0,-3),c(o,Mt(new pt({color:"#003a48",roughness:.4,clearcoat:1,clearcoatRoughness:.04}),{key:"enamel",vh:"varying vec3 vL;",vb:"vL=position;",fh:"varying vec3 vL;",fc:"float gu=.5+.5*sin(length(vL.xy)*1.9+atan(vL.y,vL.x)*24.); diffuseColor.rgb*=.62+.55*gu*(1.-smoothstep(1.,2.6,fwidth(length(vL.xy)*1.9)));"}),!1);let h=Object.values(Xf).map(u=>new Ya(u.map(([p,g])=>new se(p,g)))),d=new bn(h,{depth:1.6,bevelEnabled:!0,bevelThickness:.5,bevelSize:.35,bevelOffset:-.35,bevelSegments:3,curveSegments:1});d.computeBoundingBox();let b=d.boundingBox,m=82/(b.max.x-b.min.x);d.translate(-(b.max.x+b.min.x)/2,-(b.max.y+b.min.y)/2,0),d.scale(m,m,1),d.rotateY(Math.PI),d.translate(0,0,-3),c(d,Oa("#e8b46c",.2),!1)}{let h=t-4.2,d=(h*h+361)/2/19,b=new As(d,72,14,0,Math.PI*2,0,Math.asin(h/d));b.rotateX(Math.PI/2),b.translate(0,0,1.6+19-d);let m=Mt(new pt({color:0,roughness:.015,metalness:0,ior:1.55,transparent:!0,depthWrite:!1,blending:ia,blendSrc:Bt,blendDst:Bt,blendSrcAlpha:Pn,blendDstAlpha:Bt}),{key:"glass",fo:"{ float lu=dot(outgoingLight,vec3(.3,.6,.1)); outgoingLight*=smoothstep(.012,.30,lu)*1.05; }"}),u=c(b,m,!1);u.renderOrder=4}{let o=qi(5,1.5,0,t+9.2,0);c(o,Oa("#e2ac66",.2,"r"),!0)}return{all:s,parts:r}}var fl={things:{umbrella:{x:88,y:65.5,z:150,q:[-.21224,-.11303,.37592,.89491]},acorn:{x:186,y:26.86,z:262,q:[-.01425,-.03656,.58575,.80954]},bobber:{x:388.5,y:30.29,z:238,q:[.09604,-.04477,-.40995,.90593]},house:{x:603,y:60.3,z:118,q:[0,-.20791,0,.97815]},taxes:{x:360,y:75.5,z:44,q:[-.22918,.003,.01274,.9733]},will:{x:264,y:37,z:84,q:[-.35015,-.00611,-.01635,.93653]},bootie:{x:514,y:52,z:226,q:[0,-.27564,0,.96126]}},arms:[{x:134,z:226,y:[7,7],a:-3,b:1},{x:14,z:280,y:[3,3],a:-5,b:1},{x:160,z:206,y:[3,3],a:2,b:-1},{x:384,z:184,y:[3,3],a:-3,b:-1},{x:248,z:262,y:[3,3],a:-8,b:1},{x:468,z:290,y:[3,3],a:9,b:1}]};var i_=new ht,oi=(i,e,t)=>new O(i,e,t),Ht=oi(),zn=oi(),xc=new Wt,Nx=new Wt,qs=oi(0,1,0),Fx=oi(1,0,0),nn=(i,e=document)=>[...e.querySelectorAll(i)];var Lt=(i,e,t,a,n,s={})=>({load:i,s:e,m:t,r:a,cord:n,...s});async function Ji(i){if(i.kids)for(let e of i.kids)await Ji(e);else i.load&&!i.own&&(await ri(i.load),i.off=(si[i.load].top||0)*i.s)}var Zf={value:Array.from({length:8},()=>new at(0,0,1,0))},Qf={value:Array.from({length:6},()=>new at)},$f={value:Array.from({length:6},()=>new at(0,.5,0,3))},Kf,ul=i=>Kf=Kf||(async()=>{let e=new yt,t=[],a=[],n=[],s=[],r=1700,c=330,o=38,h=11,d=[];for(let x=0;x<=13;x++){let M=x/13*Math.PI/2;d.push([c-h+Math.sin(M)*h,-h+Math.cos(M)*h,Math.sin(M),Math.cos(M)])}for(let x=0;x<=13;x++){let M=x/13*Math.PI/2;d.push([c-h+Math.cos(M)*h,-o+h-Math.sin(M)*h,Math.cos(M),-Math.sin(M)])}let b=[[0,0,0,1],...d,[c-h,-o,0,-1],[0,-o,0,-1]],m=0,u=b.map((x,M)=>m+=M?Math.hypot(x[0]-b[M-1][0],x[1]-b[M-1][1]):0);for(let x of[-r,r])b.forEach((M,w)=>{t.push(x,M[1],M[0]),a.push(0,M[3],M[2]),n.push((x+850)/1700,w>d.length?1-(M[0]+4)/375:1-Math.min(u[w],373)/375)});let p=b.length;for(let x=0;x<p-1;x++)x!==d.length&&s.push(x,x+1,p+x,p+x,x+1,p+x+1);e.setAttribute("position",new Ue(t,3)),e.setAttribute("normal",new Ue(a,3)),e.setAttribute("uv",new Ue(n,2)),e.setIndex(s);let[g,f,l]=i.c_table?await Promise.all([xn(i.c_table,!0,!0),xn(i.n_table,!1,!0),xn(i.o_table,!1,!0)]):[null,null,null];for(let x of[g,f,l])x&&(x.wrapS=Ai);let y=Mt(new pt({color:g?16777215:"#b98d58",map:g,normalMap:f,roughnessMap:l,roughness:g?1:.55,metalness:0}),{key:"table",uniforms:{uCt:Zf,uAt:Qf,uAk:$f},vh:"varying vec3 vBd;",vb:"vBd=position;",fh:`varying vec3 vBd; uniform vec4 uCt[8],uAt[6],uAk[6];
float rest(vec2 q){ float oc=1.; for(int i=0;i<8;i++){ if(uCt[i].w<.004) continue; vec2 d=(q-uCt[i].xy)/uCt[i].z; float e=dot(d,d); oc*=1.-uCt[i].w*(.62*exp(-e*1.7)+.38*exp(-e*7.)); }
  for(int i=0;i<6;i++){ if(uAk[i].z<.004) continue; vec2 a=uAt[i].xy,b=uAt[i].zw,ab=b-a; float L=length(ab); vec2 t=ab/L; float u=dot(q-a,t)/L,s=uAk[i].y; float cu=clamp(u,-.02,1.02); float k=cu<s?1.-cu/s:(cu-s)/(1.-s); float o=uAk[i].x*(1.-min(k*k,1.)); float d=length(vec2(dot(q-a,vec2(-t.y,t.x))-o,(u-cu)*L))/uAk[i].w; oc*=1.-uAk[i].z*(.60*exp(-d*d*.42)+.24*exp(-d*d*.045)); }
  return oc; }`,fo:"if(vBd.y>-6.&&abs(vWP.y-uFlr)<40.) outgoingLight*=rest(vBd.xz);"}),_=new Ka(2*r,o,150);return _.translate(0,-o/2,75),{g:e,m:y,sg:_}})(),vc=class extends ra{constructor(e,t){super(e,t,{cords:30,arms:10,cordR:.62}),this.lv=1}async init(){let e=this.w,t=this.spec={arm:330,cord:30,h:30,yaw:-.12,kids:[{arm:236,cord:66,h:24,yaw:.3,kids:[Lt("umbrella",.86,2.1,78,30,{yaw:-.3}),{arm:196,cord:96,h:20,yaw:-.36,kids:[Lt("acorn",1,.9,44,60),Lt("taxes",.86,1.2,66,72,{yaw:-.16})]}]},{arm:250,cord:44,h:24,yaw:-.26,kids:[{arm:210,cord:84,h:20,yaw:.3,kids:[Lt("will",.84,1,60,20,{yaw:.2}),{arm:150,cord:62,h:16,yaw:-.42,kids:[Lt("bobber",.84,.7,34,46),Lt("bootie",.98,.95,46,34,{yaw:-.35})]}]},Lt("house",1.04,1.7,66,74,{yaw:-.46})]}]};await Ji(t),this.rx=302;let{root:a}=e.hang(t,this.rx,-178,176);this.root=a,a.fixed=!0,e.minZ=40,e.soft=.72,e.vm=760,e.lev=4.2,e.damp=2.1,e.x0=-96,this.handle=await Wi("handle",1),this.handle.scale.setScalar(.98),this.add(this.handle),this.hp={x:this.rx,y:-100,v:0,ox:0,oy:0,vx:0,vy:0,tilt:0},await this.loads(),await this.table(),this.grip={p:{x:0,y:0,z:176,r:62,m:1,fx:0,fy:0},grip:!0,pr:74},e.arms.forEach((n,s)=>{let r=fl.arms[s],c=r.a*Math.PI/180,o=Math.cos(c),h=-Math.sin(c),d=n.len*n.s,b=n.len;n.rest={A:[r.x,r.y[0],r.z],B:[r.x+o*b,r.y[1],r.z+h*b],P:[r.x+o*d-h*n.h*r.b,St(r.y[0],r.y[1],n.s)+.5,r.z+h*d+o*n.h*r.b]};for(let m of[n.A,n.B,n.P])m.w0=m.w});for(let n of e.loads){let s=n.rest=fl.things[n.name];n.q0=new Wt(...s.q),n.q1=new Wt().setFromAxisAngle(qs,n.yaw0),n.restQ=n.q0.clone(),n.hy=-si[n.name].b[0][1]*n.spec.s,n.fr=n.hy,n.p.w0=n.p.w,n.ox=n.oz=0}this.first=!0,this.rise=0,this.go=this.c.DEV}async table(){let e=await ul(this.c.A);this.tab=new lt(e.g,e.m),this.tab.userData.lod=e.sg,this.tab.frustumCulled=!1,this.add(this.tab)}layout(){super.layout(),this.ty=-(this.H-100),this.tab&&(this.tab.position.set(0,this.ty,0),this.w.floor={y:this.ty,mu:.5},Oe.uFlr.value=this.ty*this.c.s-this.top);let e=this.note=this.note||this.c.$("#hero .note");if(this.nb=e.offsetTop+e.offsetHeight,!this.root)return;this.yHi=-92;let t=this.w.arms[0].rest.P;if(this.cords.fl.value=this.ty,this.yLo=this.ty+t[1]+102,this.ySt=this.yLo+128,this.x0=t[0],this.first)this.first=!1,this.settle();else{for(let a of this.w.arms)a.lie>=1&&this.lay(a);this.w.wake()}}settle(){let e=this.w,t=()=>{for(let s of e.arms)this.lay(s);for(let s of e.loads)s.on=!0,s.t=0,s.lie=1,s.p.w=0,s.p.kin=!0,s.ox=s.oz=0,s.yaw=s.yaw0,s.yawV=0,this.sit(s,0);this.lift(0),this.hp.y=this.gy,this.hp.x=this.gx,this.hp.v=0,this.root.x=this.gx,this.root.y=this.gy-74,e.wake()},a=this.go,n=this.p;this.p=0,this.rise=0,t(),e.sub=(s,r)=>this.grab(s,r),this.cal=!0;for(let s of[...e.arms,...e.loads])s.mx=0;this.rise=1;for(let s=0;s<170;s++)this.update(1/60);this.cal=!1;for(let s of e.loads)s.ex=Math.max(0,s.mx*1.04+5-s.spec.cord),s.cord.len=s.spec.cord+s.ex+s.off;for(let s of e.arms)s.ex=s.depth?Math.max(0,s.mx*1.04+5-s.spec.cord):0,s.cord.len=s.spec.cord+s.ex;this.rise=0,this.riseT=0,this.go=a,t(),this.p=n}loose(e){e.lie=e.home=0;for(let t of[e.A,e.B,e.P])t.w=t.w0,t.kin=!1}lay(e){e.lie=1,e.home=0;let t=e.rest;for(let a of["A","B","P"]){let n=e[a],s=t[a];n.w=0,n.kin=!0,n.x=n.px=s[0],n.y=n.py=this.ty+s[1],n.z=n.pz=s[2],n.vx=n.vy=n.vz=0}}at(e,t,a){let n=e.rest;return a.x=n.x+e.ox,a.y=this.ty+St(n.y,e.hy,t),a.z=n.z+e.oz,a}sit(e,t){let a=e.p;this.at(e,t,a),a.px=a.x,a.py=a.y,a.pz=a.z,a.vx=a.vy=a.vz=0}gap(e,t,a){this.at(e,t,zn),xc.slerpQuaternions(e.q0,e.q1,t),Ht.set(0,e.off,0).applyQuaternion(xc).add(zn);let n=e.from;return Math.hypot(n.x-Ht.x,n.y-Ht.y,n.z-Ht.z)-a}need(e){let t=e.cord.len-e.off;if(this.gap(e,0,t)<=0)return 0;let a=0,n=2;for(let s=1;s<=8;s++)if(this.gap(e,s/8,t)<=0){n=s/8,a=(s-1)/8;break}if(n>1)return 2;for(let s=0;s<7;s++){let r=(a+n)/2;this.gap(e,r,t)<=0?n=r:a=r}return n}lift(e){let t=Le(e/.84),a=t*t*(3-2*t)*.35+t*.65,n=St(this.yLo,this.ySt,this.rise);this.gy=St(n,this.yHi,a),this.gx=St(this.x0,this.rx,Tt(0,.5,t)),this.k=a}pick(e,t){let a=this.proj(this.hp.x,this.hp.y,176);return Math.abs(a.x-e)<96*a.k&&Math.abs(a.y-t)<34*a.k?this.grip:super.pick(e,t)}take(e,t){if(!e.grip)return e.on&&this.free(e),super.take(e,t);let a=this.unproj(t.x,t.y,176);this.hold={x:a.x-this.hp.ox,y:a.y-this.hp.oy,tx:this.hp.ox,ty:this.hp.oy},this.w.wake()}drag(e,t,a){if(!e.grip)return super.drag(e,t,a);let n=this.unproj(t.x,t.y,176),s=Math.max(0,this.yHi+60-this.gy);this.hold.tx=Le(n.x-this.hold.x,-300,190),this.hold.ty=Le(n.y-this.hold.y,-120,s),this.w.wake()}release(e){if(!e.grip)return super.release(e);this.hold=null,this.w.wake()}free(e){e.on=!1,e.p.w=e.p.w0,e.p.kin=!1,e.up.x=e.up.z=0,e.up.y=1,e.yaw=e.yaw0,e.yawV=0}update(e){let t=this.w,a=this.hp,n=this.ty;this.rise<1&&this.go&&(this.riseT=(this.riseT||0)+e,this.rise=Tt(0,1.5,this.riseT),t.wake()),this.lift(this.p);let s=this.hold?this.hold.tx:0,r=this.hold?this.hold.ty:0,c=this.hold?260:46,o=this.hold?26:8.5;a.vx+=((s-a.ox)*c-a.vx*o)*e,a.vy+=((r-a.oy)*c-a.vy*o)*e,a.ox+=a.vx*e,a.oy+=a.vy*e;let h=this.gy+a.oy,d=this.gx+a.ox;{let p=h-a.y,g=this.hold?5200:1500,f=this.hold?2100:900,l=this.hold?1500:640,y=Math.abs(p),_=Math.sign(p)*Math.min(l,y*9,Math.sqrt(2*(p>0?f:g)*y)*.9);a.v+=Le(_-a.v,-f*e,g*e)}let b=Math.abs(a.v)>.6||Math.abs(h-a.y)>.05||Math.abs(d-a.x)>.02||Math.abs(a.vx)+Math.abs(a.vy)>1;a.y+=a.v*e;let m=(d-a.x)/Math.max(e,.004);if(a.x=d,a.tilt+=(Le(-m*6e-4,-.3,.3)-a.tilt)*(1-Math.exp(-e*9)),b&&t.wake(),this.r0={x:this.root.x,y:this.root.y},this.r1={x:a.x,y:a.y-74},t.fv.x=Le(m,-600,600),t.fv.y=a.v,t.asleep)return this.root.x=a.x,this.root.y=a.y-74,b;for(let p of t.loads)p.on||(p.lie*=Math.exp(-e*9));let u=t.step(e);for(let p of t.loads)p.on&&(p.restQ.slerpQuaternions(p.q0,p.q1,p.t),p.lie=1);return u||b}grab(e,t){let a=this.w,n=this.ty,s=this.root,r=this.r0,c=1-Tt(.03,.62,(s.y+74-this.ySt)/(this.yHi-this.ySt));s.x=St(r.x,this.r1.x,t),s.y=St(r.y,this.r1.y,t);for(let o of a.arms){let h=o.rest,d=o.cord.a,b=Math.hypot(d.x-h.P[0],d.y-n-h.P[1],d.z-h.P[2]);if(o.ex&&(o.cord.len=o.spec.cord+o.ex*c),this.cal&&(o.mx=Math.max(o.mx,b)),o.lie>=1)b>o.cord.len&&!(this.cal&&o.depth)&&this.loose(o);else if(b<o.cord.len-2){let m=1-Math.exp(-e*7),u=0;for(let p of["A","B","P"]){let g=o[p],f=h[p],l=f[0]-g.x,y=n+f[1]-g.y,_=f[2]-g.z;g.x+=l*m,g.y+=y*m,g.z+=_*m,g.vx*=1-m,g.vy*=1-m,g.vz*=1-m,u=Math.max(u,Math.abs(l)+Math.abs(y)+Math.abs(_))}if(u<46&&!o.home){o.home=1;for(let p of[o.A,o.B,o.P])p.w=0,p.kin=!0}if(o.home){let p=o.A,g=o.B,f=g.x-p.x,l=g.y-p.y,y=g.z-p.z,_=.5*(1-o.len/Math.hypot(f,l,y));p.x+=f*_,p.y+=l*_,p.z+=y*_,g.x-=f*_,g.y-=l*_,g.z-=y*_,a.still=0}u<2&&this.lay(o)}else o.home&&this.loose(o)}for(let o of a.loads)if(o.ex&&(o.cord.len=o.spec.cord+o.off+o.ex*c),o.on){if(this.cal){o.mx=Math.max(o.mx,this.gap(o,0,0));continue}let h=this.need(o);if(h>1){o.restQ.slerpQuaternions(o.q0,o.q1,o.t),this.sit(o,o.t),this.free(o);continue}o.t+=(h-o.t)*(h>o.t?1:1-Math.exp(-e*5));let d=Math.exp(-e*3);o.ox*=d,o.oz*=d,this.sit(o,o.t),(h<o.t-.002||Math.abs(o.ox)>.2)&&(a.still=0)}else!o.goal&&o.p.y<n+o.hy+4&&(o.q1.setFromAxisAngle(qs,o.yaw),this.need(o)<1)&&(o.on=!0,o.t=1,o.ox=o.p.x-o.rest.x,o.oz=o.p.z-o.rest.z,o.p.w=0,o.p.kin=!0)}gust(e){if(this.k<.3){this.w.wind.on=0;return}super.gust(e*.45)}extra(){let e=this.hp,t=this.handle;t.position.set(e.x,e.y,176),t.rotation.set(.12,-.16,e.tilt);for(let a of[-1,1])Ht.set(a*77.4,-18.6,0).multiplyScalar(.98).applyQuaternion(t.quaternion),this.cords.add(e.x+Ht.x,e.y+Ht.y,176+Ht.z,this.root.x,this.root.y,176,0,1.35,Ua[1])}shade(){let e=Math.max(0,this.top-this.c.v+this.nb-this.proj(0,this.ty-1,327).y);e!==this.nc&&(this.nc=e,this.note.style.clipPath=e?`inset(-1rem -1rem ${e.toFixed(1)}px)`:"")}after(){this.shade(),this.w.loads.forEach((e,t)=>{let a=e.p.y-this.ty-St(e.rest.y,e.hy,e.on?e.t:1),n=Dx[e.name];Zf.value[t].set(e.p.x+n[1],e.p.z+n[2],n[0]*(1+Le(a/90)*.8),n[3]*(1-Tt(0,90,a)))}),this.w.arms.forEach((e,t)=>{let a=Math.max(e.A.y,e.B.y,e.P.y)-this.ty-7,n=(e.B.x-e.A.x)/e.len,s=(e.B.z-e.A.z)/e.len,r=(e.P.x-e.A.x)*-s+(e.P.z-e.A.z)*n;Qf.value[t].set(e.A.x,e.A.z,e.B.x,e.B.z),$f.value[t].set(r,e.s,1-Tt(0,26,a),2.7)})}},Dx={umbrella:[62,24,14,.4],house:[84,0,6,.8],taxes:[74,0,34,.62],will:[64,0,28,.62],acorn:[44,4,5,.84],bobber:[38,0,5,.84],bootie:[54,6,6,.8]};async function Lx(i,e,t){let a=r=>r.kids?r.TW:r.m,n=(r,c)=>{r.kids?(r.kids.forEach(o=>n(o,c)),r.TW=a(r.kids[0])+a(r.kids[1])+.42):r.m*=c},s=async(r,c)=>{if(r.load){await ri(r.load);let f=si[r.load].top*r.s;return{m:1,r:60,...r,off:f,cord:r.y-f-c}}let o=r.h||30,h=await s(r.l,r.y+o),d=await s(r.r,r.y+o),b=r.r.x-r.l.x,m=(r.x-r.l.x)/b,u=a(h),p=a(d),g=u*m/(1-m);return g>p?n(d,g/p):n(h,p*(1-m)/m/u),{arm:b,s:m,h:o,cord:r.y-c,yaw:r.yaw||0,kY:r.kY||2.1,kids:[h,d],TW:a(h)+a(d)+.42}};return s(i,t)}var yc=class extends ra{constructor(e,t){super(e,t,{cords:24,arms:8,cordR:.74}),this.gk=2.2}async init(){let e=await Lx({x:104,y:250,yaw:-.1,r:{x:392,load:"plate",s:2,y:480,yaw:-.14},l:{x:34,y:780,h:34,yaw:.1,l:{x:-366,load:"acorn",s:3,y:1050,r:100},r:{x:124,y:1190,yaw:-.12,r:{x:392,load:"taxes",s:2.05,y:1530,yaw:-.22,r:130},l:{x:-6,y:1740,h:34,yaw:.12,l:{x:-374,load:"bobber",s:3.1,y:2010,r:100},r:{x:110,y:2170,h:40,yaw:-.08,r:{x:392,load:"will",s:2.25,y:2480,yaw:-.2,r:130},l:{x:-352,load:"badge",s:2,y:2900,yaw:.24,r:110}}}}}},104,-68);this.w.hang(e,104,68,150),this.w.minZ=60,await this.loads();let t=this.objs.get(this.w.loads.find(n=>n.name==="plate")),a=Mt(new pt({color:"#0b3b47",roughness:.78}),{key:"std"});for(let n of[-1,1]){let s=new Za(2.15,.95,10,26);s.applyQuaternion(xc.setFromUnitVectors(oi(0,0,1),oi(n*.845,.535,0).normalize())),s.translate(n*56,30.8,0);let r=new lt(s,a);t.add(r),this.c.st.cast(r)}this.w.loads.forEach((n,s)=>{n.y00=n.yaw0,n.sd=s%2?1:-1,n.vp={x:0,y:0,z:0},n.sw=0,n.sv=0})}update(e){let t=this.w,a=!1,n=!1;this.still=Math.abs(this.c.sc.v)<40?(this.still||0)+e:0;for(let s of t.loads){let r=this.proj(s.from.x,s.p.y,s.p.z),c=r.y/this.c.H;c>1.12?s.free=!1:c<.97&&this.still>.2&&(s.free=!0);let o=s.goal||s.free?1:Tt(0,1,Le((1.08-c)/.52));s.e===void 0&&(s.e=o,s.sw=(1-o)*1.02),Math.abs(o-s.e)>6e-4&&(s.e=o,a=!0),s.yaw0=s.y00+s.sd*(1-s.e)*(s.name==="badge"?1.15:2.6);let h=(1-s.e)*1.02,d=e/4;if(Math.abs(h-s.sw)>5e-4||Math.abs(s.sv)>.002){for(let b=0;b<4;b++)s.sv+=((h-s.sw)*62-s.sv*5.2)*d,s.sw+=s.sv*d;n=!0}else s.sw=h,s.sv=0}return a&&t.wake(),this.step(e)||n}place(e,t){super.place(e,t);let a=e.from,n=e.sw,s=e.vp;if(Math.abs(n)<1e-4){s.x=e.p.x,s.y=e.p.y,s.z=e.p.z;return}let r=Math.cos(n),c=Math.sin(n),o=e.p.y-a.y,h=e.p.z-a.z;s.y=a.y+o*r+h*c,s.z=Math.max(70,a.z+h*r-o*c),s.x=e.p.x*(1-.92*(s.z-e.p.z)/(this.c.D/this.c.s-e.p.z)),t.position.set(s.x,s.y,s.z),t.quaternion.premultiply(xc.setFromAxisAngle(Fx,-n))}},Mc=class extends ra{constructor(e,t){super(e,t,{cords:24,arms:0,cordCol:da("#7a2a00"),cordR:1.1})}async init(){let e=nn("#tagList li").map(p=>p.textContent),t=this.w,a=e.length,n=172,s=118;this.tags=[];let r=cl(516,354,4,5,(p,g,f,l)=>{if(g>=a){g===a&&(p.fillStyle="#FF6B1A",p.fillRect(0,0,f,l),p.fillStyle="#fff",p.font="300 92px Ivy",p.textAlign="center",p.fillText("Included",f/2,l*.68));return}p.fillStyle="#FBF8F1",p.fillRect(0,0,f,l),p.fillStyle="#00303C",p.textAlign="center";let y=e[g].split(" "),_=[e[g]];if(e[g].length>13){let w=99;for(let v=1;v<y.length;v++){let S=[y.slice(0,v).join(" "),y.slice(v).join(" ")],E=Math.abs(S[0].length-S[1].length);E<w&&(w=E,_=S)}}let x=62;p.font=`300 ${x}px Ivy`;let M=Math.max(..._.map(w=>p.measureText(w).width));M>f-70&&(x*=(f-70)/M),p.font=`300 ${x}px Ivy`,_.forEach((w,v)=>p.fillText(w,f/2,l*(_.length>1?.52:.6)+v*x*1)),p.fillStyle="#d24c05",p.font="600 33px Proxima",p.fillText("Included",f/2,l*.9)}),c=rl(n,s,{r:7,clip:20,holes:[[0,s/2-15,5.4]],d:2.4});hl(c,"aCell",e.flatMap((p,g)=>[g%4,g/4|0]),2),hl(c,"aTint",e.flatMap(()=>[1,1,1]),3);let o=ol({map:r,atlas:new se(4,5),key:"tag",backMap:"if(vSd<-.4){ vec2 a2=(vec2(0.,4.)+vec2(vUv0.x,1.-vUv0.y))/uAn; a2.y=1.-a2.y; diffuseColor.rgb=texture(uAt,a2).rgb; }"});this.im=this.add(ya(c,o,a)),this.ey=this.add(ya(qi(8.2,1.9,0,s/2-15,0),Oa("#e3b061",.26),a));let h=this.wx=566,d=this.wr=147,b=this.wy=-572,m=92;this.LL=4*h+2*Math.PI*d,this.sp=this.LL/a,this.uo=0,this.uv=0,this.u=this.u0=0,this.whs=[];for(let p of[-1,1]){let g=await Wi("wheel",0);g.scale.setScalar(1.3),g.position.set(p*h,b,m),this.add(g),this.whs.push(g),this.pin(p*h,b,m-6)}{let f=[],l=[],y=[],_=[],x={},M={};for(let v=0;v<=420;v++){let S=v/420*this.LL;this.path(S,x),this.path(S+.5,M);let E=M.x-x.x,R=M.y-x.y,I=Math.hypot(E,R)||1,N=-R/I,C=E/I;for(let L=0;L<=8;L++){let F=L/8*2*Math.PI,U=Math.cos(F),D=Math.sin(F);if(f.push(x.x+N*U*2.3,x.y+C*U*2.3,m+D*2.3),l.push(N*U,C*U,D),y.push(S,F),v&&L<8){let H=v*9+L,G=H-8-1;_.push(G,G+1,H,H,G+1,H+1)}}}let w=new yt;w.setAttribute("position",new Ue(f,3)),w.setAttribute("normal",new Ue(l,3)),w.setAttribute("aS",new Ue(y,2)),w.setIndex(_),this.ro={value:0},this.rope=this.add(new lt(w,Mt(new pt({color:"#f3eee4",roughness:.8}),{key:"rope",uniforms:{uRo:this.ro},vh:"attribute vec2 aS; varying vec2 vS;",vb:"vS=aS;",fh:"varying vec2 vS; uniform float uRo;",fc:"float ph=(vS.x-uRo)*.62; diffuseColor.rgb*=.80+.26*sin(ph+vS.y*2.)*(1.-smoothstep(.9,2.4,fwidth(ph)));"}))),this.rope.frustumCulled=!1}let u={};for(let p=0;p<a;p++){this.path(p*this.sp,u);let g={load:0,own:1,m:.42,r:0,cord:[30,44,26,38][p%4],off:s/2-14,kYaw:1.2,cYaw:.42,drag:.55,thick:1.15},{root:f}=t.hang(g,u.x,u.y-3,106+46*Tt(230,430,Math.abs(u.x))),l=t.loads.at(-1);l.pr=78,l.i=p,l.root=f,l.r0=[f.x,f.y,f.z],l.r1=[f.x,f.y,f.z],this.tags.push(l)}t.vm=4600,t.damp=3.3,t.sub=(p,g)=>{for(let f of this.tags){let l=f.r0,y=f.r1,_=f.root;_.x=l[0]+(y[0]-l[0])*g,_.y=l[1]+(y[1]-l[1])*g,_.z=l[2]+(y[2]-l[2])*g}};{let p=new Za(4.4,1.15,10,26);this.hk=this.add(ya(p,Oa("#e3b061",.26),a))}this.o=new Ot}path(e,t){let a=this.wx,n=this.wr,s=this.LL,r=Math.PI*n;e=(e%s+s)%s;let c=o=>44*o*(1-o);if(t.arc=0,e<2*a)t.x=-a+e,t.y=this.wy+n-c(e/2/a),t.d=1;else if((e-=2*a)<r){let o=Math.PI/2-e/n;t.x=a+Math.cos(o)*n,t.y=this.wy+Math.sin(o)*n,t.d=Math.sin(o)>0?1:-1,t.arc=Math.cos(o)}else if((e-=r)<2*a)t.x=a-e,t.y=this.wy-n-c(e/2/a),t.d=-1;else{e-=2*a;let o=-Math.PI/2-e/n;t.x=-a+Math.cos(o)*n,t.y=this.wy+Math.sin(o)*n,t.d=Math.sin(o)>0?1:-1,t.arc=-Math.cos(o)}return t.arc=Math.sqrt(Math.max(0,t.arc)),t}update(e){let t=this.c,a=(t.v+t.H-this.top)/t.s*.52;this.gr||(this.uo+=this.uv*e,this.uv*=Math.exp(-e*1.9),Math.abs(this.uv)<2&&(this.uv=0));let n=a+this.uo,s=n-this.u;this.u0===0&&!this.on?(this.u=n,this.on=1):this.u+=Le(s*(1-Math.exp(-e*13)),-1500*e,1500*e),Math.abs(n-this.u)<.05&&(this.u=n);let r=Math.abs(this.u-this.ul)>.002||this.uv!==0;if(this.ul=this.u,r||!this.w.asleep){let c={};for(let o of this.tags){let h=o.root;o.r0[0]=o.r1[0],o.r0[1]=o.r1[1],o.r0[2]=o.r1[2],this.path(this.u+o.i*this.sp,c),o.r1[0]=c.x,o.r1[1]=c.y-3,o.r1[2]=106+46*Tt(230,430,Math.abs(c.x)),o.dir=c.d}r&&this.w.wake();for(let o of this.tags)if(o.up.y<.62){let h=Math.exp(-e*26*(.62-o.up.y));o.p.vx*=h,o.p.vy*=h,o.p.vz*=h}}return this.w.step(e)||r}layout(){super.layout(),this.on=0}pick(e,t){let a=super.pick(e,t);if(a)return a;for(let n of[-1,1]){let s=this.proj(n*this.wx,this.wy,100);if(Math.hypot(s.x-e,s.y-t)<168*s.k)return this.wl={wheel:n,p:{x:n*this.wx,y:this.wy,z:100}}}return null}take(e,t){let a=this.unproj(t.x,t.y,100);this.gr={L:e,x:a.x,y:a.y,t:performance.now(),d:e.dir||1},this.uv=0,this.w.wake()}drag(e,t){let a=this.gr,n=this.unproj(t.x,t.y,100),s=performance.now(),r=Math.max(6,s-a.t)/1e3,c;if(e.wheel){let o=e.wheel*this.wx,h=Math.atan2(n.y-this.wy,n.x-o),b=Math.atan2(a.y-this.wy,a.x-o)-h;b>Math.PI&&(b-=2*Math.PI),b<-Math.PI&&(b+=2*Math.PI),c=b*this.wr}else{let o={};this.path(this.u+e.i*this.sp,o),c=Math.abs(o.arc)>.5?(a.y-n.y)*(o.x>0?1:-1):(n.x-a.x)*o.d}this.uo+=c,this.uv+=(Le(c/r,-1300,1300)-this.uv)*.4,a.x=n.x,a.y=n.y,a.t=s,this.w.wake(),this.c.kick()}release(){this.gr&&performance.now()-this.gr.t>90&&(this.uv=0),this.gr=null,this.c.kick()}gust(e){this.w.wind.on=0}pose(){let e=this.o;e.rotation.set(0,0,0);for(let t of this.tags)this.place(t,e),e.updateMatrix(),this.im.setMatrixAt(t.i,e.matrix),this.ey.setMatrixAt(t.i,e.matrix),e.position.set(t.root.x,t.root.y+1.5,t.root.z-6),e.rotation.set(0,Math.PI/2,0),e.updateMatrix(),this.hk.setMatrixAt(t.i,e.matrix);this.im.instanceMatrix.needsUpdate=this.ey.instanceMatrix.needsUpdate=this.hk.instanceMatrix.needsUpdate=!0,this.ro.value=this.u,this.whs.forEach((t,a)=>{t.rotation.z=-this.u/this.wr+a*.5})}hover(e,t){let a=super.pick(e,t);a&&a!==this.last&&(a.yaw0=a.yaw0?0:Math.PI,a.yawV+=a.yaw0?3:-3,this.w.wake()),this.last=a}},Xi=i=>(.5*1.07**i+.05*(1.07**i-1)/Math.log(1.07))*(1+(8.65/8.6924-1)*i/30),Yf=i=>(.5*1.06**i+.05*(1.06**i-1)/Math.log(1.06))*(1+(7/6.9421-1)*i/30),zx=i=>i>=1?"$"+i.toFixed(2)+"M":"$"+Math.round(i*1e3)+"K",_c=class extends ra{constructor(e,t){super(e,t,{cords:40,arms:0,cordCol:Ua[2],cordR:1})}async init(){let e=this.w,t=this.n=31,a=this.R=12.5;this.tu=[],this.yr=-92,this.mix={value:0};let n=()=>{let g=[],f=[],l=[],y=[],x=[[.8,0,-1,0,-.9],[.8,0,-1,0,0],[.83,0,-.7,.7,0],[.9,0,0,1,.06],[.97,0,.7,.7,0],[1,0,1,0,-.09],[1,1,1,0,.09],[.97,1,.7,-.7,0],[.9,1,0,-1,-.06],[.83,1,-.7,-.7,0],[.8,1,-1,0,.1],[.8,1,-1,0,.9]];x.forEach(([w,v,S,E,R])=>{for(let I=0;I<=56;I++){let N=I/56*Math.PI*2,C=Math.cos(N),L=Math.sin(N);g.push(w*C,-v,w*L),f.push(S*C,E,S*L),y.push(R)}});for(let w=0;w<x.length-1;w++)for(let v=0;v<56;v++){let S=w*57+v,E=S+56+1;l.push(S,S+1,E,E,S+1,E+1)}let M=new yt;return M.setAttribute("position",new Ue(g,3)),M.setAttribute("normal",new Ue(f,3)),M.setAttribute("aE",new Ue(y,1)),M.setIndex(l),M},s="attribute float aE; varying vec3 vL; varying float vIn; varying float vSy;",r="vL=position; vIn=length(position.xz); vSy=length(instanceMatrix[1].xyz); { float sy=length(instanceMatrix[1].xyz); transformed.y+=sign(aE)*min(abs(aE)*12.5,sy*.47)/max(sy,.001); }",c="float an=atan(vL.z,vL.x)/6.2832; float bs=texture(uPl,vec2(an*3.,vL.y*.35)).z*.6+texture(uPl,vec2(an*11.+.3,vL.y*.12)).z*.4; diffuseColor.rgb*=.90+.20*bs; if(vIn<.815) diffuseColor.rgb*=.14; float dT=-vL.y*vSy, dB=vSy-dT, gr=0.; if(vSy>34.){ gr=max(max(smoothstep(.75,.3,abs(dT-9.)),smoothstep(.75,.3,abs(dT-12.5))),max(smoothstep(.75,.3,abs(dB-9.)),smoothstep(.75,.3,abs(dB-12.5)))); } diffuseColor.rgb*=1.-.62*gr*(1.-uMx);",o=g=>Mt(new pt({color:"#f3bd74",roughness:.27,metalness:1,clearcoat:.001,clearcoatRoughness:.08,side:Dt}),{key:"tube",uniforms:{uMx:g},vh:s,vb:r,fh:"varying vec3 vL; varying float vIn; varying float vSy; uniform float uMx;",fc:c+"diffuseColor.rgb=mix(diffuseColor.rgb,vec3(1.,.147,.0103)*(vIn<.815?.2:1.),uMx);",fr:"roughnessFactor=mix(roughnessFactor+(bs-.5)*.30,.26,uMx);",fm:"metalnessFactor=1.-uMx;"}),h=o({value:0}),d=o(this.mix);d.clearcoat=.6;let b=Ln({vh:"attribute float aE;",vb:"{ float sy=length(instanceMatrix[1].xyz); transformed.y+=sign(aE)*min(abs(aE)*12.5,sy*.47)/max(sy,.001); }"});this.t1=ya(n(),h,t),this.t2=ya(n(),d,t);for(let g of[this.t1,this.t2])g.userData.depthMat=b.depthMat,g.userData.maskMat=b.maskMat,this.add(g);this.pc=[];let m=new Sa(5,5,3400,28);m.rotateZ(Math.PI/2),this.rail=this.add(new lt(m,Oa("#e6b26b",.24,"r"))),this.rail.frustumCulled=!1,this.rail.position.set(0,this.yr,96);for(let g=0;g<t;g++){let f=St(-664,664,g/(t-1)),l={load:0,own:1,m:1,r:0,cord:16,off:16,cYaw:1};e.hang(l,f,this.yr-4,96);let y=e.loads.at(-1);y.i=g,y.x0=f,y.pr=24,this.tu.push(y);let _={x:f,y:0,px:0,py:0,vx:0,vy:0},x={x:f,y:0,px:0,py:0,vx:0,vy:0};this.pc.push({i:g,a:_,b:x,len:0,s:0,k:0})}this.o=new Ot,this.ui={l:this.c.$("#yr"),n:this.c.$("#yrN"),v:this.c.$("#yrV"),g:this.c.$("#gap"),bt:nn("#fee .sw button")},this.ui.bt.forEach((g,f)=>g.addEventListener("click",()=>this.c.sc.to(this.rtop+this.len*(f?.97:.52)))),this.t=0,this.lx=null;let u=this.np=36,p=(await ul(this.c.A)).m;this.led=this.add(ya(new uc(94.2,16,150,3,1.5),Mt(new pt({color:"#04323e",roughness:.52,clearcoat:.16,clearcoatRoughness:.26}),{key:"plank",uniforms:{uWc:{value:p.map},uWn:{value:p.normalMap}},vh:"varying vec3 vL; varying vec3 vNl; varying vec3 vTz; varying float vId;",vb:"vL=position; vNl=normal; vId=float(gl_InstanceID); vTz=normalize(instanceMatrix[2].xyz);",fh:"varying vec3 vL; varying vec3 vNl; varying vec3 vTz; varying float vId; uniform sampler2D uWc,uWn; float gGr; vec3 gWn; vec4 gBr;",fc:"vec3 hb=vec3(47.1,8.,75.)-abs(vL); float ed=max(min(hb.x,hb.y),min(max(hb.x,hb.y),hb.z)); bool en=abs(vNl.z)>.7; vec2 wu=en?vec2((vL.y*.5+vId*31.)/700.,.5+vL.x*2.1/375.):vec2((vL.z+vId*83.)/760.,.32+.36*fract(vId*.3819)+(vL.x+vL.y)/300.); vec3 wc=texture(uWc,wu).rgb; gWn=texture(uWn,wu).xyz*2.-1.; gGr=clamp((dot(wc,vec3(.4,.4,.2))-.25)*3.,-.5,.5); gBr=texture(uPl,vec2(vL.x+vId*57.,vL.z*.16)/vec2(74.,110.)); diffuseColor.rgb*=(1.+gGr*.55+(gBr.z-.5)*.34)*(.88+.24*fract(sin(vId*12.9898)*43758.5)); diffuseColor.rgb*=1.-.45*smoothstep(4.5,0.,hb.x)*step(2.,ed+hb.y);",fr:"roughnessFactor=clamp(roughnessFactor-gGr*.22+(gBr.z-.5)*.34,.12,1.);",fn:"normal=normalize(normal+(en?vec3(gWn.y,gWn.x,0.):vec3(gWn.y,0.,0.)+vTz*gWn.x)*.55+vec3((gBr.x-.5)*.16,0.,0.));"}),u)),this.th=new Float32Array(u);{let g=document.createElement("canvas"),f=512;g.width=g.height=f;let l=g.getContext("2d");l.fillStyle="#fff",l.fillRect(0,0,f,f);let y=this.c.$("#hdr .mk"),_=y.getAttribute("viewBox").split(/[ ,]+/).map(Number),x=[...y.querySelectorAll("path")].map(E=>new Path2D(E.getAttribute("d")));l.fillStyle="#000";for(let[E,R]of[[128,128],[384,384]]){l.save(),l.translate(E,R),l.scale(118/_[2],118/_[2]),l.translate(-_[0]-_[2]/2,-_[1]-_[3]/2);for(let I of x)l.fill(I);l.restore()}let M=new fn(g);M.wrapS=M.wrapT=Va,M.anisotropy=8,M.colorSpace=Kt;let w=new Sa(1,1,1,128,1,!0);w.rotateZ(Math.PI/2),this.rr={value:new se(0,40)};let v=Mt(new pt({color:"#efe7d8",roughness:.82,clearcoat:.001,sheen:.2,sheenRoughness:.6,side:Dt}),{key:"roll",uniforms:{uRr:this.rr,uPt:{value:M}},vh:"varying vec3 vL;",vb:"vL=position;",fh:"varying vec3 vL; uniform vec2 uRr; uniform sampler2D uPt;",fc:"float ph=atan(-vL.y,-vL.z); ph+=ph<0.?6.2831853:0.; float S=uRr.x+ph*uRr.y; vec2 pu=vec2(vL.x*3400.,-S)/132.; float mk=1.-textureGrad(uPt,pu,dFdx(pu),vec2(0.,length(fwidth(vL.yz))*uRr.y/132.)).r; vec3 f1=texture(uPl,vec2(vL.x*3400.,S)/190.).rgb; diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.0,.18,.21),mk*.30)*(1.+(f1.z-.5)*.10); diffuseColor.rgb*=1.-.10*smoothstep(.55,.95,abs(sin(S*.0125)))*0.;"});this.rol=this.add(new lt(w,v)),this.rol.frustumCulled=!1;let S=new Sa(1,1,1,36,1,!0);S.rotateZ(Math.PI/2),this.rol.userData.lod=S,this.rol.visible=!1}}layout(){super.layout(),this.fy=-(this.H-38),this.K=(this.H-92-226)/8.65,this.pw=94.5,this.lx0=void 0,this.lx=null;let e=document.createRange();e.selectNodeContents(this.c.$("#fee h2"));let t=[...e.getClientRects()],a=this.el.firstElementChild.getBoundingClientRect().top;this.hb={x:Math.max(...t.map(n=>n.right))+46*this.c.s,y:Math.min(...t.map(n=>n.top))-a+8*this.c.s}}near(e){return super.near(e)||!!(this.rain&&e<this.top+this.h+this.c.H)}hinge(e){return this.th[Le(Math.floor(e/this.pw+this.np/2),0,this.np-1)]}walls(){let e=this.c,t=e.mood,a=t.roll,n=Math.sqrt(Math.max(560,1681-Math.max(0,a)*1.18)),s=t.rolling;this.rol.visible=s,s&&(this.rol.position.set(0,-a,n),this.rol.scale.set(3400,n,n),this.rr.value.set(a,n));let r=this.el.firstElementChild,c=s?Math.max(0,this.proj(0,-a+n,n*.9).y-(this.top-e.v)):-1;c!==this.cy&&(this.cy=c,r.style.clipPath=s?`inset(0 0 ${Math.max(0,this.h-c).toFixed(1)}px 0)`:"");let o=(e.v+e.H-this.top)/e.H,h=(e.v-this.top)/e.H,d=this.o,b=this.np,m=this.led.instanceMatrix;this.X=h,this.dX=this.lx0===void 0?0:h-this.lx0,this.lx0=h;for(let u=0;u<b;u++){let p=Le((u+.5-b/2)*this.pw/this.W+.5),g=Tt(0,1,Le((o-.925-.05*p)/.07)),f=this.th[u]=1.46*Tt(0,1,Le((h-.17-.27*p)/.11)),l=Math.cos(f),y=Math.sin(f),_=150*Math.max(g,1e-4);d.position.set((u+.5-b/2)*this.pw,this.fy-8*l-_/2*y,_/2*l-8*y),d.rotation.set(f,0,0),d.scale.set(1,g>.002?1:1e-4,_/150),d.updateMatrix(),m.setXYZ,d.matrix.toArray(m.array,u*16)}d.rotation.set(0,0,0),m.needsUpdate=!0}len_(e,t){return Xi(Math.min(e,t))*this.K}update(e){this.walls();let t=this.w,a=this.p,n=30*Tt(-.31,.46,a+Math.min(0,this.X)*.42);this.t+=(n-this.t)*(1-Math.exp(-e*14)),Math.abs(n-this.t)<.002&&(this.t=n);let s=Math.abs(n-this.t)>.002,r=Tt(.52,.6,a);Math.abs(r-this.mix.value)>.001&&(this.mix.value+=(r-this.mix.value)*(1-Math.exp(-e*12)),s=!0);for(let d of this.tu){let b=Math.min(d.i,this.t),m=Xi(b)*this.K,u=this.pc[d.i],p=(Xi(b)-Yf(b))*this.K,g=m;d.full=m,d.cutL=p,d.len=g;let f=m/2;if(Math.abs(f-d.off)>.01){let l=f-d.off,y=d.up,_=d.p;_.x-=y.x*l,_.y-=y.y*l,_.z-=y.z*l,d.off=f,d.cord.off=f,d.cord.len=16+f,s=!0}}s&&t.wake();let c=Le((a-.61)/.28);for(let d of this.pc){let b=d.i>0&&c>d.i/31*.92+.02;b&&!d.s?this.X<.16&&this.cut(d):!b&&d.s?this.back(d):d.s&&this.drop(d,e)}let o=t.step(e);for(let d=0;d<2;d++)for(let b=1;b<this.n;b++){let m=this.tu[b-1].p,u=this.tu[b].p,p=u.x-m.x,g=2*this.R+.6;if(p<g&&!t.asleep){let f=(g-p)/2;m.x-=f,u.x+=f;let l=m.vx;m.vx=u.vx*.9,u.vx=l*.9}}let h=this.fall(e);return this.hud(e),o||s||h}cut(e){let t=this.tu[e.i];e.len=Math.max(2.2,t.cutL),Ht.set(t.up.x,t.up.y,t.up.z).normalize();let a=t.off,n=t.p.x,s=t.p.y;e.a.x=n-Ht.x*(a-e.len),e.a.y=s-Ht.y*(a-e.len),e.b.x=n-Ht.x*a,e.b.y=s-Ht.y*a;for(let r of[e.a,e.b])r.vx=(Math.random()-.5)*60,r.vy=-40;e.a.vx+=(Math.random()-.5)*90,e.s=1,e.k=0,e.sl=0}drop(e,t){let a=this.hinge((e.a.x+e.b.x)/2),n=e.r?this.hinge((e.r[0]+e.r[2])/2):0;if(e.s===1&&a>.3){e.r=[e.a.x,e.a.y,e.b.x,e.b.y],e.s=2,e.sl=0,e.g=0;let s=e.i*2.399;e.a.vx=Math.sin(s)*50,e.b.vx=Math.sin(s+1)*50,e.a.vy=-30-90*Math.abs(Math.sin(s*3)),e.b.vy=-30-90*Math.abs(Math.cos(s*3))}else if(e.s===2)this.dX<0&&n<1.4&&(e.s=3,e.g=0);else if(e.s===3){if(e.g=Math.min(1,e.g+t*5),this.dX>0&&n>.3){let s=this.glue(e);e.a.x=s[0],e.a.y=s[1],e.b.x=s[2],e.b.y=s[3],e.a.vx=e.b.vx=0,e.a.vy=e.b.vy=-40,e.s=2}else if(n<.02&&e.g>=1){e.s=1,e.sl=1,[e.a.x,e.a.y,e.b.x,e.b.y]=e.r;for(let s of[e.a,e.b])s.vx=s.vy=0}}if(e.s===2&&Math.max(e.a.y,e.b.y)<-(this.H+1100))for(let s of[e.a,e.b])s.vx=s.vy=0}glue(e){let t=this.hinge((e.r[0]+e.r[2])/2),a=Math.cos(t),n=Math.sin(t),s=r=>this.fy+(r-this.fy)*a-96*n;return[e.r[0],s(e.r[1]),e.r[2],s(e.r[3]),96*a+(e.r[1]-this.fy)*n]}back(e){e.s=0,e.r=null,e.k=1,e.from=[e.a.x,e.a.y,e.b.x,e.b.y]}fall(e){this.rain=0;let t=!1;{let b=Math.min(e,.03333333333333333);for(let m of this.pc)if(m.s===2){let{a:u,b:p}=m;if(Math.max(u.y,p.y)<-(this.H+1100))continue;this.rain=1,t=!0;for(let x of[u,p])x.vy-=1500*b,x.x+=x.vx*b,x.y+=x.vy*b;let g=p.x-u.x,f=p.y-u.y,l=Math.hypot(g,f)||.01,y=(l-m.len)/l/2;u.x+=g*y,u.y+=f*y,p.x-=g*y,p.y-=f*y;let _=y/Math.max(b,.001);u.vx+=g*_,u.vy+=f*_,p.vx-=g*_,p.vy-=f*_}else m.s===3&&(this.rain=1,t=!0)}let a=this.pc.filter(b=>b.s===1&&!(b.sl>.5));for(let b of this.pc)!b.s&&b.k>0&&(b.k=Math.max(0,b.k-e*2.4),t=!0);if(!a.length)return t;let n=this.pc.filter(b=>b.s===1),s=8,r=Math.min(e,1/40)/s,c=this.R,o=this.fy+c,h=744;for(let b=0;b<s;b++){for(let m of n)for(let u of[m.a,m.b])u.px=u.x,u.py=u.y,!(m.sl>.5)&&(u.vy-=2300*r,u.vx*=.9995,u.x+=u.vx*r,u.y+=u.vy*r);for(let m=0;m<3;m++){for(let u of n){let{a:p,b:g}=u,f=g.x-p.x,l=g.y-p.y,y=Math.hypot(f,l)||.01,_=(y-u.len)/y/2;p.x+=f*_,p.y+=l*_,g.x-=f*_,g.y-=l*_;for(let x of[p,g])x.y<o&&this.hinge(x.x)<.34&&(x.y=o,x.x+=(x.px-x.x)*.35),x.x<-h&&(x.x=-h),x.x>h&&(x.x=h)}for(let u=0;u<n.length;u++)for(let p=u+1;p<n.length;p++){let g=n[u],f=n[p];if(Math.max(g.a.y,g.b.y)+26<Math.min(f.a.y,f.b.y)||Math.max(f.a.y,f.b.y)+26<Math.min(g.a.y,g.b.y)||Math.max(g.a.x,g.b.x)+26<Math.min(f.a.x,f.b.x)||Math.max(f.a.x,f.b.x)+26<Math.min(g.a.x,g.b.x))continue;let[l,y,_,x,M]=Ux(g,f),w=2*c;if(M>=w||M<1e-5)continue;let v=_/M,S=x/M,E=(1-l)**2+l*l,R=(1-y)**2+y*y,I=(w-M)/(E+R)*.8;g.a.x-=v*I*(1-l),g.a.y-=S*I*(1-l),g.b.x-=v*I*l,g.b.y-=S*I*l,f.a.x+=v*I*(1-y),f.a.y+=S*I*(1-y),f.b.x+=v*I*y,f.b.y+=S*I*y,m===0&&(g.sl=Math.max(0,g.sl-.3),f.sl=Math.max(0,f.sl-.3))}}for(let m of n)for(let u of[m.a,m.b]){u.vx=(u.x-u.px)/r,u.vy=(u.y-u.py)/r;let p=Math.hypot(u.vx,u.vy);p>2600&&(u.vx*=2600/p,u.vy*=2600/p)}}let d=0;for(let b of n){let m=Math.abs(b.a.vx)+Math.abs(b.a.vy)+Math.abs(b.b.vx)+Math.abs(b.b.vy);d=Math.max(d,m)}if(this.quiet=d<34?(this.quiet||0)+e:0,this.quiet>.5){for(let b of n){b.sl=1;for(let m of[b.a,b.b])m.vx=m.vy=0}return t}return!0}breeze(e,t,a,n){super.breeze(e,t,a,n);let s=this.unproj(e,t,96);for(let r of this.pc)if(r.s===1){let c=(r.a.x+r.b.x)/2,o=(r.a.y+r.b.y)/2;if(Math.abs(c-s.x)<r.len/2+26&&Math.abs(o-s.y)<26){for(let h of this.pc)h.sl=0;this.quiet=0,r.a.vx+=Le(a,-900,900)*.5,r.b.vx+=Le(a,-900,900)*.3,r.a.vy+=Math.min(260,Math.abs(a)*.25+Math.max(0,-n)*.3)}}}hover(e,t){let a=this.unproj(e,t,96);this.hv=a.y<this.yr+20&&a.y>this.fy+90&&e>0?Le(Math.round((a.x+664)/1328*30),0,30):-1,this.hv>=0&&a.y<this.yr-this.len_(this.hv,this.t)-40&&(this.hv=-1),this.c.kick()}hud(e){let t=this.ui,a=this.p>.63,n=this.hv??-1,s=n>=0?Math.min(n,this.t):this.t,r=Math.round(s),c=a?Yf(r):Xi(r),o=r===0?"Today":"Year "+r,h=r===30?a?"$7M":"$8.65M":zx(c);t._a!==o&&(t.n.textContent=t._a=o),t._b!==h&&(t.v.textContent=t._b=h);let d=this.p>.84;t._g!==d&&t.g.classList.toggle("on",t._g=d),t._f!==a&&(t._f=a,t.bt.forEach((S,E)=>S.setAttribute("aria-pressed",String(!!E===a))),t.l.classList.toggle("fee",a));let b=St(-664,664,s/30),m=this.yr-20-Xi(s)*this.K,u=this.c,p=1-Math.exp(-e*16),g=t.l.offsetWidth/2,f=72*u.s,l=this.top-u.v,y=this.hb,_=S=>{let E=this.unproj(S-g,u.H/2,96).x-this.R-6,R=this.unproj(S+g,u.H/2,96).x+this.R+6,I=Math.min(this.n-1,Math.floor((Math.min(R,664)+664)/1328*30));return-664+I/30*1328>=E?this.yr-20-Xi(Math.min(I,this.t))*this.K:1e9},x=Le(this.proj(b,m,96).x,f+g,u.W-f-g),M=Math.min(m,_(x));x-g<y.x&&this.proj(0,M,96).y-l+14*u.s+t.l.offsetHeight>y.y&&(x=y.x+g,M=Math.min(m,_(x))),this.lx===null&&(this.lx=x,this.ly=M),this.lx+=(x-this.lx)*p,this.ly+=(M-this.ly)*p,this.ly=Math.min(this.ly,_(this.lx));let w=this.lx,v=this.proj(0,this.ly,96);(Math.abs(w-(t.x||0))>.1||Math.abs(v.y-l-(t.y||0))>.1||t.wd!==g)&&(t.x=w,t.y=v.y-l,t.wd=g,t.l.style.transform=`translate(${(w-g-(this.c.W-1512*this.c.s)/2).toFixed(1)}px,${(v.y+14*this.c.s-l).toFixed(1)}px)`)}pose(){let e=this.o;for(let t of this.tu){this.place(t,e);let a=Ht.set(0,1,0).applyQuaternion(e.quaternion).clone(),n=oi(t.p.x,t.p.y,t.p.z).addScaledVector(a,t.off),s=this.pc[t.i],r=this.mix.value<.012&&!s.s&&s.k<=0,c=r?t.full:t.full-t.cutL;e.position.copy(n),e.scale.set(this.R,Math.max(c,1),this.R),e.updateMatrix(),this.t1.setMatrixAt(t.i,e.matrix);let o=n.clone().addScaledVector(a,-c);if(r||t.cutL<.7)e.scale.set(1e-4,1e-4,1e-4);else if(!s.s&&s.k<=0)e.position.copy(o),e.scale.set(this.R*.999,t.cutL,this.R*.999);else{let h,d,b,m,u=96+(s.i%3-1)*3;if(s.s){if(h=s.a.x,d=s.a.y,b=s.b.x,m=s.b.y,s.s===2&&(u+=44*Tt(0,150,s.r[1]-d)),s.s===3){let p=this.glue(s),g=Tt(0,1,s.g);h=St(h,p[0],g),d=St(d,p[1],g),b=St(b,p[2],g),m=St(m,p[3],g),u=St(u,p[4],g)}}else{let p=Tt(0,1,1-s.k),g=s.from,f=o.clone().addScaledVector(a,-t.cutL);h=St(g[0],o.x,p),d=St(g[1],o.y,p),b=St(g[2],f.x,p),m=St(g[3],f.y,p)}zn.set(h-b,d-m,0).normalize(),e.quaternion.setFromUnitVectors(qs,zn),e.position.set(h,d,u),e.scale.set(this.R,Math.max(2,Math.hypot(h-b,d-m)),this.R)}e.updateMatrix(),this.t2.setMatrixAt(t.i,e.matrix)}this.t1.instanceMatrix.needsUpdate=this.t2.instanceMatrix.needsUpdate=!0}};function Ux(i,e){let t=i.a.x,a=i.a.y,n=i.b.x-t,s=i.b.y-a,r=e.b.x-e.a.x,c=e.b.y-e.a.y,o=t-e.a.x,h=a-e.a.y,d=n*n+s*s+1e-9,b=r*r+c*c+1e-9,m=r*o+c*h,u=n*o+s*h,p=n*r+s*c,g=d*b-p*p,f=g>1e-6?Le((p*m-u*b)/g):.5,l=(p*f+m)/b;l<0?(l=0,f=Le(-u/d)):l>1&&(l=1,f=Le((p-u)/d));let y=e.a.x+r*l-t-n*f,_=e.a.y+c*l-a-s*f;return[f,l,y,_,Math.hypot(y,_)]}var wc=class extends ra{constructor(e,t){super(e,t,{cords:8,arms:0,cordCol:Ua[1],cordR:1.7})}async init(){let e=this.w,t=420,a=690;this.b=[];let n=["#FFFDF8","#FF6B1A","#063C49"],s=new Sa(6,6,1420,32);s.rotateZ(Math.PI/2),this.rail=this.add(new lt(s,Oa("#dca55e",.22,"r"))),this.rail.position.set(0,-402,84);for(let r of[-676,676])this.pin(r,-402,84);for(let r=0;r<3;r++){let c=[-474,0,474][r],o=rl(t,a,{r:16,clip:46,holes:[[0,a/2-34,11]],d:5}),h=new lt(o,ol({color:n[r],key:"pl"})),d=new ba;d.add(h,new lt(qi(17,4.2,0,a/2-34,0),Oa("#e3b061",.22,"r"))),this.add(d);let b={load:0,own:1,m:3,r:0,cord:40,off:a/2-27,kYaw:2.2,cYaw:1.1},{root:m}=e.hang(b,c,-408,84),u=e.loads.at(-1);u.i=r,u.root=m,u.o=d,u.x0=c,u.pr=330,this.b.push({L:u,G:d,el:this.c.$(".p"+(r+1)+" .in")}),this.objs.set(u,d)}for(let{L:r}of this.b)r.w0=r.p.w,r.l0=r.root.y-r.p.y}pick(e,t){for(let{L:a}of this.b){let n=this.proj(a.p.x,a.p.y,a.p.z);if(Math.abs(n.x-e)<210*n.k&&Math.abs(n.y-t)<345*n.k)return a}return null}breeze(e,t,a,n){let s=this.pick(e,t);s&&Math.abs(a)>60&&(s.tw=(s.tw||0)+Le(a,-700,700)*.0011,s.p.fx+=Le(a,-700,700)*.5,this.w.wake())}drag(e,t,a){super.drag(e,t,a*.22),e.goal.x=Le(e.goal.x,e.x0-62,e.x0+62),e.goal.y=Le(e.goal.y,e.hy0-8,e.hy0+9)}update(e){let t=this.c,a=(t.v+t.H-this.top)/t.H,n=this.b.map(o=>o.L),s=24,r=!1;n.forEach((o,h)=>{let d=Tt(0,1,Le((a-.6-.055*h)/.37)),b=St(474-30*(2-h),o.x0,d),m=o.sx===void 0,u=m?0:b-o.sx,p=m?b:o.sx,g=Math.max(e,.001);o.sx=Math.abs(u)<.02||m?b:o.sx+Le(u*(1-Math.exp(-e*12)),-5200*e,5200*e);let f=(o.sx-p)/g,l=Le((f-(o.v||0))/g,-14e3,14e3);o.v=f,o.a1=(o.a1||0)+(-34*(o.a0||0)-3.6*(o.a1||0)-l*34e-5)*e,o.a0=Le((o.a0||0)+o.a1*e,-.13,.13);let y=Math.abs(f)>1.5||Math.abs(o.a0)>.0012||Math.abs(o.a1)>.008||d<.999;if(o.z=15*(2-h)*(1-d),o.root.x=o.sx,y&&!o.goal){let _=o.p,x=o.l0,M=Math.sin(o.a0),w=Math.cos(o.a0);_.w=0,_.kin=!0,_.x=_.px=o.sx+M*x,_.y=_.py=o.root.y-w*x,_.z=_.pz=84+o.z,_.vx=_.vy=_.vz=0,o.up.x=-M,o.up.y=w,o.up.z=0,o.yaw*=Math.exp(-e*6),o.yawV=0,r=!0}else o.p.kin&&(o.p.kin=!1,o.p.w=o.w0,r=!0)}),r&&this.w.wake();let c=this.step(e)||r;if(this.w.asleep)return c;for(let o=0;o<2;o++)for(let h=0;h<2;h++){let d=n[h],b=n[h+1],m=d.p.x-d.sx-b.p.x+b.sx-s;if(m<=0||d.p.kin||b.p.kin)continue;let u=d.goal?0:b.goal?1:.5,p=d.p.vx-b.p.vx;if(d.p.x-=m*u,b.p.x+=m*(1-u),p>0){let g=.9*p;d.goal?b.p.vx+=1.8*p:b.goal?d.p.vx-=1.8*p:(d.p.vx-=g,b.p.vx+=g)}}for(let o of n){if(o.p.kin)continue;let h=o.p.x-o.sx,d=Le(h,-46,46);d!==h&&(o.p.x=o.sx+d,o.p.vx*h>0&&(o.p.vx*=-.4))}return c}after(){let e=this.c;for(let{L:t,G:a,el:n}of this.b){let s=t.i?this.b[t.i-1].L:null,r=s?s.p.x+210-(t.p.x-210):0,c=r>.5?Math.min(420,r):0;c!==t.ck&&(t.ck=c,n.style.clipPath=c?`inset(0 0 0 ${(c*e.s).toFixed(1)}px)`:"",n.style.pointerEvents=c>60?"none":"");let o=this.proj(t.p.x,t.p.y,t.p.z),h={x:e.W/2+t.x0*e.s,y:e.H/2+(821*e.s+this.top)-(e.v+e.H/2)},d=new Da().setFromQuaternion(a.quaternion,"ZXY");n.style.transform=`translate(${(o.x-h.x).toFixed(2)}px,${(o.y-h.y).toFixed(2)}px) perspective(${e.D|0}px) rotateZ(${(-d.z).toFixed(4)}rad) rotateX(${(-d.x).toFixed(4)}rad) rotateY(${d.y.toFixed(4)}rad) scale(${(o.k/e.s).toFixed(4)})`}}},Sc=class extends ra{constructor(e,t){super(e,t,{cords:26,arms:8,armCol:Ua[0],armR:3.2}),this.lv=1}async init(){let t={arm:430,cord:40,h:62,yaw:0,kY:2.4,kids:[{arm:262,cord:54,h:58,yaw:.16,kY:2.4,kids:[Lt("acorn",1.12,1.1,50,40),Lt("taxes",.98,1.5,76,36,{yaw:-.15})]},{arm:262,cord:26,h:58,yaw:-.16,kY:2.4,kids:[Lt("house",1.12,1.9,72,34,{yaw:-.42}),{arm:204,cord:54,h:52,yaw:.2,kY:2.4,kids:[Lt("will",.86,1.2,62,34,{yaw:.15}),Lt("bobber",1.06,.95,42,40)]}]}]};await Ji(t),this.X=200,this.w.damp=1.7,this.w.vm=900,this.w.hang(t,this.X,-66,170),this.sp=t,this.pin(this.X,-66,170);let a=this.w;a.minZ=50;for(let u of a.arms)u.arch=0,u.off=[-.042,.066,-.055,.07][a.arms.indexOf(u)];let n=await ri("slider"),s=a.arms.length;this.sl=this.add(ya(n.gs[1],n.m,s)),this.slR=n.h.R;let r=new Sa(1,1,1,18);r.translate(0,.5,0),this.stem=this.add(ya(r,Oa("#dca55e",.22,"r"),s)),this.top_=this.add(ya(qi(5.2,1.6),Oa("#dca55e",.22,"r"),s)),this.ev={};let c=a.arms,o=(u,p)=>a.loads.find(g=>g.name===u&&g.from===p),h=async(u,p,g,f,l,y,_=26)=>{let x=await ri(u),M=(x.h.top||0)*f,w=o(g,p),v=si[g],S=-v.b[0][1]*w.spec.s,E=w.spec.cord+(v.top||0)*w.spec.s+S+_,R={load:u,s:f,m:.001,r:40,cord:E,off:M,yaw:y,thick:1};a._place(R,p,p.x,p.y,p.z,0);let I=a.loads.at(-1),N=this.ev[u]={L:I,m:l,on:0,len:E+M};I.evt=N,await this.load(I),I.cord.hide=!0,I.cord.under=[w,S],I.nopick=!0,this.objs.get(I).visible=!1,I.p.r=0},[,d,b,m]=c;await h("bootie",d.A,"acorn",1.12,.42,-.35),await h("badge",d.B,"taxes",.84,.5,.2,20),await h("pennant",b.A,"house",.84,.4,-.1),await h("umbrella",m.A,"will",.76,.6,0,20),await h("rings",m.B,"bobber",.95,.3,.3,6),await this.loads(),this.o=new Ot,this.li=nn("#how .steps li"),this.box=this.c.$("#ev"),nn("#ev button").forEach(u=>u.addEventListener("click",()=>{let p=this.ev[u.dataset.ev];this.user=!0,this.set(u.dataset.ev,!p.on)})),this.bt={},nn("#ev button").forEach(u=>this.bt[u.dataset.ev]=u),this.weigh(),a.arms.forEach(u=>{u.cur=Le(u.tar+u.off,.1,.9),a.setPivot(u,u.cur)})}async loads(){let e=this.w;await Promise.all(e.loads.filter(t=>!this.objs.has(t)).map(t=>this.load(t)))}weigh(){let e=this.w,t=a=>{let n=0;for(let s of e.loads)s.from===a&&!(s.evt&&!s.evt.on)&&(n+=s.p.m);for(let s of e.arms)s.cord.a===a&&(n+=t(s.A)+t(s.B)+.42);return n};for(let a of e.arms){let n=t(a.A),s=t(a.B);a.tar=Le(s/(n+s),.08,.92)}}set(e,t){let a=this.ev[e],n=a.L;!!a.on!==t&&(a.on=t?1:0,this.bt[e].setAttribute("aria-pressed",String(t)),t?(n.p.m=a.m,n.p.w=1/a.m,n.p.x=n.from.x+4,n.p.y=n.from.y-a.len*.74,n.p.z=n.from.z-14,n.p.vx=n.p.vz=0,n.p.vy=-120,n.cord.len=a.len,n.cord.hide=!1,n.nopick=!1,this.objs.get(n).visible=!0):(n.cord.len=1e7,n.cord.hide=!0,n.nopick=!0,n.p.r=0,n.goal=null,n.yawV+=2),this.weigh(),this.wait=.55,this.w.wake())}drop(){for(let e in this.ev){let{L:t,on:a}=this.ev[e];!a&&t.p.m>.01&&t.p.y<-this.H-280&&(t.p.m=.001,t.p.w=0,t.p.vy=0,this.objs.get(t).visible=!1)}}update(e){let t=this.p,a=t<.27?0:t<.6?1:2;if(a!==this.st){if(this.st=a,this.li.forEach((r,c)=>r.classList.toggle("on",c===a)),this.box.classList.toggle("on",a===2),a<2){for(let r in this.ev)this.set(r,!1);this.user=!1}this.w.wake()}a===2&&!this.user&&(this.set("bootie",t>.66),this.set("badge",t>.84)),this.drop(),this.wait=Math.max(0,(this.wait||0)-e);let n=a===0?0:a===1?Tt(.29,.5,t):1,s=!1;for(let r of this.w.arms){let c=r.tar+r.off*(1-n),o=this.wait>0?0:a===2?3.2:12,h=(c-r.cur)*(1-Math.exp(-e*o));Math.abs(c-r.cur)>4e-4&&(s=!0,r.cur+=h,this.w.setPivot(r,Le(r.cur,.06,.94)),this.w.wake())}return this.w.step(e)||s}pose(){super.pose();let e=this.o;this.w.arms.forEach((a,n)=>{let s=Ht.set(St(a.A.x,a.B.x,a.s),St(a.A.y,a.B.y,a.s),St(a.A.z,a.B.z,a.s)).clone();zn.set(a.P.x-s.x,a.P.y-s.y,a.P.z-s.z);let r=zn.length();e.quaternion.setFromUnitVectors(qs,zn.normalize()),e.position.copy(s),e.scale.set(1.9,r-3,1.9),e.updateMatrix(),this.stem.setMatrixAt(n,e.matrix),e.position.set(a.P.x,a.P.y,a.P.z),e.scale.setScalar(1),e.updateMatrix(),this.top_.setMatrixAt(n,e.matrix);let c=Math.atan2(-(a.B.z-a.A.z),a.B.x-a.A.x);e.quaternion.multiply(Nx.setFromAxisAngle(qs,c)),e.position.copy(s).addScaledVector(zn,1),e.scale.setScalar(this.slR*1.18),e.updateMatrix(),this.sl.setMatrixAt(n,e.matrix)}),this.sl.instanceMatrix.needsUpdate=this.stem.instanceMatrix.needsUpdate=this.top_.instanceMatrix.needsUpdate=!0}},Ac=class extends ra{constructor(e,t){super(e,t,{cords:40,arms:16,armR:2.4}),this.gk=2.8}async init(){let e=this.c.A,t=nn("#advisors .names li"),a=t.length,n=await Promise.all(t.map((l,y)=>Ox(e["p"+y]))),s=420,r=cl(s,s,4,4,(l,y)=>{if(y<a){l.fillStyle="#e2e0dc",l.fillRect(0,0,s,s);let _=n[y],x=y<4?1.1:1.02;l.drawImage(_,s/2-s*x/2,s/2-s*x/2+(y<4?14:0),s*x,s*x)}}),c=76,o=Jf(r,t.map((l,y)=>[y%4,y/4|0]),c);this.md=o.all;for(let[l,y]of o.parts)this.add(l,y);this.im=o.all[0];let h=this.w;h.rig=1,h.damp=1.3;let d=[-664,-868,-1072],b=l=>(l-(a-1)/2)*101,m=[0,7,4,9,1,5,12,2,10,6,3,8,11],u=l=>d[[0,2,1][l%3]];this.L=[];let p=(l,y,_)=>{if(l===y){let S=u(l);return{W:1,x:b(l),leaf:m[l],i:l,cy:S,y:_}}let x=l+y>>1,M=p(l,x,_-35),w=p(x+1,y,_-35),v=(M.W*M.x+w.W*w.x)/(M.W+w.W);return{W:M.W+w.W+h.rig,x:v,y:_,l:M,r:w}},g=p(0,a-1,-424),f=(l,y)=>l.l?{arm:l.r.x-l.l.x,cord:y-l.y,h:16,yaw:0,kY:9,kids:[f(l.l,l.y-16),f(l.r,l.y-16)]}:{load:0,own:1,m:1,r:0,cord:y-l.cy-c-9,off:c+9,kYaw:1.5,cYaw:.5,id:l.leaf};h.hang(f(g,-92),g.x,-92,120),this.pin(g.x,-92,120),h.loads.forEach(l=>{l.i=l.spec.id,l.pr=c+4;let y=t[l.i];l.lab=y,l.lx=l.p.x,l.ly=l.p.y,y.style.left=75.6+l.p.x/10+"rem",y.style.top=(-l.p.y+c+13)/10+"rem"}),this.o=new Ot,this.root=h.p[0],matchMedia("(prefers-reduced-motion: reduce)").matches||h.loads.forEach(l=>{l.back=1,l.yaw=l.yaw0=(l.i%2?1:-1)*Math.PI,l.ky=1.9,l.cy=2.3,l.lab.style.opacity=0}),this.turn=h.loads.filter(l=>l.back)}update(e){if(this.turn.length){let t=this.c,a=0;for(let n of this.turn)if(n.back===1){let s=this.proj(n.lx,n.ly,120);if(s.y>t.H*(.93-.1*s.x/t.W))continue;if(n.wait=(n.wait??.12*s.x/t.W+.05*(a++%5))-e,n.wait>0){this.w.wake();continue}n.back=2,n.yaw0=0,this.w.wake()}else Math.abs(n.yaw)<.02&&Math.abs(n.yawV)<.06&&(n.back=0,n.ky=1.5,n.cy=.5,n.lab.style.opacity="");this.turn.some(n=>!n.back)&&(this.turn=this.turn.filter(n=>n.back))}return this.step(e)}pose(){let e=this.o;for(let t of this.w.loads)this.place(t,e),e.updateMatrix(),this.im.setMatrixAt(t.i,e.matrix);for(let t of this.md)t.instanceMatrix.needsUpdate=!0}after(){let e=this.c,t=this.w.loads.find(n=>n.goal),a=t&&this.proj(t.p.x,t.p.y,t.p.z);for(let n of this.w.loads){let s=this.proj(n.p.x,n.p.y-89,n.p.z),r=s.x-e.W/2-n.lx*e.s,c=s.y-(this.top-e.v)-(89-n.ly)*e.s;if(n.lab.style.transform=`translate(${r.toFixed(1)}px,${c.toFixed(1)}px)`,n.back)n.lab.style.opacity=Tt(.35,.95,Math.cos(n.yaw)).toFixed(3);else{let o=a&&t!==n?Tt(70,104,Math.hypot((s.x-a.x)*.72,s.y+12*a.k-a.y)/a.k):1;o!==(n.op??1)&&(n.op=o,n.lab.style.opacity=o<1?o.toFixed(3):"")}}}};async function Ox(i){return createImageBitmap(await(await fetch(i)).blob())}var Ec=class extends ra{constructor(e,t){super(e,t,{cords:0,arms:0})}async init(){let h=Bx(29),d=(F,U,D,H,G,V)=>F>U&&F<D&&H>G&&H<V,b=(F,U)=>{let D=F-404,H=824-U;if(H<0)return 0;let G=566-Math.abs(D)*284/308;return H>G?d(D,118,184,H,200,574)&&H>G?3:0:H>G-82&&Math.abs(D)<308?2:Math.abs(D)>258||H>G-82||Math.abs(D)<51&&(H<124||Math.hypot(D,H-124)<51)||d(Math.abs(D),101,197,H,125,223)||Math.hypot(D,H-326)<41?0:1},m=this.N=2016,u=this.SN=236;this.st=[];for(let F=0;F<u;F++){let U=(F+.5)/u,D=96+U*2*308;this.st.push({x:D,X:D,z:0,hs:[],ax:0,az:0,vx:0,vz:0,f:1.7+h()*.7,o:0,vo:0,k:h(),ph:h()*6.28})}for(let F=u-1;F>0;F--){let U=h()*(F+1)|0}let p=Array.from({length:u},(F,U)=>40+148*(U*.618034%1));this.st.forEach((F,U)=>{F.z=p[U],F.kz=1902/(1902-F.z),F.X=F.x,F.x=F.X/F.kz});let g=0,f=this.st.map(F=>{let U=[];for(let D=40;D<824;D+=2){let H=b(F.X,D);H&&U.push(D),H===3&&U.push(D)}return g+=U.length,U}),l=0,y=0;f.forEach((F,U)=>{l+=F.length/g*m;let D=Math.round(l)-y;y+=D;let H=this.st[U],G=h();for(let V=0;V<D;V++){let $=F[Math.min(F.length-1,Math.floor((V+.25+.5*((G+V*.37)%1))/D*F.length))];H.hs.push({y:480+($-480)/H.kz,t:b(H.X,$)})}});let _=gc.map(()=>({t:[],r:[],l:[],n:0})),x=da("#FBF6EC"),M=da("#FF6B1A"),w=da("#EADFC9"),v=da("#F4E7D2"),S=da("#0b4654");this.ho=[];let E=0;this.st.map((F,U)=>[F,U]).sort((F,U)=>U[0].z-F[0].z).forEach(([F,U])=>F.hs.forEach(D=>{let H=()=>h()<.5?x:h()<.5?w:v,G=D.t>1,V=G?h()<.62?M:x:H(),$=G?M:h()<.74?H():S,ne=.92+h()*.12,Ie=h()<.5?0:h()<.52?1:2,P=_[Ie];P.t.push(V.x*ne,V.y*ne,V.z*ne),P.r.push($.x*ne,$.y*ne,$.z*ne),P.l.push(.06+.86*h()*(.55+.45*(1-D.y/824)),h()<.16?0:.62+h()*.62,h(),F.z>96?1:0),this.ho.push({k:Ie,j:P.n++,s:U,y:D.y,yaw:(h()-.5)*1.5+(h()<.5?.35:-.35),dy:0,vy:0,sc:1.02+h()*.34,ph:h()*6.28}),E++})),this.N=E;let R=Wf(),I=qf();this.ims=_.map((F,U)=>{let D=dl(gc[U]),H=dl(gc[U],1),G=(Ie,P,X,ae)=>Ie.setAttribute(P,new oa(new Float32Array(X),ae));for(let Ie of[D,H])G(Ie,"aT",F.t,3),G(Ie,"aR",F.r,3),G(Ie,"aL",F.l,4);let V=ya(D,R,F.n);V.userData.lod=H,this.add(V);let $=new Aa(1,1);G($,"aL",F.l,4);let ne=ya($,I,F.n);return ne.instanceMatrix=V.instanceMatrix,ne.renderOrder=5,ne.frustumCulled=!1,this.add(ne,!1),V});{let F=new Ft({glslVersion:za,transparent:!0,depthWrite:!1,blending:ia,blendEquation:sa,blendSrc:Bt,blendDst:Bt,blendSrcAlpha:Pn,blendDstAlpha:Bt,uniforms:{uLamp:Ws},vertexShader:"out vec2 vU; void main(){ vU=uv*2.-1.; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }",fragmentShader:"precision highp float; in vec2 vU; uniform float uLamp; layout(location=0) out vec4 o; void main(){ float r=dot(vU,vU); float g=exp(-r*3.4)*smoothstep(1.,.55,r); float d=fract(52.9829189*fract(dot(floor(gl_FragCoord.xy),vec2(.06711056,.00583715))))-.5; o=vec4(vec3(1.,.42,.12)*g*.17*min(uLamp,1.)+d/255.,0.); }"}),U=new lt(new Aa(1180,1060),F);U.position.set(424,-562,3),this.add(U,!1)}let N=new Sa(.5,.5,1,5,1,!0);N.translate(0,-.5,0),this.th=this.add(ya(N,Mt(new pt({color:"#8fb0b2",roughness:.8}),{key:"std"}),u),!1),this.o=new Ot,this.live=1;let C=await ul(this.c.A);this.sh=new lt(C.g,C.m),this.sh.userData.lod=C.sg,this.sh.frustumCulled=!1,this.sh.position.set(0,19,0),this.sh.scale.z=.66,this.add(this.sh);for(let F of this.st)F.a=(F.k<.5?-1:1)*(70+250*h()),F.dl=Le((F.X-404+258+50)/2/308);this.rv=nn("#homes .rev"),this.i=0;let L=F=>{this.rv[this.i].classList.remove("on"),this.i=(this.i+F+4)%4,this.rv[this.i].classList.add("on"),this.puff(F)};this.c.$("#rN").addEventListener("click",()=>L(1)),this.c.$("#rP").addEventListener("click",()=>L(-1))}puff(e){for(let t of this.st)t.vx+=e*.46*(1-.6*t.dl),t.vo+=(t.k-.5)*260;this.live=1}pick(){return null}hover(){}breeze(e,t,a,n){if(Math.hypot(a,n)<30)return;let r=this.unproj(e,t,110),c=r.x,o=-r.y;if(c<60||c>756||o<60||o>940)return;let h=Le(a,-1500,1500),d=Le(n,-1500,1500);for(let b of this.st){let m=Math.abs(b.x-c);if(m>105)continue;let u=1-m/105;b.vx+=h*3e-4*u,b.vz+=d*12e-5*u,this.live=1}for(let b of this.ho){let m=this.st[b.s],u=m.x-c,p=b.y+m.o-o;u*u+p*p<7400&&(b.vy+=h*.01*(1-Math.hypot(u,p)/122))}}gust(e){if(Math.abs(e)<40)return;let t=Le(e/this.c.s,-2200,2200),a=performance.now()*.001;this.live=1;for(let n of this.st)n.vx+=t*62e-7*Math.sin(n.x*.011+a*1.6),n.vz+=t*5e-6*Math.cos(n.x*.017+a)}update(e){Ws.value=Tt(.62,1.24,(this.c.v+this.c.H-this.c.ho-this.top)/this.c.hb)*1.02;let t=Le((this.c.v+this.c.H-this.top)/this.c.H);if(t!==this.pr0&&(this.pr0=t,this.live=1),!this.live)return!1;let a=0;for(let n of this.st){let s=Tt(0,1,Le((t-.3-n.dl*.16)/.42)),r=n.a*(1-s);n.vo+=((r-n.o)*46-n.vo*9.5)*e,n.o+=n.vo*e;let c=n.f*n.f;n.vx+=(-n.ax*c*1.6-n.vx*1.9)*e,n.vz+=(-n.az*c*1.6-n.vz*1.9)*e,n.ax+=n.vx*e,n.az+=n.vz*e,a=Math.max(a,Math.abs(n.vx)*6+Math.abs(n.vz)*6+Math.abs(n.ax)+Math.abs(n.az)+Math.abs(n.vo)*.02+Math.abs(r-n.o)*.02)}for(let n of this.ho)n.vy+=(-n.dy*2.2-n.vy*1.5)*e,n.dy+=n.vy*e,a=Math.max(a,(Math.abs(n.vy)+Math.abs(n.dy))*.06);return a<.004&&(this.live=0),!0}pose(){let e=this.o,t=this.ims.map(n=>n.instanceMatrix.array),a=this.th.instanceMatrix.array;for(let n of this.st)n.b=Math.sin(n.az),n.a_=Math.cos(n.az),n.f_=Math.sin(n.ax),n.e=Math.cos(n.ax);for(let n=0;n<this.N;n++){let s=this.ho[n],r=this.st[s.s],c=s.y+r.o+19,o=s.y+r.o>14?s.sc:1e-4,h=s.yaw+s.dy,d=Math.cos(h),b=Math.sin(h),m=r.a_,u=r.b,p=r.e,g=r.f_,f=t[s.k],l=s.j*16;f[l]=(d*p-b*g*u)*o,f[l+1]=(d*g+b*p*u)*o,f[l+2]=-m*b*o,f[l+3]=0,f[l+4]=-m*g*o,f[l+5]=m*p*o,f[l+6]=u*o,f[l+7]=0,f[l+8]=(b*p+d*g*u)*o,f[l+9]=(b*g-d*p*u)*o,f[l+10]=m*d*o,f[l+11]=0,f[l+12]=r.x+g*c,f[l+13]=-19-p*m*(c-38),f[l+14]=r.z+u*c,f[l+15]=1}this.st.forEach((n,s)=>{let r=n.hs.at(-1).y+n.o-8;e.position.set(n.x,-19,n.z),e.rotation.set(n.az,0,n.ax,"ZXY"),e.scale.set(.75,Math.max(1,r),.75),e.updateMatrix(),e.matrix.toArray(a,s*16)});for(let n of this.ims)n.instanceMatrix.needsUpdate=!0;this.th.instanceMatrix.needsUpdate=!0}sync(){}},Bx=i=>()=>{i|=0,i=i+1831565813|0;let e=Math.imul(i^i>>>15,1|i);return e=e+Math.imul(e^e>>>7,61|e)^e,((e^e>>>14)>>>0)/4294967296},Tc=class extends ra{constructor(e,t){super(e,t,{cords:8,arms:0}),this.gk=2.8}async init(){let e=this.w,t=[-560,-292,-14,262,536],a=[150,84,172,100,158];for(let o=0;o<5;o++){let h=Lt("star",1.62,1,0,a[o],{yaw:[-.2,.16,-.1,.2,-.16][o],cYaw:.5});await Ji(h),e.hang(h,t[o],-64,120),this.pin(t[o],-64,120),e.loads.at(-1).pr=80}await this.loads(),this.uh={value:0};let n=e.loads[4],s=this.objs.get(n).children[0],c=(await ri("star")).m.clone();c.userData={},Mt(c,{key:"half",uniforms:{uHf:this.uh},vh:"varying float vX;",vb:"vX=position.x;",fh:"varying float vX; uniform float uHf;",fc:"float hf=uHf*step(0.,vX); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.004,.040,.055),hf);",fr:"metalnessFactor=0.;".replace("metalnessFactor=0.;","")+"roughnessFactor=mix(roughnessFactor,.55,uHf*step(0.,vX));"}),s.material=c,this.pr=nn("#pl .pr"),this.pr.forEach((o,h)=>o.firstElementChild.addEventListener("click",()=>this.show(h))),this.show(0,!0)}show(e,t){this.i=e,this.pr.forEach((n,s)=>{n.classList.toggle("on",s===e),n.firstElementChild.setAttribute("aria-expanded",String(s===e))});let a=+this.pr[e].dataset.r;this.uh.value=a===4.5?1:0,this.w.loads.forEach((n,s)=>{let r=a>s,c=[-.2,.16,-.1,.2,-.16][s];n.yaw0=r?c:Math.PI/2+c*.3,t||(n.yawV+=r?4.2-s*.3:2.2)}),this.w.wake(),this.c.kick()}},Rc=class extends ra{constructor(e,t){super(e,t,{cords:4,arms:0,cordCol:Ua[1],cordR:1.7}),this.gk=2.4}async init(){let e=Lt("plumb",2.05,3,0,470,{yaw:.4});await Ji(e),this.w.hang(e,-262,-62,150),this.pin(-262,-62,150),this.w.loads[0].pr=100,await this.loads(),nn("#faq .qa").forEach((t,a)=>t.firstElementChild.addEventListener("click",()=>{let n=!t.classList.contains("on");nn("#faq .qa").forEach(r=>{r.classList.remove("on"),r.firstElementChild.setAttribute("aria-expanded","false")}),n&&(t.classList.add("on"),t.firstElementChild.setAttribute("aria-expanded","true"));let s=this.w.loads[0];s.p.vx+=190,s.yawV+=3,this.w.wake()}))}},Ic=class extends ra{constructor(e,t){super(e,t,{cords:6,arms:0,cordCol:Ua[2],cordR:1.5})}async init(){let e=this.w;this.o_=await Wi("handle"),this.o_.scale.setScalar(1.35),this.add(this.o_),e.hang({load:0,own:1,m:2,r:0,cord:214,off:84},392,-84,160),this.pin(392,-84,160);let t=this.L=e.loads[0];t.pr=120,this.cl=298,t.cord.off=0,t.cord.len=this.cl,t.cord.hide=!0,this.open=0,this.tar=0,this.objs.set(t,this.o_),e.damp=1.1,this.c.$("#endCta").addEventListener("pointerenter",()=>{t.p.vy-=260,t.yawV+=1.2,e.wake()});let n=this.gh=new ra(this.c,this.el,{cords:20,arms:8,cordR:1.5,armR:4.2});n.lv=1;let s=.92,r={arm:330,cord:90,h:30,yaw:-.1,kids:[{arm:250,cord:66,h:24,yaw:.16,kids:[Lt("umbrella",.86,2.1,0,30),{arm:196,cord:96,h:20,yaw:-.2,kids:[Lt("acorn",1.05,.9,0,50),Lt("bootie",1,1,0,86)]}]},{arm:262,cord:44,h:24,yaw:-.16,kids:[{arm:206,cord:84,h:20,yaw:.2,kids:[Lt("bobber",.95,.8,0,70),Lt("rings",1,.7,0,40)]},Lt("house",1.1,1.7,0,60)]}]},c=o=>{o.kids?(o.arm*=s,o.h*=s,o.kids.forEach(c)):o.s*=s,o.cord*=s};c(r),await Ji(r),n.w.damp=.8,n.w.lev=2,n.w.hang(r,-560,-352,250),await n.loads(),n.g.traverse(o=>{o.isMesh&&(o.userData.ghost=!0,o.frustumCulled=!1)}),this.g.add(n.g),n.g.visible=!0}pose(){super.pose(),this.gh.pose()}sync(){super.sync(),this.gh.sync()}gust(e){super.gust(e),this.gh.gust(e*.8)}breeze(e,t,a,n){super.breeze(e,t,a,n);let s=this.gh.w;for(let r of s.loads){let c=this.proj(r.p.x+.868*r.p.z,r.p.y-.806*r.p.z,0),o=130*this.c.s,h=Math.hypot(c.x-e,c.y-t);if(h<o){let d=(1-h/o)*r.p.m;r.p.fx+=Le(a,-900,900)*d*1.1,r.p.fy+=Le(n,-900,900)*d*.3,r.tw=(r.tw||0)+Le(a,-900,900)*.009*(1-h/o),s.wake()}}}take(e,t){super.take(e,t),this.tk=performance.now(),this.pull=0,this.o0=this.tar,this.o1=this.open<.5?1:.03}release(e){super.release(e);let t=this.pull<12&&performance.now()-this.tk<280;t&&(e.p.vy-=640),(t||this.pull>46)&&(this.man=this.o1,this.my=this.c.v),this.pull=0,this.w.wake()}drag(e,t,a){super.drag(e,t,a*.3)}update(e){let t=this.L,a=this.w,n=this.c,s=Le((n.v+n.H-this.top)/n.H,0,2),r=Tt(.42,1.52,s)*.97+.03;this.man!==void 0&&!t.goal&&Math.abs(n.v-this.my)>240*n.s&&(this.man=void 0),this.tar=t.goal?St(this.o0,this.o1,Le(this.pull/84)):this.man??r;let c=this.cl+74*this.open;t.goal?(this.pull=Le(-84-t.goal.y-this.cl-74*this.o0,0,130),t.cord.len=Le(-84-t.goal.y,c,c+120)):t.cord.len+=(c-t.cord.len)*(1-Math.exp(-e*9));let o=this.tar-this.open,h=Math.abs(o)>8e-4;h&&(this.open+=o*(1-Math.exp(-e*(this.man!==void 0?4:7))),a.wake()),Oe.uOpen.value!==this.open&&(Oe.uOpen.value=this.open,h=!0);let d=this.gh.w.step(e);return a.step(e)||h||d}extra(){let e=this.L,t=e.up,a=e.p.x+t.x*84,n=e.p.y+t.y*84,s=e.p.z+t.z*84;this.cords.add(e.from.x,e.from.y,e.from.z,a,n,s,0,this.cr,this.cc);let r=this.o_.quaternion;for(let c of[-1,1])Ht.set(c*104,14,0).applyQuaternion(r),this.cords.add(a,n,s,e.p.x+Ht.x,e.p.y+Ht.y,e.p.z+Ht.z,0,this.cr*.9,this.cc)}};var sn=i=>window.__lg&&__lg.push(["@"+i,Math.round(performance.now()-(window.__t0||0))]),bl=window.__A||{},Mn=new URLSearchParams(location.search),ci=Mn.has("dev"),Xs=i=>document.querySelector(i),pe={st:null,W:0,H:0,s:1,v:0,y:0,D:1,A:bl,$:Xs,DEV:ci,q:Mn,dirty:!0},jx=[["hero",vc,"#F8F6F2"],["services",yc,"#F8F6F2"],["more",Mc,"#FF6B1A"],["fee",_c,"#00303C"],["pricing",wc,"#F8F6F2"],["how",Sc,"#F8F6F2"],["advisors",Ac,"#F8F6F2"],["homes",Ec,"#F8F6F2"],["press",Tc,"#F8F6F2"],["faq",Rc,"#F8F6F2"],["end",Ic,"#00303C"]];(async()=>{"scrollRestoration"in history&&(history.scrollRestoration="manual"),ci||window.scrollTo(0,0),Mn.has("bench")&&(window.__lg=[]);let i;try{i=pe.st=new oc(Xs("#gl"))}catch{document.documentElement.classList.add("no-gl");return}let e=document.documentElement;i.r.domElement.addEventListener("webglcontextlost",P=>{P.preventDefault(),e.classList.remove("ready","painted"),e.classList.add("no-gl")}),i.r.domElement.addEventListener("webglcontextrestored",()=>location.reload()),sn("stage"),window.C=pe,window.U=Oe;let t=pe.painter=new hc(i),a=pe.sc=new cc,n=Xs("#hdr"),s=0,[r]=await Promise.all([xn(bl.plaster,!1,!0),document.fonts.load("300 40px Ivy"),document.fonts.load("italic 400 40px Ivy"),document.fonts.load("400 20px Proxima"),document.fonts.load("600 20px Proxima"),document.fonts.load("700 20px Proxima")]);Oe.uPl.value=r,sn("fonts");let c=Ln();i.depthMat=i.idepthMat=c.depthMat,i.maskMat=i.imaskMat=c.maskMat,await i.env(bl.env),sn("room");let o=pe.mood=new fc(pe),h=pe.S=jx.map(([P,X,ae])=>{let be=new X(pe,Xs("#"+P));return be.col=ae,be.id=P,be}),d=[],b=P=>{let X=P;for(let ae of d)X-=Math.min(Math.max(P-ae.top,0),ae.len);return X};pe.real=P=>{let X=Xs("#"+P);return X?X.offsetTop:0};let m=matchMedia("(pointer:coarse)").matches,u=()=>{let P=document.createElement("i");P.style.cssText="position:fixed;top:0;height:100lvh;width:1px;visibility:hidden",document.body.appendChild(P);let X=P.offsetHeight;return P.remove(),X},p=()=>{let P=pe.W=document.documentElement.clientWidth,X=pe.H=m?Math.max(innerHeight,u()):innerHeight,ae=pe.s=ci&&+Mn.get("s")||Math.max(.5,Math.min(P/1512,X/827));document.documentElement.style.fontSize=10*ae+"px",Oe.uS.value=ae;let be=devicePixelRatio||1,ie=ci?+(Mn.get("dpr")||1):Math.min(2,be,be*Math.min(1,screen.width/P));i.resize(P,X,ie*(pe.q_||1)),pe.D=i.D,d=[];let Ee=0;pe.tall=0;for(let de of h){let Be=de.el,Ze=Be.offsetTop,ee=Be.offsetHeight;if(de.rtop=Ze,de.top=Ze-Ee,de.off0=Ee,de.hs=0,Be.classList.contains("pin")){let fe=Be.firstElementChild,he=fe.offsetHeight,Te=parseFloat(getComputedStyle(fe).top)||0,le=ee-he;de.rtop=Ze-Te,d.push({top:de.rtop,len:le}),de.len=le,Ee+=le,de.h=de.hs=he,he<X-1&&(pe.tall=1)}else de.h=ee,de.len=0}pe.v=b(pe.y=window.scrollY);let Je=0;pe.bk={},Oe.uPc.value.forEach(de=>de.set(1,1,1,1e9));for(let de of h)Je&&de.col===h[h.indexOf(de)-1].col||(pe.bk[de.id]=Je,Oe.uPc.value[Je].set(...da(de.col).toArray(),Je?de.top:-1e6),Oe.uPg.value[Je].set(de.id==="end"?2:de.col==="#00303C"?.74:de.col==="#FF6B1A"?.62:.56,0,.3,0),Je++);o.layout(),o.set(pe.v);for(let de of h)de.layout();t.build(de=>h.find(Ze=>Ze.el===de.closest("section")).top),pe.dirty=!0};await document.fonts.ready,p(),sn("layout");let g=i.prepPage(),f;addEventListener("resize",()=>{clearTimeout(f),f=setTimeout(()=>{if(m&&document.documentElement.clientWidth===pe.W)return;let P=pe.y,X=h.filter(ie=>ie.rtop<=P+1).at(-1)||h[0],ae=(P-X.rtop)/(X.len||X.h);p();let be=Math.round(X.rtop+ae*(X.len||X.h));window.scrollTo(0,be),a.y=a.t=pe.y=window.scrollY,a.own=!1,p.done&&p.done(),pe.v=b(pe.y),pe.dirty=!0},60)});let l=()=>{if(!(!pe.tall&&!pe.held)){pe.held=pe.tall;for(let P of h){let X=P.len?Math.min(Math.max(pe.y-P.rtop,0),P.len):0,ae=pe.tall?Math.round(pe.y-pe.v-P.off0-X):0;ae!==(P.sh_||0)&&(P.sh_=ae,P.el.style.transform=ae?`translateY(${ae}px)`:"")}}};pe.relayout=p,pe.kick=()=>{pe.dirty=!0},await Promise.all(h.slice(0,ci?99:1).map(P=>P.init())),sn("hero init");for(let P of h.slice(0,ci?99:1))P.ready=!0,P.layout();sn("settle");let y=P=>{P.p=P.len?Math.min(1,Math.max(0,(pe.y-P.rtop)/P.len)):Math.min(1,Math.max(0,(pe.v+pe.H-P.top)/(pe.H+P.h)))},_=P=>{let X=!1;o.set(pe.v);for(let ae of h){let be=!!ae.ready&&ae.near(pe.v);ae.g.visible=be,be&&(y(ae),ae.gust(a.v),ae.update(P)&&(X=!0))}return t.cull(pe.v,pe.H),X};if(ci){if(window.__go=(P,X=60,ae=1/60)=>{let be=pe.y;for(let ie=1;ie<=X;ie++)pe.y=be+(P-be)*Math.min(1,ie/Math.max(1,X*.4)),pe.v=b(pe.y),_(ae);window.scrollTo(0,P),pe.y=P,pe.v=b(P),l(),_(ae);for(let ie of h)ie.g.visible&&(ie.pose(),ie.sync(),ie.after&&ie.after());if(i.render(pe.v),window.__acc)for(let ie=0;ie<(window.__acc>1?window.__acc:48);ie++){i.still(pe.v);let Ee=i.r.getContext(),Je=new Uint8Array(4);Ee.readPixels(0,0,1,1,Ee.RGBA,Ee.UNSIGNED_BYTE,Je)}return F(),document.documentElement.scrollHeight},window.__step=(P,X=1/60)=>{pe.y=P,pe.v=b(P),_(X)},pe.y=0,pe.v=0,+(Mn.get("y")||0)<2e3)for(let P=0;P<130;P++)_(1/60);__go(+(Mn.get("y")||0),+(Mn.get("n")||60)),document.documentElement.classList.add("ready"),window.__ready=1,document.documentElement.classList.add("painted");return}let x=matchMedia("(prefers-reduced-motion: reduce)").matches,M={x:0,y:0,vx:0,vy:0},w=P=>{let X=Math.min(P,.02),ae=Math.max(1,Math.ceil(P/X)),be=!1;for(let ie=0;ie<ae;ie++)for(let[Ee,Je,de]of[["ex","x","vx"],["ey","y","vy"]]){let Be=M[Je]*pe.s-i[Ee];if(Math.abs(Be)<.12&&Math.abs(M[de])<.8){M[de]=0;continue}M[de]+=(Be*52-M[de]*14.4)*X,i[Ee]+=M[de]*X,be=!0}return be};document.addEventListener("pointerleave",()=>{M.x=M.y=0});let v={x:0,y:0,vx:0,vy:0,t:0},S=null,E=null,R=P=>{v.x=P.clientX,v.y=P.clientY},I=()=>{for(let P of h)if(P.g.visible){let X=P.pick(v.x,v.y);if(X)return[P,X]}return null};addEventListener("pointermove",P=>{let X=performance.now(),ae=Math.max(8,X-v.t)/1e3,be=(P.clientX-v.x)/ae,ie=(P.clientY-v.y)/ae;if(v.vx+=(be-v.vx)*.5,v.vy+=(ie-v.vy)*.5,v.t=X,R(P),S){E.drag(S,v,be);return}if(P.pointerType!=="mouse")return;x||(M.x=(P.clientX/pe.W-.5)*340,M.y=(.5-P.clientY/pe.H)*170);let Ee=!1;for(let de of h)de.g.visible&&(de.breeze(v.x,v.y,v.vx,v.vy),de.hover&&de.hover(v.x,v.y));Ee=!!(!P.target.closest("a,button")&&I()),document.body.classList.toggle("grab",Ee)},{passive:!0}),addEventListener("pointerdown",P=>{if(P.button||P.target.closest("a,button"))return;R(P);let X=I();X&&([E,S]=X,E.take(S,v),document.body.classList.add("grabbing"),P.pointerType==="mouse"&&P.preventDefault())});let N=()=>{S&&(E.release(S,v),S=null,document.body.classList.remove("grabbing"))};addEventListener("pointerup",N),addEventListener("pointercancel",N),addEventListener("blur",N),document.querySelectorAll('a[href^="#"]').forEach(P=>P.addEventListener("click",X=>{let ae=P.getAttribute("href").slice(1);X.preventDefault(),a.to(ae==="top"?0:pe.real(ae))}));let C=performance.now(),L=0;function F(){let P=pe.y;P<40?(n.className="",s=P):P>s+6?(n.className="hide",s=P):P<s-6&&(n.className="solid",s=P)}pe.hdr=F;let U=!1,D=P=>{requestAnimationFrame(D);let X=performance.now();i.pace(P-C,U);let ae=Math.min(.04,(P-C)/1e3);C=P,U=!1;let be=a.step(ae)||a.y!==pe.y;(be||pe.dirty)&&(pe.y=a.y,pe.v=b(pe.y),l(),F());let ie=w(ae),Ee=_(ae);if(be||Ee||ie||pe.dirty){for(let Je of h)Je.g.visible&&(Je.pose(),Je.sync(),Je.after&&Je.after());i.render(pe.v),U=!0,pe.f1||(pe.f1=1,sn("frame 1")),L=0,pe.dirty=!1,pe.cpu=performance.now()-X}else++L>3&&pe.st.nAcc<48&&i.still(pe.v)},H,G=new Promise(P=>{H=P}),V=new MessageChannel,$=()=>new Promise(P=>{V.port1.onmessage=()=>P(),V.port2.postMessage(0)}),ne=()=>pe.open?new Promise(P=>window.requestIdleCallback?requestIdleCallback(()=>P(),{timeout:60}):setTimeout(P,12)):$(),Ie=()=>{pe.open||e.classList.add("quick"),H()};for(let P of["wheel","pointerdown","keydown","touchstart"])addEventListener(P,Ie,{once:!0,passive:!0});addEventListener("scroll",()=>{window.scrollY>1&&Ie()},{passive:!0}),(a.t>1||window.scrollY>1)&&Ie(),setTimeout(()=>H(),Math.max(0,2600-performance.now()+(window.__t0||0))),_(1/60);for(let P of h)P.g.visible&&(P.pose(),P.sync(),P.after&&P.after());await i.warm(h[0].g,ne),i.render(pe.v),sn("hero frame"),G.then(()=>{sn("open"),pe.open=!0,pe.dirty=!0,C=performance.now(),requestAnimationFrame(D),requestAnimationFrame(()=>{document.documentElement.classList.add("ready"),setTimeout(()=>{document.documentElement.classList.add("painted"),h[0].go=!0},e.classList.contains("quick")?170:520)})});for(let P of h.slice(1))try{let X=performance.now();await P.init(),window.__lg&&__lg.push(["INIT "+P.id,Math.round(performance.now()-X)]),P.layout(),await i.warm(P.g,ne),P.ready=!0,pe.dirty=!0}catch(X){console.error(P.id,X)}await i.warmText(ne),sn("all"),H(),window.__loaded=Math.round(performance.now()),G.then(async()=>{for(let P of h)await i.warm(P.g,ne,!0);window.__calm=Math.round(performance.now())}),Mn.has("bench")&&(window.__runBench=async(P=1800)=>{let X={},ae=document.documentElement.scrollHeight-innerHeight,be=0,ie=performance.now();return window.scrollTo(0,0),a.y=a.t=0,await new Promise(Ee=>setTimeout(Ee,600)),ie=performance.now(),new Promise(Ee=>{let Je=de=>{let Be=de-ie;ie=de,be+=P*Math.min(Be,50)/1e3;let Ze=h.filter(ee=>ee.rtop<=be+innerHeight/2).at(-1);if((X[Ze.id]=X[Ze.id]||[]).push([Be,pe.cpu||0]),be>=ae){let ee={};for(let fe in X){let he=X[fe].map(le=>le[0]).sort((le,Ge)=>le-Ge),Te=X[fe].map(le=>le[1]).sort((le,Ge)=>le-Ge);ee[fe]={n:he.length,avg:+(he.reduce((le,Ge)=>le+Ge,0)/he.length).toFixed(1),p50:+he[he.length>>1].toFixed(1),p95:+he[Math.floor(he.length*.95)].toFixed(1),max:+he.at(-1).toFixed(0),cpu:+Te[Te.length>>1].toFixed(1),cpu95:+Te[Math.floor(Te.length*.95)].toFixed(1)}}window.__bench=ee,Ee(ee);return}window.scrollTo(0,be),requestAnimationFrame(Je)};requestAnimationFrame(Je)})})})();})();
