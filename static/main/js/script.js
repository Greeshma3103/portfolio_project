(() => {
    const loader = document.querySelector(".page-loader");
    const hideLoader = () => window.setTimeout(() => loader?.classList.add("is-hidden"), 180);
    if (document.readyState === "complete") hideLoader();
    else window.addEventListener("load", hideLoader, { once: true });

    const header = document.querySelector(".site-header");
    const menuToggle = document.querySelector(".menu-toggle");
    const navLinks = document.querySelector(".nav-links");
    const updateHeader = () => header?.classList.toggle("is-scrolled", window.scrollY > 18);
    updateHeader();
    window.addEventListener("scroll", updateHeader, { passive: true });

    const closeMenu = () => {
        menuToggle?.setAttribute("aria-expanded", "false");
        navLinks?.classList.remove("is-open");
    };
    menuToggle?.addEventListener("click", () => {
        const isOpen = menuToggle.getAttribute("aria-expanded") === "true";
        menuToggle.setAttribute("aria-expanded", String(!isOpen));
        navLinks?.classList.toggle("is-open", !isOpen);
    });
    navLinks?.querySelectorAll("a").forEach((link) => link.addEventListener("click", closeMenu));
    document.addEventListener("keydown", (event) => {
        if (event.key === "Escape") closeMenu();
    });

    const revealItems = document.querySelectorAll(".reveal");
    if ("IntersectionObserver" in window) {
        const revealObserver = new IntersectionObserver((entries, observer) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    entry.target.classList.add("is-visible");
                    observer.unobserve(entry.target);
                }
            });
        }, { threshold: 0.12, rootMargin: "0px 0px -35px 0px" });
        revealItems.forEach((item) => revealObserver.observe(item));
    } else {
        revealItems.forEach((item) => item.classList.add("is-visible"));
    }

    const typedRole = document.querySelector(".typed-role");
    if (typedRole && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
        const roles = (typedRole.dataset.roles || "").split(",").filter(Boolean);
        let roleIndex = 0;
        let characterIndex = roles[0]?.length || 0;
        let deleting = false;
        const typeNext = () => {
            const currentRole = roles[roleIndex];
            if (!currentRole) return;
            characterIndex += deleting ? -1 : 1;
            typedRole.textContent = currentRole.slice(0, characterIndex);
            let delay = deleting ? 38 : 68;
            if (!deleting && characterIndex === currentRole.length) {
                deleting = true;
                delay = 1450;
            } else if (deleting && characterIndex === 0) {
                deleting = false;
                roleIndex = (roleIndex + 1) % roles.length;
                delay = 260;
            }
            window.setTimeout(typeNext, delay);
        };
        window.setTimeout(typeNext, 1800);
    }

    document.querySelectorAll(".toast-message button").forEach((button) => {
        button.addEventListener("click", () => button.closest(".toast-message")?.remove());
    });
    window.setTimeout(() => {
        document.querySelectorAll(".toast-message").forEach((toast) => toast.remove());
    }, 7000);

    const pageSections = document.querySelectorAll("main section[id]");
    const homeNavLinks = document.querySelectorAll('.nav-links a[href*="#"]');
    if ("IntersectionObserver" in window && pageSections.length && homeNavLinks.length) {
        const navObserver = new IntersectionObserver((entries) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    homeNavLinks.forEach((link) => {
                        const active = new URL(link.href).hash === `#${entry.target.id}`;
                        link.classList.toggle("is-active", active);
                    });
                }
            });
        }, { rootMargin: "-30% 0px -60% 0px" });
        pageSections.forEach((section) => navObserver.observe(section));
    }
})();
