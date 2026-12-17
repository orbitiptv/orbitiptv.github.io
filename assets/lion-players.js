(() => {
  document.addEventListener('click', async event => {
    const button = event.target.closest('[data-lion-copy]');
    if (!button) return;
    const code = button.dataset.lionCopy;
    const status = document.querySelector('.lion-copy-status');
    try {
      await navigator.clipboard.writeText(code);
      status.textContent = `${window.orbitText?.('Copied:') || 'Copied:'} ${code}`;
    } catch {
      status.textContent = `${window.orbitText?.('Select and copy:') || 'Select and copy:'} ${code}`;
    }
  });
})();

(() => {
  if (location.hostname !== 'dzek47.github.io' || !location.pathname.startsWith('/lionottplus/')) return;
  const grid = document.querySelector('#lion-players .lion-player-grid');
  if (!grid || document.getElementById('lion-ott-player-150')) return;
  grid.style.gridTemplateColumns='repeat(auto-fit,minmax(min(100%,320px),1fr))';
  grid.insertAdjacentHTML('afterbegin',"<article class=\"lion-player-card\" id=\"lion-ott-player-150\">\n<div class=\"lion-player-art\"><img src=\"https://lionottplus.dzekcano1972.chatgpt.site/assets/lion-ott-pro.png\" alt=\"Lion OTT\" width=\"480\" height=\"482\" loading=\"lazy\"></div>\n<div class=\"lion-player-body\"><span class=\"eyebrow\">ANDROID APK · 15.4 MB</span><h3 translate=\"no\">Lion OTT Player 1.5.0</h3><p>Download version 1.5.0 for Android.</p>\n<a class=\"primary\" href=\"https://lionottplus.dzekcano1972.chatgpt.site/Lion-OTT-Player-1.5.0.apk\" download=\"Lion-OTT-Player-1.5.0.apk\">Direct download</a>\n<div class=\"lion-player-code\"><button type=\"button\" data-lion-copy=\"https://lionottplus.dzekcano1972.chatgpt.site/Lion-OTT-Player-1.5.0.apk\">Copy URL for Downloader</button></div>\n</div></article>");
})();
