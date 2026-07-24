/* ================================================================
   KDPIXCEL - Premium College Management System
   Main JavaScript - Interactivity & Enhanced UX
   ================================================================ */

(function() {
    'use strict';

    // ----- Initialize AOS Animations -----
    if (window.AOS) {
        AOS.init({
            duration: 700,
            once: true,
            offset: 60,
            easing: 'ease-out-cubic',
            disable: window.innerWidth < 640 ? 'mobile' : false
        });
    }

    // ----- Mobile Nav Toggle -----
    const navToggle = document.getElementById('nav-toggle');
    const siteNav = document.getElementById('site-nav');
    if (navToggle && siteNav) {
        navToggle.addEventListener('click', () => {
            siteNav.classList.toggle('open');
            navToggle.classList.toggle('active');
        });

        // Close nav on link click
        siteNav.querySelectorAll('a').forEach(link => {
            link.addEventListener('click', () => {
                siteNav.classList.remove('open');
                navToggle.classList.remove('active');
            });
        });
    }

    // ----- Theme Toggle (Dark / Light Mode) -----
    const themeToggle = document.getElementById('theme-toggle');
    function setTheme(theme) {
        document.body.dataset.theme = theme;
        localStorage.setItem('kdpixcel-theme', theme);
        if (themeToggle) {
            themeToggle.innerHTML = theme === 'dark'
                ? '<i class="fa-solid fa-sun"></i>'
                : '<i class="fa-solid fa-moon"></i>';
        }
    }

    // Load saved theme
    const savedTheme = localStorage.getItem('kdpixcel-theme') || 'light';
    setTheme(savedTheme);

    if (themeToggle) {
        themeToggle.addEventListener('click', () => {
            const current = document.body.dataset.theme;
            setTheme(current === 'dark' ? 'light' : 'dark');
            showToast({
                message: current === 'dark' ? '☀️ Switched to Light Mode' : '🌙 Switched to Dark Mode',
                type: 'info'
            });
        });
    }

    // ----- Loading Spinner -----
    const loader = document.getElementById('loader-overlay');
    window.addEventListener('load', () => {
        if (loader) {
            loader.classList.add('show');
            setTimeout(() => loader.classList.remove('show'), 500);
        }
    });

    // Show loader on page navigation links (non-external)
    document.querySelectorAll('a:not([target="_blank"]):not([href^="#"]):not([href^="mailto"]):not([href^="tel"])').forEach(link => {
        link.addEventListener('click', () => {
            if (loader && !link.classList.contains('no-loader')) {
                loader.classList.add('show');
            }
        });
    });

    // ----- Back to Top Button -----
    const backToTop = document.getElementById('back-to-top');
    window.addEventListener('scroll', () => {
        if (!backToTop) return;
        backToTop.classList.toggle('visible', window.scrollY > 350);
    });

    if (backToTop) {
        backToTop.addEventListener('click', () => {
            window.scrollTo({ top: 0, behavior: 'smooth' });
        });
    }

    // ----- Toast Notification System -----
    const toastContainer = document.getElementById('toast-container');

    function showToast({ message, type = 'info', duration = 3000 }) {
        if (!toastContainer) return;

        const icons = {
            success: 'fa-circle-check',
            error: 'fa-circle-xmark',
            warning: 'fa-triangle-exclamation',
            info: 'fa-circle-info'
        };

        const toast = document.createElement('div');
        toast.className = `toast ${type}`;
        toast.innerHTML = `<i class="fa-regular ${icons[type] || icons.info}"></i><span>${message}</span>`;
        toastContainer.appendChild(toast);

        setTimeout(() => {
            toast.style.opacity = '0';
            toast.style.transform = 'translateY(10px)';
            setTimeout(() => toast.remove(), 300);
        }, duration);
    }

    // Expose globally
    window.showToast = showToast;

    // ----- Animated Counters (IntersectionObserver) -----
    const counters = document.querySelectorAll('.counter');
    if (counters.length > 0) {
        const counterObserver = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const counter = entry.target;
                    const target = Number(counter.dataset.target || 0);
                    const suffix = counter.dataset.suffix || '';
                    const duration = 1500;
                    let start = 0;
                    const startTime = performance.now();

                    function updateCounter(currentTime) {
                        const elapsed = currentTime - startTime;
                        const progress = Math.min(elapsed / duration, 1);
                        const easeOut = 1 - Math.pow(1 - progress, 3);
                        const current = Math.round(easeOut * target);
                        counter.textContent = current + suffix;
                        if (progress < 1) {
                            requestAnimationFrame(updateCounter);
                        }
                    }

                    requestAnimationFrame(updateCounter);
                    counterObserver.unobserve(counter);
                }
            });
        }, { threshold: 0.3 });

        counters.forEach(c => counterObserver.observe(c));
    }

    // ----- Smooth Scroll for Anchor Links -----
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            const targetId = this.getAttribute('href');
            if (targetId === '#') return;
            const target = document.querySelector(targetId);
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });

    // ----- Wishlist Toggle (Frontend + AJAX) -----
    document.querySelectorAll('.wishlist-btn').forEach(btn => {
        btn.addEventListener('click', async function() {
            const icon = this.querySelector('i');
            const courseId = this.dataset.courseId;
            const isActive = this.classList.contains('active');

            if (courseId) {
                try {
                    const response = await fetch('/ajax/toggle-wishlist/', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/x-www-form-urlencoded',
                            'X-Requested-With': 'XMLHttpRequest',
                            'X-CSRFToken': getCSRFToken()
                        },
                        body: `course_id=${courseId}`
                    });
                    const data = await response.json();
                    if (data.status === 'added') {
                        this.classList.add('active');
                        if (icon) { icon.classList.remove('fa-regular'); icon.classList.add('fa-solid'); }
                        showToast({ message: 'Added to wishlist ❤️', type: 'success' });
                    } else if (data.status === 'removed') {
                        this.classList.remove('active');
                        if (icon) { icon.classList.remove('fa-solid'); icon.classList.add('fa-regular'); }
                        showToast({ message: 'Removed from wishlist', type: 'info' });
                    }
                } catch (err) {
                    // Fallback: toggle locally if not logged in
                    toggleLocalWishlist(this, icon);
                }
            } else {
                toggleLocalWishlist(this, icon);
            }
        });
    });

    function toggleLocalWishlist(btn, icon) {
        btn.classList.toggle('active');
        if (icon) {
            icon.classList.toggle('fa-regular');
            icon.classList.toggle('fa-solid');
        }
        const isActive = btn.classList.contains('active');
        showToast({
            message: isActive ? 'Added to wishlist ❤️' : 'Removed from wishlist',
            type: isActive ? 'success' : 'info'
        });
    }

    // ----- Share Button -----
    document.querySelectorAll('.share-course-btn').forEach(button => {
        button.addEventListener('click', async function() {
            const url = this.dataset.url || window.location.href;
            const fullUrl = window.location.origin + url;

            if (navigator.share) {
                try {
                    await navigator.share({
                        title: document.title,
                        url: fullUrl,
                    });
                } catch (err) {
                    if (err.name !== 'AbortError') {
                        fallbackCopy(fullUrl, this);
                    }
                }
            } else {
                fallbackCopy(fullUrl, this);
            }
        });
    });

    function fallbackCopy(url, button) {
        navigator.clipboard.writeText(url).then(() => {
            const original = button.innerHTML;
            button.innerHTML = '<i class="fa-solid fa-check me-1"></i>Copied';
            setTimeout(() => button.innerHTML = original, 2000);
            showToast({ message: 'Link copied to clipboard!', type: 'success' });
        });
    }

    // ----- Chart.js Initialization -----
    function initCharts() {
        if (typeof Chart === 'undefined') return;

        const chartDefaults = {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: true,
                    position: 'bottom',
                    labels: { padding: 15, usePointStyle: true, font: { family: 'Inter' } }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    grid: { color: 'rgba(148, 163, 184, 0.1)' },
                    ticks: { font: { family: 'Inter' } }
                },
                x: {
                    grid: { display: false },
                    ticks: { font: { family: 'Inter' } }
                }
            }
        };

        const charts = [
            {
                selector: '#studentChart',
                type: 'line',
                labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
                datasets: [{
                    label: 'Performance',
                    data: [70, 76, 82, 81, 88, 92],
                    borderColor: '#2563eb',
                    backgroundColor: 'rgba(37, 99, 235, 0.1)',
                    fill: true,
                    tension: 0.4,
                    borderWidth: 3,
                    pointBackgroundColor: '#2563eb',
                    pointRadius: 4
                }]
            },
            {
                selector: '#facultyChart',
                type: 'line',
                labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'],
                datasets: [{
                    label: 'Engagement',
                    data: [60, 72, 74, 79, 82, 86],
                    borderColor: '#7c3aed',
                    backgroundColor: 'rgba(124, 58, 237, 0.1)',
                    fill: true,
                    tension: 0.4,
                    borderWidth: 3,
                    pointBackgroundColor: '#7c3aed',
                    pointRadius: 4
                }]
            },
            {
                selector: '#adminChart',
                type: 'doughnut',
                labels: ['Students', 'Faculty', 'Courses', 'Departments'],
                datasets: [{
                    data: [1200, 150, 80, 35],
                    backgroundColor: ['#2563eb', '#7c3aed', '#10b981', '#f59e0b'],
                    borderWidth: 0
                }]
            },
            {
                selector: '#placementChart',
                type: 'bar',
                labels: ['Engineering', 'Management', 'CS', 'Arts', 'Science'],
                datasets: [{
                    label: 'Placement %',
                    data: [92, 87, 95, 78, 85],
                    backgroundColor: ['#2563eb', '#7c3aed', '#10b981', '#f59e0b', '#ef4444'],
                    borderRadius: 6,
                    borderWidth: 0
                }]
            },
            {
                selector: '#admissionTrendChart',
                type: 'line',
                labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug'],
                datasets: [{
                    label: 'Applications',
                    data: [120, 180, 240, 310, 290, 350, 420, 380],
                    borderColor: '#10b981',
                    backgroundColor: 'rgba(16, 185, 129, 0.1)',
                    fill: true,
                    tension: 0.4,
                    borderWidth: 3,
                    pointBackgroundColor: '#10b981',
                    pointRadius: 4
                }]
            },
            {
                selector: '#revenueChart',
                type: 'bar',
                labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
                datasets: [{
                    label: 'Revenue (₹ Lakhs)',
                    data: [45, 52, 48, 65, 58, 72],
                    backgroundColor: 'rgba(37, 99, 235, 0.7)',
                    borderRadius: 6,
                    borderWidth: 0
                }]
            }
        ];

        charts.forEach(config => {
            const canvas = document.querySelector(config.selector);
            if (!canvas) return;
            try {
                new Chart(canvas, {
                    type: config.type,
                    data: {
                        labels: config.labels,
                        datasets: config.datasets
                    },
                    options: {
                        ...chartDefaults,
                        cutout: config.type === 'doughnut' ? '65%' : undefined,
                        plugins: {
                            ...chartDefaults.plugins,
                            legend: {
                                ...chartDefaults.plugins.legend,
                                display: config.type === 'doughnut'
                            }
                        }
                    }
                });
            } catch (e) {
                console.warn('Chart init error for', config.selector, e);
            }
        });
    }

    // Init charts when DOM is ready
    if (document.readyState === 'complete') {
        initCharts();
    } else {
        window.addEventListener('load', initCharts);
    }

    // ----- Newsletter Form AJAX -----
    document.querySelectorAll('.newsletter-form').forEach(form => {
        form.addEventListener('submit', async function(e) {
            e.preventDefault();
            const emailInput = this.querySelector('input[type="email"]');
            if (!emailInput || !emailInput.value.trim()) {
                showToast({ message: 'Please enter your email address', type: 'warning' });
                return;
            }

            const formData = new FormData(this);
            formData.append('X-Requested-With', 'XMLHttpRequest');

            try {
                const response = await fetch(this.action, {
                    method: 'POST',
                    headers: {
                        'X-CSRFToken': getCSRFToken(),
                        'X-Requested-With': 'XMLHttpRequest'
                    },
                    body: formData
                });
                const data = await response.json();
                if (data.success) {
                    showToast({ message: data.message || 'Subscribed successfully! 🎉', type: 'success' });
                    emailInput.value = '';
                } else {
                    showToast({ message: 'Subscription failed. Try again.', type: 'error' });
                }
            } catch (err) {
                showToast({ message: 'Network error. Please try again.', type: 'error' });
            }
        });
    });

    // ----- Compare Button (LocalStorage) -----
    const COMPARE_KEY = 'kdpixcel-compare';
    document.querySelectorAll('.compare-btn').forEach(btn => {
        btn.addEventListener('click', function() {
            const id = this.dataset.id;
            const type = this.dataset.type || 'course';
            const stored = JSON.parse(localStorage.getItem(COMPARE_KEY) || '{"courses":[],"colleges":[]}');
            const key = type === 'college' ? 'colleges' : 'courses';

            const idx = stored[key].indexOf(id);
            if (idx > -1) {
                stored[key].splice(idx, 1);
                this.classList.remove('active');
                showToast({ message: `Removed from compare`, type: 'info' });
            } else {
                if (stored[key].length >= 3) {
                    showToast({ message: 'Maximum 3 items can be compared', type: 'warning' });
                    return;
                }
                stored[key].push(id);
                this.classList.add('active');
                showToast({ message: `Added to compare`, type: 'success' });
            }
            localStorage.setItem(COMPARE_KEY, JSON.stringify(stored));
        });
    });

    // ----- Recently Viewed (LocalStorage) -----
    function trackRecentlyViewed(type, id, title) {
        const key = 'kdpixcel-recent';
        const stored = JSON.parse(localStorage.getItem(key) || '[]');
        const filtered = stored.filter(item => !(item.type === type && item.id === id));
        filtered.unshift({ type, id, title, timestamp: Date.now() });
        localStorage.setItem(key, JSON.stringify(filtered.slice(0, 10)));
    }

    // Auto-track page views for course/college detail pages
    const pageData = document.body.dataset;
    if (pageData.recentType && pageData.recentId) {
        trackRecentlyViewed(pageData.recentType, pageData.recentId, pageData.recentTitle || '');
    }

    // ----- Floating Chat Button -----
    const floatingChat = document.querySelector('.floating-chat');
    if (floatingChat) {
        floatingChat.addEventListener('click', () => {
            // Simple AI Chatbot UI toggle
            let chatModal = document.getElementById('chat-modal');
            if (!chatModal) {
                chatModal = document.createElement('div');
                chatModal.id = 'chat-modal';
                chatModal.className = 'modal-overlay';
                chatModal.innerHTML = `
                    <div class="modal-content" style="max-width: 24rem;">
                        <button class="modal-close" id="chat-close">&times;</button>
                        <h3 class="mb-3">🤖 Campus AI Assistant</h3>
                        <div id="chat-messages" style="max-height: 300px; overflow-y: auto; margin-bottom: 1rem; display: grid; gap: 0.5rem;">
                            <div style="background: var(--primary-soft); padding: 0.75rem; border-radius: 12px; align-self: flex-start; max-width: 80%;">
                                Hello! I'm Campus AI. Ask me about courses, admissions, fees, or anything about our campus!
                            </div>
                        </div>
                        <div class="d-flex gap-2">
                            <input type="text" id="chat-input" class="form-control" placeholder="Type your question..." style="flex: 1;">
                            <button id="chat-send" class="btn btn-primary btn-sm">Send</button>
                        </div>
                    </div>
                `;
                document.body.appendChild(chatModal);

                const chatInput = chatModal.querySelector('#chat-input');
                const chatSend = chatModal.querySelector('#chat-send');
                const chatMessages = chatModal.querySelector('#chat-messages');

                const responses = [
                    "Great choice! Our courses are designed for career success.",
                    "Admissions are currently open for the 2026 intake.",
                    "You can check the fees on the course detail page.",
                    "We offer merit-based and need-based scholarships.",
                    "Our placement rate is over 90% across programs.",
                    "Feel free to explore our courses page for more details!",
                    "You can apply directly from the admissions page.",
                    "Our campus has state-of-the-art facilities and labs."
                ];

                function addMessage(text, isUser = false) {
                    const msg = document.createElement('div');
                    msg.style.cssText = `padding: 0.75rem; border-radius: 12px; max-width: 80%; ${isUser ? 'background: var(--primary); color: #fff; align-self: flex-end;' : 'background: var(--primary-soft); align-self: flex-start;'}`;
                    msg.textContent = text;
                    chatMessages.appendChild(msg);
                    chatMessages.scrollTop = chatMessages.scrollHeight;
                }

                function handleChat() {
                    const msg = chatInput.value.trim();
                    if (!msg) return;
                    addMessage(msg, true);
                    chatInput.value = '';
                    setTimeout(() => {
                        addMessage(responses[Math.floor(Math.random() * responses.length)]);
                    }, 600 + Math.random() * 600);
                }

                chatSend.addEventListener('click', handleChat);
                chatInput.addEventListener('keypress', e => {
                    if (e.key === 'Enter') handleChat();
                });

                chatModal.querySelector('#chat-close').addEventListener('click', () => {
                    chatModal.classList.remove('open');
                });
            }
            chatModal.classList.toggle('open');
        });
    }

    // ----- Gallery Lightbox -----
    document.querySelectorAll('.gallery-tile').forEach(tile => {
        tile.addEventListener('click', function() {
            const img = this.querySelector('img');
            if (!img) return;

            let lightbox = document.getElementById('lightbox-modal');
            if (!lightbox) {
                lightbox = document.createElement('div');
                lightbox.id = 'lightbox-modal';
                lightbox.className = 'modal-overlay';
                lightbox.innerHTML = `
                    <div style="max-width: 60rem; width: 100%; position: relative;">
                        <button class="modal-close" id="lightbox-close">&times;</button>
                        <img id="lightbox-image" src="" alt="" style="width:100%; border-radius: 16px; max-height: 80vh; object-fit: contain;">
                    </div>
                `;
                document.body.appendChild(lightbox);
                lightbox.addEventListener('click', function(e) {
                    if (e.target === this || e.target.closest('#lightbox-close')) {
                        this.classList.remove('open');
                    }
                });
            }

            lightbox.querySelector('#lightbox-image').src = img.src;
            lightbox.classList.add('open');
        });
    });

    // ----- Tabbed Interface -----
    document.querySelectorAll('.tab-nav').forEach(nav => {
        nav.querySelectorAll('.tab-btn').forEach(btn => {
            btn.addEventListener('click', function() {
                const target = this.dataset.tab;
                const parent = this.closest('.tab-nav').parentElement;

                // Update button states within this nav
                nav.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
                this.classList.add('active');

                // Update panels within this container
                parent.querySelectorAll('.tab-panel').forEach(panel => {
                    panel.classList.toggle('active', panel.id === target);
                });
            });
        });
    });

    // ----- Form Validation Enhancement -----
    document.querySelectorAll('form[novalidate]').forEach(form => {
        form.addEventListener('submit', function(e) {
            const requiredFields = this.querySelectorAll('[required]');
            let valid = true;

            requiredFields.forEach(field => {
                if (!field.value.trim()) {
                    field.style.borderColor = '#ef4444';
                    valid = false;
                    field.addEventListener('input', function() {
                        this.style.borderColor = '';
                    }, { once: true });
                }
            });

            if (!valid) {
                e.preventDefault();
                showToast({ message: 'Please fill in all required fields', type: 'warning' });
            }
        });
    });

    // ----- Profile Image Preview -----
    document.querySelectorAll('input[type="file"][accept*="image"]').forEach(input => {
        input.addEventListener('change', function() {
            const file = this.files[0];
            if (!file) return;

            const preview = this.closest('form')?.querySelector('.image-preview') ||
                           document.getElementById('profile-preview');
            if (preview) {
                const reader = new FileReader();
                reader.onload = (e) => { preview.src = e.target.result; };
                reader.readAsDataURL(file);
            }
        });
    });

    // ----- Active Nav Link Highlight -----
    const currentPath = window.location.pathname;
    document.querySelectorAll('.site-nav a, .dashboard-nav a').forEach(link => {
        const href = link.getAttribute('href');
        if (href && href !== '#' && currentPath.startsWith(href)) {
            link.classList.add('active');
        }
    });

    // ----- Helper: Get CSRF Token -----
    function getCSRFToken() {
        const csrfMeta = document.querySelector('meta[name="csrf-token"]');
        if (csrfMeta) return csrfMeta.getAttribute('content');

        const cookie = document.cookie.split(';').find(c => c.trim().startsWith('csrftoken='));
        return cookie ? cookie.split('=')[1] : '';
    }

    // ----- Keyboard Shortcuts -----
    document.addEventListener('keydown', function(e) {
        // Escape key closes modals
        if (e.key === 'Escape') {
            document.querySelectorAll('.modal-overlay.open').forEach(m => m.classList.remove('open'));
        }

        // Ctrl+K to focus search
        if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
            e.preventDefault();
            const searchInput = document.querySelector('input[name="q"], input[placeholder*="Search"], input[placeholder*="search"]');
            if (searchInput) searchInput.focus();
        }
    });

    // ----- Initialize tooltips if Bootstrap is loaded -----
    document.addEventListener('DOMContentLoaded', function() {
        if (typeof bootstrap !== 'undefined' && bootstrap.Tooltip) {
            document.querySelectorAll('[data-bs-toggle="tooltip"]').forEach(el => {
                new bootstrap.Tooltip(el);
            });
        }
    }); 

    console.log('🏫 KDPIXCEL COLLAGE — Premium UI initialized');
})();

