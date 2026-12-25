// Dropdowns: the details grow open under their title while the page glides to them.
const calm = matchMedia('(prefers-reduced-motion: reduce)');
let glide = 0;
for (const stop of ['wheel', 'pointerdown', 'keydown']) addEventListener(stop, () => cancelAnimationFrame(glide), { passive: true });

document.addEventListener('click', (event) => {
    const summary = event.target.closest('summary');
    if (!summary || calm.matches) return;
    event.preventDefault();
    const details = summary.parentNode, panel = summary.nextElementSibling;
    const closing = details.open && !details.classList.contains('closing');
    const from = details.open ? getComputedStyle(panel).height : '0px';
    panel.getAnimations().forEach((a) => a.cancel());
    details.open = true;
    details.classList.toggle('closing', closing);
    const full = panel.offsetHeight;
    const shut = { height: '0px', paddingTop: 0, paddingBottom: 0, opacity: 0 }, open = { height: full + 'px', opacity: 1 };
    const timing = { duration: closing ? 280 : 480, easing: 'cubic-bezier(0.32, 0.72, 0, 1)' };
    panel.style.overflow = 'clip';
    const grow = panel.animate(closing ? [{ height: from }, shut] : [from === '0px' ? shut : { height: from }, open], timing);
    grow.onfinish = () => {
        panel.style.overflow = '';
        if (closing) { details.open = false; details.classList.remove('closing'); }
    };
    cancelAnimationFrame(glide);
    if (closing) return;
    // Glide until all the details show, or until the title reaches the top of the screen.
    const nav = parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop) || 0;
    const title = (summary.querySelector('h3') || summary).getBoundingClientRect().top - nav - 24;
    const rest = panel.getBoundingClientRect().top + full + 40 - innerHeight;
    const far = Math.min(title, rest), start = scrollY, t0 = performance.now();
    if (far <= 0) return;
    const step = (now) => {
        const t = Math.min(1, Math.max(0, now - t0) / 600);
        scrollTo({ top: start + far * (1 - (1 - t) ** 3), behavior: 'instant' });
        if (t < 1) glide = requestAnimationFrame(step);
    };
    glide = requestAnimationFrame(step);
});

// Links to an item, such as #todo, also open it.
const openTarget = (hash) => {
    const details = document.getElementById(hash.slice(1))?.closest('details');
    if (details) details.open = true;
};
openTarget(location.hash);
addEventListener('hashchange', () => openTarget(location.hash));
document.addEventListener('click', (event) => {
    const link = event.target.closest('a[href^="#"]');
    if (!link) return;
    openTarget(link.hash);
    // Only links within the page glide; coming from another page goes straight to the section.
    if (!calm.matches) document.documentElement.style.scrollBehavior = 'smooth';
});

// Marks the section you are in, in the top bar.
const links = [...document.querySelectorAll('.bar nav a[href^="#"]')];
const mark = () => {
    const eye = innerHeight * 0.4, atEnd = scrollY + innerHeight >= document.documentElement.scrollHeight - 2;
    const now = atEnd ? links.at(-1) : links.findLast((a) => document.querySelector(a.hash).getBoundingClientRect().top <= eye);
    for (const a of links) a === now ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current');
};
for (const e of ['scroll', 'resize', 'load']) if (links.length) addEventListener(e, mark, { passive: true });

// The resume opens in a window.
// Without this, or in an older browser, the link downloads the PDF.
const cv = document.getElementById('cv');
document.addEventListener('click', (event) => {
    const link = event.target.closest('[data-cv]');
    if (!link || !cv?.showPopover) return;
    event.preventDefault();
    cv.showPopover();
    cv.querySelector('.sheet').scrollTop = 0;
});

// Safari on iPhone shows a PDF instead of saving it. It does save one that is not labelled as a PDF.
if (/Version\/[\d.]+ (Mobile\/\w+ )?Safari/.test(navigator.userAgent)) cv?.querySelector('[download]').addEventListener('click', async (event) => {
    event.preventDefault();
    const { href, download } = event.currentTarget, pdf = await (await fetch(href)).blob();
    Object.assign(document.createElement('a'), { download, href: URL.createObjectURL(pdf.slice(0, pdf.size, 'application/octet-stream')) }).click();
});

// While a window is open, the keyboard stays in it.
for (const pop of document.querySelectorAll('#cv, #touch')) pop.addEventListener('beforetoggle', (event) => {
    for (const e of document.querySelectorAll('.bar, main, footer')) e.inert = event.newState === 'open';
});

// Another language opens at the section you are in.
document.getElementById('lang')?.addEventListener('click', (event) => {
    const link = event.target.closest('a'), here = links.find((a) => a.hasAttribute('aria-current'));
    if (!link) return;
    link.hash = here ? here.hash : '';
    event.currentTarget.hidePopover();
});

// His name turns into Persian and back.
document.querySelector('.name')?.addEventListener('click', ({ currentTarget: name }) => name.setAttribute('aria-pressed', name.getAttribute('aria-pressed') === 'false'));

// Matsumi's video plays short and silent while you can see it. "Hear her" starts the whole conversation, with the browser's own controls.
const video = document.querySelector('video');
if (video) {
    const whole = video.src, [hear, pause] = video.parentNode.querySelectorAll('button');
    const play = () => video.play().catch(() => {}); // a phone that saves power may refuse
    let still = calm.matches;
    hear.hidden = pause.hidden = video.controls = false;
    Object.assign(video, { src: video.dataset.loop, loop: true, muted: true });
    const seen = new IntersectionObserver(([{ isIntersecting }]) => isIntersecting && !still ? play() : video.pause());
    seen.observe(video);
    video.onplay = video.onpause = () => pause.setAttribute('aria-pressed', video.paused);
    pause.onclick = () => (still = !video.paused) ? video.pause() : play();
    hear.onclick = () => {
        seen.disconnect();
        hear.hidden = pause.hidden = true;
        Object.assign(video, { src: whole, loop: false, muted: false, controls: true });
        video.focus({ preventScroll: true });
        video.scrollIntoView({ block: 'center', behavior: calm.matches ? 'auto' : 'smooth' });
        // The lights are out while she talks. Pausing, scrolling away, Escape or pressing beside her brings them back.
        const dark = (on) => document.body.classList.toggle('dark', on);
        video.onplay = () => dark(true);
        video.onpause = () => video.seeking || dark(false);
        new IntersectionObserver(([{ isIntersecting }]) => isIntersecting || dark(false), { threshold: 0.3 }).observe(video);
        document.addEventListener('keydown', (event) => event.key === 'Escape' && dark(false));
        for (const e of ['pointerdown', 'focusin']) document.addEventListener(e, (event) => event.target === video || dark(false));
        play();
    };
}
