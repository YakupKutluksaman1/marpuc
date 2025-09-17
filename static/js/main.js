// Marpuçzade Kafe Bar - Main JavaScript

document.addEventListener('DOMContentLoaded', function () {
    // Mobile menu toggle functionality (future enhancement)
    console.log('Marpuçzade Kafe Bar web sitesi yüklendi');

    // Smooth scrolling for anchor links
    const links = document.querySelectorAll('a[href^="#"]');
    links.forEach(link => {
        link.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth'
                });
            }
        });
    });

    // One-screen snap scroll between hero and home-menu on homepage
    const hero = document.getElementById('hero');
    const homeMenu = document.getElementById('home-menu');
    if (hero && homeMenu) {
        let scrolling = false;
        let lastTouchY = null;
        const SNAP_MARGIN = 50; // px

        function toMenu() {
            if (scrolling) return;
            scrolling = true;
            homeMenu.scrollIntoView({ behavior: 'smooth' });
            // Ensure reveal elements are shown when we snap to menu
            const toReveal = homeMenu.querySelectorAll('.menu-category-row, .product-item-inline, .hookah-category');
            toReveal.forEach(el => el.classList.add('in-view'));
            setTimeout(() => { scrolling = false; }, 600);
        }
        function toHero() {
            if (scrolling) return;
            scrolling = true;
            hero.scrollIntoView({ behavior: 'smooth' });
            setTimeout(() => { scrolling = false; }, 600);
        }

        function onWheel(e) {
            if (scrolling) return;
            const heroHeight = window.innerHeight; // hero is 100vh
            const y = window.scrollY || document.documentElement.scrollTop || 0;
            const atTop = y <= SNAP_MARGIN;
            const atMenuZone = y >= (heroHeight - SNAP_MARGIN);
            if (e.deltaY > 0 && atTop) {
                toMenu();
            } else if (e.deltaY < 0 && atMenuZone) {
                toHero();
            }
        }

        function onTouchStart(e) {
            if (!e.touches || !e.touches.length) return;
            lastTouchY = e.touches[0].clientY;
        }
        function onTouchMove(e) {
            if (lastTouchY === null) return;
            const dy = lastTouchY - e.touches[0].clientY;
            const heroHeight = window.innerHeight;
            const y = window.scrollY || document.documentElement.scrollTop || 0;
            const atTop = y <= SNAP_MARGIN;
            const atMenuZone = y >= (heroHeight - SNAP_MARGIN);
            if (dy > 10 && atTop) {
                toMenu();
                lastTouchY = null;
            } else if (dy < -10 && atMenuZone) {
                toHero();
                lastTouchY = null;
            }
        }

        window.addEventListener('wheel', onWheel, { passive: true });
        window.addEventListener('touchstart', onTouchStart, { passive: true });
        window.addEventListener('touchmove', onTouchMove, { passive: true });
    }

    // Reveal-on-scroll for menu items
    const revealEls = document.querySelectorAll('.menu-category-row, .product-item-inline, .hookah-category');
    if (revealEls.length) {
        const io = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('in-view');
                    io.unobserve(entry.target);
                }
            });
        }, { root: null, rootMargin: '0px 0px -10% 0px', threshold: 0.1 });
        revealEls.forEach(el => io.observe(el));
    }
});
