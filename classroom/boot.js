'use strict';
window.addEventListener('DOMContentLoaded', () => {
  const tabs = document.querySelector('.panel-tabset .nav-tabs');
  if (tabs) new ResizeObserver(() => {
    document.documentElement.style.setProperty('--tabs', tabs.getBoundingClientRect().bottom+window.scrollY+'px');
  }).observe(document.body);
  // CTM registers the service worker that also caches the editor.
});
