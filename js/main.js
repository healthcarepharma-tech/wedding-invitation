/* Faroza & Abusaeed — digital wedding invitation */
document.addEventListener('DOMContentLoaded', () => {
  'use strict';

  /* ---------- Invitation data (what the builder fills in) ---------- */
  const INVITE = {
    brideName: 'Faroza Zareen',
    groomName: 'Abusaeed',
    nameOrder: 'bride-first', // 'bride-first' | 'groom-first'
    eventTitle: '', // optional event name; leave empty to show only the names
    hero: {
      translation: 'In the Name of Allah, the Most Merciful',
      blessing: 'By the Grace and Blessings of Allah (SWT),',
      request: 'We request the honour of your presence and duas on the joyous occasion of the marriage of',
      dua: 'May Allah unite us in goodness and grant us a life filled with Sakinah, Mawaddah and Rahmah.'
    },
    start: '2027-05-23T11:00:00+05:30',
    durationHours: 3,
    timeZone: 'Asia/Kolkata',
    hijriDate: '', // leave empty to compute it from `start`
    dayTitle: 'Nikah Day',
    events: [
      { name: 'Nikah Ceremony', note: 'A blessed beginning, with the grace of Allah (SWT).' }
    ],
    venueHeading: 'Join Us Here',
    venueName: 'Hande Lawns', // shown under the venue heading
    venueAddress: 'FW4H+494, Nyati Estate Rd, Autadwadi Handewadi, Nyati County, Mohammed Wadi, Pune, Maharashtra 412308',
    venueMapsUrl: 'https://www.google.com/maps/place/Hande+Lawns/@18.4544706,73.9265785,15.48z/data=!4m6!3m5!1s0x3bc2ea2f503c2b75:0xff00e44aa3528dda!8m2!3d18.454356!4d73.9296164!16s%2Fg%2F11cnx6zq17',
    message: 'With hearts filled with gratitude and love, we invite you to share in our joy as we begin our lifelong journey together.',
    closingTitle: 'Jazakumullahu Khairan',
    closingMessage: 'May Allah reward you for your presence and heartfelt duas. May He fill this joyous occasion with endless barakah, happiness and blessings.',
    closingSignoff: 'With Love & Gratitude',
    closingFamilies: 'Together with our families',
    verse: {
      arabic: 'وَمِنْ آيَاتِهِ أَنْ خَلَقَ لَكُم مِّنْ أَنفُسِكُمْ أَزْوَاجًا لِّتَسْكُنُوا إِلَيْهَا وَجَعَلَ بَيْنَكُم مَّوَدَّةً وَرَحْمَةً',
      translation: 'And of His signs is that He created for you from yourselves mates that you may find tranquillity in them; and He placed between you affection and mercy.',
      reference: 'Sūrah Ar-Rūm · 30:21'
    },
    theme: 'rose-blush', // 'rose-blush' | 'burgundy-wine' | 'royal-purple' | 'lavender-mist' | 'powder-blue' | 'sage-garden' | 'peach-champagne'
    themePicker: true, // show the palette button so guests can switch the colour
    wishesEnabled: true,
    wishEndpoint: 'https://script.google.com/macros/s/AKfycbxMbzos5p6ZYVMPvtuibaFIzB9W91-FjoJ8rgyDzQMqW_bLSy3_K0a0gkqxzhodj3Bb/exec' // Google Sheet webhook; empty = keep wishes in this browser
  };

  const OPEN_TIMINGS = { CARD_OUT: 1000, FADE: 2900, MOUNT: 3200, REVEAL: 90, LEAVE: 900 };
  const HIJRI_MONTHS = ['Muharram', 'Safar', "Rabi' al-Awwal", "Rabi' al-Thani", "Jumada al-Awwal", "Jumada al-Thani",
    'Rajab', "Sha'ban", 'Ramadan', 'Shawwal', "Dhu al-Qi'dah", "Dhu al-Hijjah"];
  const WISH_STORAGE_KEY = 'farozaAbusaeedWishes';
  const THEME_STORAGE_KEY = 'farozaAbusaeedTheme';
  const DEFAULT_THEME = 'rose-blush';
  const THEMES = [DEFAULT_THEME, 'burgundy-wine', 'royal-purple', 'lavender-mist', 'powder-blue', 'sage-garden', 'peach-champagne'];

  const root = document.getElementById('faroza-abusaeed-root');
  const cover = document.getElementById('cover');
  const envelope = document.getElementById('envelope');
  const invitation = document.getElementById('invitation');
  const scroller = document.getElementById('scroller');
  const audio = document.getElementById('bg-music');
  const musicBtn = document.getElementById('music-btn');

  if (!root || !cover || !envelope || !invitation || !scroller) {
    return;
  }

  /* ---------- Theme colour ----------
     A theme is only a data-theme attribute on the root; CSS animates every colour and image
     from it (see "Theme" in style.css), so nothing is re-rendered or reloaded. */
  const themePicker = document.getElementById('theme-picker');
  const themeBtn = document.getElementById('theme-btn');
  const themeMenu = document.getElementById('theme-menu');
  const themeSwatches = root.querySelectorAll('[data-theme-value]');

  const applyTheme = (name) => {
    if (name === DEFAULT_THEME) {
      root.removeAttribute('data-theme');
    } else {
      root.setAttribute('data-theme', name);
    }
    themeSwatches.forEach((swatch) => {
      swatch.setAttribute('aria-pressed', String(swatch.getAttribute('data-theme-value') === name));
    });
  };

  const readStoredTheme = () => {
    try {
      return window.localStorage.getItem(THEME_STORAGE_KEY);
    } catch (err) {
      return null;
    }
  };

  const storeTheme = (name) => {
    try {
      window.localStorage.setItem(THEME_STORAGE_KEY, name);
    } catch (err) {
      /* storage blocked (private mode): the theme still applies for this visit */
    }
  };

  const urlTheme = new URLSearchParams(window.location.search).get('theme');
  const storedTheme = INVITE.themePicker ? readStoredTheme() : null;
  const startTheme = [urlTheme, storedTheme, INVITE.theme].find((name) => name && THEMES.includes(name)) || DEFAULT_THEME;
  applyTheme(startTheme);
  /* first paint uses the theme as is; from the next frame on, changes glide */
  window.requestAnimationFrame(() => {
    window.requestAnimationFrame(() => root.classList.remove('is-theme-instant'));
  });

  const setThemeMenu = (open) => {
    if (!themeBtn || !themeMenu) {
      return;
    }
    themeMenu.hidden = !open;
    themeBtn.setAttribute('aria-expanded', String(open));
  };

  if (themePicker && !INVITE.themePicker) {
    themePicker.remove();
  } else if (themePicker && themeBtn && themeMenu) {
    themeBtn.addEventListener('click', (event) => {
      event.stopPropagation();
      setThemeMenu(themeMenu.hidden);
    });
    themeSwatches.forEach((swatch) => {
      swatch.addEventListener('click', () => {
        const name = swatch.getAttribute('data-theme-value');
        if (name && THEMES.includes(name)) {
          applyTheme(name);
          storeTheme(name);
        }
      });
    });
    document.addEventListener('click', (event) => {
      if (!themeMenu.hidden && !themePicker.contains(event.target)) {
        setThemeMenu(false);
      }
    });
    document.addEventListener('keydown', (event) => {
      if (event.key === 'Escape' && !themeMenu.hidden) {
        setThemeMenu(false);
        themeBtn.focus();
      }
    });
  }

  const startDate = new Date(INVITE.start);
  const endDate = new Date(startDate.getTime() + INVITE.durationHours * 3600000);
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  let openTimers = [];
  let isOpening = false;
  let countdownId = 0;
  let revealObserver = null;
  let statusTimerId = 0;

  /* ---------- Names, dates, text ---------- */
  const names = INVITE.nameOrder === 'groom-first'
    ? [INVITE.groomName, INVITE.brideName]
    : [INVITE.brideName, INVITE.groomName];
  const coupleText = `${names[0]} & ${names[1]}`;

  const formatDate = (options) => new Intl.DateTimeFormat('en-GB', { timeZone: INVITE.timeZone, ...options }).format(startDate);

  const computeHijri = () => {
    if (INVITE.hijriDate) {
      return INVITE.hijriDate;
    }
    try {
      const parts = new Intl.DateTimeFormat('en-u-ca-islamic-umalqura-nu-latn', {
        timeZone: INVITE.timeZone, day: 'numeric', month: 'numeric', year: 'numeric'
      }).formatToParts(startDate);
      const pick = (type) => {
        const part = parts.find((p) => p.type === type);
        return part ? parseInt(part.value, 10) : NaN;
      };
      const day = pick('day');
      const month = pick('month');
      const year = pick('year');
      if (Number.isNaN(day) || Number.isNaN(month) || Number.isNaN(year)) {
        return '';
      }
      return `${day} ${HIJRI_MONTHS[month - 1]} ${year} AH`;
    } catch (err) {
      return '';
    }
  };

  const bindings = {
    couple: coupleText,
    first: names[0],
    second: names[1],
    ampSecond: `& ${names[1]}`,
    heroTranslation: INVITE.hero.translation,
    heroBlessing: INVITE.hero.blessing,
    heroRequest: INVITE.hero.request,
    heroDua: INVITE.hero.dua,
    dayTitle: INVITE.dayTitle,
    dateShort: formatDate({ day: 'numeric', month: 'long', year: 'numeric' }).toUpperCase(),
    dateLong: formatDate({ weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' })
      .replace(/^(\w+)\s/, '$1, '),
    hijri: computeHijri(),
    venueHeading: INVITE.venueHeading,
    venueName: INVITE.venueName,
    message: INVITE.message,
    closingTitle: INVITE.closingTitle,
    closingMessage: INVITE.closingMessage,
    closingSignoff: INVITE.closingSignoff,
    closingFamilies: INVITE.closingFamilies,
    verseArabic: INVITE.verse.arabic,
    verseTranslation: `“${INVITE.verse.translation}”`,
    verseReference: INVITE.verse.reference
  };

  const boundEls = root.querySelectorAll('[data-bind]');
  boundEls.forEach((el) => {
    const key = el.getAttribute('data-bind');
    if (key && Object.prototype.hasOwnProperty.call(bindings, key)) {
      el.textContent = bindings[key];
    }
  });

  envelope.setAttribute('aria-label', `Open the wedding invitation of ${coupleText}`);

  /* Long names: step the card line down a size (by class) until it fits inside the card's gold border */
  const cardNames = root.querySelector('.envelope__names');
  const cardEl = root.querySelector('.envelope__card');
  const fitCardNames = () => {
    if (!cardNames || !cardEl) {
      return;
    }
    const available = cardEl.clientWidth - 28;
    cardNames.classList.remove('envelope__names--sm', 'envelope__names--xs');
    if (available <= 0 || cardNames.scrollWidth <= available) {
      return;
    }
    cardNames.classList.add('envelope__names--sm');
    if (cardNames.scrollWidth > available) {
      cardNames.classList.remove('envelope__names--sm');
      cardNames.classList.add('envelope__names--xs');
    }
  };
  fitCardNames();
  if (document.fonts && document.fonts.ready) {
    document.fonts.ready.then(fitCardNames);
  }
  window.addEventListener('resize', fitCardNames);
  document.title = [coupleText, INVITE.eventTitle].filter(Boolean).join(' · ');

  const eventsWrap = document.getElementById('events');
  if (eventsWrap) {
    const frag = document.createDocumentFragment();
    INVITE.events.forEach((ev) => {
      const item = document.createElement('div');
      item.className = 'day__event-item';
      const h3 = document.createElement('h3');
      h3.className = 'day__event';
      h3.textContent = ev.name;
      item.appendChild(h3);
      if (ev.note) {
        const note = document.createElement('p');
        note.className = 'day__event-note';
        note.textContent = ev.note;
        item.appendChild(note);
      }
      frag.appendChild(item);
    });
    eventsWrap.replaceChildren(frag);
  }

  const wishesSection = document.getElementById('wishes-section');
  if (wishesSection && !INVITE.wishesEnabled) {
    wishesSection.remove();
  }

  /* ---------- Venue & calendar links ---------- */
  const toCalStamp = (d) => d.toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, '');
  const calTitle = [INVITE.eventTitle, coupleText].filter(Boolean).join(' · ');

  /* calendar location: name + full address, so calendar apps find the right place */
  const venueLocation = [INVITE.venueName, INVITE.venueAddress].filter(Boolean).join(', ');

  const directionsLink = document.getElementById('btn-directions');
  if (directionsLink) {
    directionsLink.href = INVITE.venueMapsUrl.startsWith('https://')
      ? INVITE.venueMapsUrl
      : `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(INVITE.venueName)}`;
  }

  const gcalLink = document.getElementById('btn-gcal');
  if (gcalLink) {
    const params = [
      'action=TEMPLATE',
      `text=${encodeURIComponent(calTitle)}`,
      `dates=${toCalStamp(startDate)}/${toCalStamp(endDate)}`,
      `location=${encodeURIComponent(venueLocation)}`,
      `details=${encodeURIComponent(INVITE.message)}`
    ];
    gcalLink.href = `https://calendar.google.com/calendar/render?${params.join('&')}`;
  }

  const icsEscape = (text) => text.replace(/\\/g, '\\\\').replace(/([,;])/g, '\\$1').replace(/\n/g, '\\n');

  const downloadIcs = () => {
    const lines = [
      'BEGIN:VCALENDAR',
      'VERSION:2.0',
      'PRODID:-//Faroza and Abusaeed//Invitation//EN',
      'CALSCALE:GREGORIAN',
      'METHOD:PUBLISH',
      'BEGIN:VEVENT',
      `UID:${toCalStamp(startDate)}-${names.join('-').replace(/\s+/g, '').toLowerCase()}@faroza-abusaeed`,
      `DTSTAMP:${toCalStamp(new Date())}`,
      `DTSTART:${toCalStamp(startDate)}`,
      `DTEND:${toCalStamp(endDate)}`,
      `SUMMARY:${icsEscape(calTitle)}`,
      `LOCATION:${icsEscape(venueLocation)}`,
      `DESCRIPTION:${icsEscape(INVITE.message)}`,
      'END:VEVENT',
      'END:VCALENDAR'
    ];
    const blob = new Blob([lines.join('\r\n')], { type: 'text/calendar;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = `${names.join('-').replace(/\s+/g, '-').toLowerCase()}-wedding.ics`;
    link.rel = 'noopener';
    document.body.appendChild(link);
    link.click();
    link.remove();
    window.setTimeout(() => URL.revokeObjectURL(url), 1000);
  };

  const icalBtn = document.getElementById('btn-ical');
  if (icalBtn) {
    icalBtn.addEventListener('click', downloadIcs);
  }

  /* ---------- Music ---------- */
  // On this computer only (localhost), play the reference track kept in the git-ignored
  // audio/local-only/ folder, for learning. The published site keeps the soft-piano loop,
  // and so does a local copy without that file.
  const LOCAL_ONLY_MUSIC = 'audio/local-only/a-thousand-years-piano.mp3';
  if (audio && ['localhost', '127.0.0.1', '[::1]'].includes(window.location.hostname)) {
    fetch(LOCAL_ONLY_MUSIC, { method: 'HEAD' })
      .then((response) => {
        // switch only if the file is there and the music has not started yet
        if (response.ok && audio.paused && audio.currentTime === 0) {
          audio.setAttribute('src', LOCAL_ONLY_MUSIC);
        }
      })
      .catch(() => {});
  }

  // The whole soft-piano track plays and loops (it is composed to loop seamlessly).
  // For a track where only one part should play, set e.g. { START: 23, END: 84 } (seconds).
  const MUSIC_CLIP = { START: 0, END: Infinity };

  const keepInClip = () => {
    if (!audio) {
      return;
    }
    if (audio.currentTime < MUSIC_CLIP.START || audio.currentTime >= MUSIC_CLIP.END) {
      audio.currentTime = MUSIC_CLIP.START;
    }
  };

  const setMusicUi = (playing) => {
    if (!musicBtn) {
      return;
    }
    musicBtn.classList.toggle('is-paused', !playing);
    musicBtn.setAttribute('aria-label', playing ? 'Mute music' : 'Play music');
  };

  // After the envelope tap the music waits a moment, then fades in.
  const MUSIC_INTRO = { DELAY: 1000, FADE: 2000, STEP: 50 };
  let musicDelayTimer = 0;
  let musicFadeTimer = 0;

  const stopMusicIntro = () => {
    window.clearTimeout(musicDelayTimer);
    window.clearInterval(musicFadeTimer);
    musicDelayTimer = 0;
    musicFadeTimer = 0;
  };

  const startAudio = () => {
    keepInClip();
    const attempt = audio.play();
    if (attempt && typeof attempt.catch === 'function') {
      attempt.catch(() => {
        stopMusicIntro();
        setMusicUi(false);
      });
    }
  };

  const fadeInMusic = () => {
    const fadeStart = Date.now();
    audio.volume = 0;
    audio.muted = false;
    musicFadeTimer = window.setInterval(() => {
      const progress = Math.min((Date.now() - fadeStart) / MUSIC_INTRO.FADE, 1);
      audio.volume = progress;
      if (progress >= 1) {
        window.clearInterval(musicFadeTimer);
        musicFadeTimer = 0;
      }
    }, MUSIC_INTRO.STEP);
  };

  const playMusic = () => {
    if (!audio) {
      return;
    }
    stopMusicIntro();
    audio.muted = false;
    audio.volume = 1;
    startAudio();
  };

  // Phones only allow audio to start inside the tap, so it starts muted there
  // and becomes audible (from MUSIC_CLIP.START) after the delay.
  const playMusicSoftly = () => {
    if (!audio) {
      return;
    }
    stopMusicIntro();
    audio.muted = true;
    startAudio();
    musicDelayTimer = window.setTimeout(() => {
      musicDelayTimer = 0;
      if (audio.paused) {
        return;
      }
      audio.currentTime = MUSIC_CLIP.START;
      fadeInMusic();
    }, MUSIC_INTRO.DELAY);
  };

  if (audio) {
    audio.addEventListener('play', () => setMusicUi(true));
    audio.addEventListener('pause', () => setMusicUi(false));
    audio.addEventListener('loadedmetadata', keepInClip);
    audio.addEventListener('timeupdate', keepInClip);
  }

  if (musicBtn) {
    musicBtn.addEventListener('click', () => {
      if (!audio) {
        return;
      }
      if (audio.paused) {
        playMusic();
      } else {
        stopMusicIntro();
        audio.pause();
      }
    });
  }

  /* ---------- Scroll reveal (once) ---------- */
  const revealEls = scroller.querySelectorAll('.reveal');

  const startReveal = () => {
    if (revealObserver) {
      revealObserver.disconnect();
    }
    if (!('IntersectionObserver' in window)) {
      revealEls.forEach((el) => el.classList.add('is-shown'));
      return;
    }
    revealObserver = new IntersectionObserver((entries, observer) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-shown');
          observer.unobserve(entry.target);
        }
      });
    }, { root: scroller, threshold: 0.1 });
    revealEls.forEach((el) => revealObserver.observe(el));
  };

  /* ---------- "Swipe up" hint on the first slide ---------- */
  const scrollHint = document.getElementById('scroll-hint');
  if (scrollHint) {
    const heroScreen = scrollHint.closest('.screen');
    const nextSlide = heroScreen && heroScreen.nextElementSibling;
    scrollHint.addEventListener('click', () => {
      if (nextSlide) {
        nextSlide.scrollIntoView({ block: 'center' });
      }
    });
    const updateScrollHint = () => {
      scrollHint.classList.toggle('is-hidden', scroller.scrollTop > 40);
    };
    scroller.addEventListener('scroll', updateScrollHint, { passive: true });
    updateScrollHint();
  }

  /* ---------- Countdown ---------- */
  const cdEls = {
    days: document.getElementById('cd-days'),
    hours: document.getElementById('cd-hours'),
    minutes: document.getElementById('cd-minutes'),
    seconds: document.getElementById('cd-seconds')
  };
  const pad = (n) => String(n).padStart(2, '0');

  const tick = () => {
    const diff = Math.max(0, startDate.getTime() - Date.now());
    const total = Math.floor(diff / 1000);
    const values = {
      days: Math.floor(total / 86400),
      hours: Math.floor((total % 86400) / 3600),
      minutes: Math.floor((total % 3600) / 60),
      seconds: total % 60
    };
    Object.keys(values).forEach((key) => {
      const el = cdEls[key];
      if (el) {
        el.textContent = pad(values[key]);
      }
    });
    if (diff === 0 && countdownId) {
      window.clearInterval(countdownId);
      countdownId = 0;
    }
  };

  const startCountdown = () => {
    if (countdownId) {
      window.clearInterval(countdownId);
    }
    tick();
    countdownId = window.setInterval(tick, 1000);
  };

  /* ---------- Opening sequence ---------- */
  const clearOpenTimers = () => {
    openTimers.forEach((id) => window.clearTimeout(id));
    openTimers = [];
  };

  /* Jump to the first slide instantly. The scroller scrolls smoothly, so a plain scrollTop = 0
     would animate up from the last slide and get caught on a snap-stop band on the way. */
  const resetScroll = () => {
    scroller.classList.add('is-instant-scroll');
    scroller.scrollTop = 0;
    window.requestAnimationFrame(() => scroller.classList.remove('is-instant-scroll'));
  };

  /* The invitation appears under the envelope screen, which then fades away over it
     (a crossfade instead of a hard cut), while the first slide's text rises in. */
  const mountInvitation = () => {
    invitation.hidden = false;
    root.classList.add('is-open');
    resetScroll();
    startCountdown();
    openTimers.push(window.setTimeout(startReveal, OPEN_TIMINGS.REVEAL));
    if (reducedMotion) {
      cover.hidden = true;
      return;
    }
    cover.classList.add('is-leaving');
    openTimers.push(window.setTimeout(() => {
      cover.hidden = true;
    }, OPEN_TIMINGS.LEAVE));
  };

  const openEnvelope = () => {
    if (isOpening) {
      return;
    }
    isOpening = true;
    playMusicSoftly();
    cover.classList.add('is-opening');
    if (reducedMotion) {
      mountInvitation();
      return;
    }
    openTimers.push(window.setTimeout(() => cover.classList.add('is-card-out'), OPEN_TIMINGS.CARD_OUT));
    openTimers.push(window.setTimeout(() => cover.classList.add('is-fading'), OPEN_TIMINGS.FADE));
    openTimers.push(window.setTimeout(mountInvitation, OPEN_TIMINGS.MOUNT));
  };

  envelope.addEventListener('click', openEnvelope);

  /* ---------- Replay ---------- */
  const replayBtn = document.getElementById('btn-replay');
  if (replayBtn) {
    replayBtn.addEventListener('click', () => {
      clearOpenTimers();
      if (revealObserver) {
        revealObserver.disconnect();
      }
      if (countdownId) {
        window.clearInterval(countdownId);
        countdownId = 0;
      }
      if (audio) {
        stopMusicIntro();
        audio.pause();
        audio.currentTime = MUSIC_CLIP.START;
      }
      revealEls.forEach((el) => el.classList.remove('is-shown'));
      resetScroll();
      invitation.hidden = true;
      root.classList.remove('is-open');
      cover.classList.remove('is-opening', 'is-card-out', 'is-fading', 'is-leaving');
      cover.hidden = false;
      isOpening = false;
      envelope.focus({ preventScroll: true });
    });
  }

  /* ---------- Status helper ---------- */
  const showStatus = (el, text) => {
    if (!el) {
      return;
    }
    el.textContent = text;
    if (statusTimerId) {
      window.clearTimeout(statusTimerId);
    }
    statusTimerId = window.setTimeout(() => {
      el.textContent = '';
      statusTimerId = 0;
    }, 4000);
  };

  /* ---------- Share ---------- */
  const shareBtn = document.getElementById('btn-share');
  const shareStatus = document.getElementById('share-status');
  if (shareBtn) {
    shareBtn.addEventListener('click', () => {
      const data = {
        title: [INVITE.eventTitle, coupleText].filter(Boolean).join(' · '),
        text: `You are invited to the ${INVITE.eventTitle || 'wedding'} of ${coupleText}.`,
        url: window.location.href
      };
      if (navigator.share) {
        navigator.share(data).catch(() => {});
        return;
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(data.url)
          .then(() => showStatus(shareStatus, 'Invitation link copied.'))
          .catch(() => showStatus(shareStatus, data.url));
        return;
      }
      showStatus(shareStatus, data.url);
    });
  }

  /* ---------- Wishes ---------- */
  const wishForm = document.getElementById('wish-form');
  const wishStatus = document.getElementById('wish-status');

  const saveWishLocally = (wish) => {
    let list = [];
    try {
      const raw = window.localStorage.getItem(WISH_STORAGE_KEY);
      list = raw ? JSON.parse(raw) : [];
    } catch (err) {
      list = [];
    }
    list.push(wish);
    window.localStorage.setItem(WISH_STORAGE_KEY, JSON.stringify(list));
  };

  if (wishForm) {
    const nameField = wishForm.querySelector('[name="name"]');
    const wishField = wishForm.querySelector('[name="wish"]');
    const submitBtn = wishForm.querySelector('[type="submit"]');

    wishForm.addEventListener('submit', (e) => {
      e.preventDefault();
      if (!nameField || !wishField || !submitBtn || !wishStatus) {
        return;
      }
      const name = nameField.value.trim();
      const text = wishField.value.trim();
      if (!name || !text) {
        wishStatus.textContent = 'Please write your name and your wish.';
        (name ? wishField : nameField).focus();
        return;
      }
      const wish = { name, wish: text, createdAt: new Date().toISOString() };
      submitBtn.disabled = true;
      wishStatus.textContent = '';

      const done = (ok) => {
        submitBtn.disabled = false;
        if (ok) {
          wishForm.reset();
          wishStatus.textContent = 'Thank you! Your wish has been sent.';
        } else {
          wishStatus.textContent = 'Sorry, your wish could not be sent. Please try again.';
        }
      };

      if (INVITE.wishEndpoint) {
        // Same request as the working Sheet snippet: plain-text JSON with name + wish.
        const formData = { name: wish.name, wish: wish.wish };
        fetch(INVITE.wishEndpoint, {
          method: 'POST',
          headers: { 'Content-Type': 'text/plain;charset=utf-8' },
          body: JSON.stringify(formData)
        })
          .then((response) => response.json())
          .then((result) => done(Boolean(result) && result.status === 'success'))
          .catch(() => done(false));
        return;
      }
      try {
        saveWishLocally(wish);
        done(true);
      } catch (err) {
        done(false);
      }
    });
  }

  setMusicUi(false);
});
