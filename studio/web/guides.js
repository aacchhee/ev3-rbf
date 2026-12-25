'use strict';
document.getElementById('guides').onclick = () => {
  if (window.browserStudio) {
    const params = new URLSearchParams({view:'guides',lang:language});
    window.open('../?'+params,'_blank','noopener');
  } else send('guide',{language}).catch(e=>status(e.message,true));
};
