import {hands} from './work.js'; const h=hands((m,t)=>postMessage(m,t||[])); onmessage=e=>h(e.data);
