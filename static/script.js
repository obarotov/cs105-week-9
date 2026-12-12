(function () {
  'use strict';

  var links = document.querySelectorAll('a[href^="http"]');

  for (var i = 0; i < links.length; i++) {
    if (links[i].hostname !== window.location.hostname) {
      links[i].target = '_blank';
      links[i].rel = 'noopener noreferrer';
    }
  }
})();
