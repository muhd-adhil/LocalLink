// LOCAL LINK — UI JavaScript
// Handles: navbar, tabs, toast messages, mobile menu, search

document.addEventListener('DOMContentLoaded', function() {
  initNavbar();
  initMobileMenu();
  initScrollToTop();
  initUserMenu();
  initDjangoMessages();
  initBookingTabs();
  initLoginTabs();
  initPasswordToggles();
  initSearchInteraction();
});

// NAVBAR — scroll effect & active page
function initNavbar() {
  var navbar = document.getElementById('navbar');
  if (!navbar) return;
  window.addEventListener('scroll', function() {
    if (window.pageYOffset > 60) {
      navbar.style.backgroundColor = '#0a0a1a';
      navbar.style.boxShadow = '0 2px 12px rgba(0,0,0,.4)';
    } else {
      navbar.style.backgroundColor = '#0a0a1a';
      navbar.style.boxShadow = 'none';
    }
  });
}

// MOBILE MENU
function initMobileMenu() {
  var toggle = document.getElementById('navToggle');
  var links = document.getElementById('navLinks');
  var cta = document.getElementById('navCta');
  if (!toggle) return;

  toggle.addEventListener('click', function() {
    var isOpen = links.classList.contains('active');
    if (isOpen) {
      links.classList.remove('active');
      cta.classList.remove('active');
      links.classList.add('hidden');
      cta.classList.add('hidden');
    } else {
      links.classList.remove('hidden');
      cta.classList.remove('hidden');
      links.classList.add('active');
      cta.classList.add('active');
      // Override for mobile: show as column
      links.style.display = 'flex';
      links.style.flexDirection = 'column';
      links.style.position = 'absolute';
      links.style.top = '100%';
      links.style.left = '0';
      links.style.right = '0';
      links.style.background = '#0a0a1a';
      links.style.padding = '20px';
      links.style.gap = '16px';
      links.style.borderBottom = '1px solid #2a2a4a';

      cta.style.display = 'flex';
      cta.style.flexDirection = 'column';
      cta.style.position = 'absolute';
      cta.style.top = 'calc(100% + ' + links.scrollHeight + 'px)';
      cta.style.left = '0';
      cta.style.right = '0';
      cta.style.background = '#0a0a1a';
      cta.style.padding = '20px';
      cta.style.gap = '12px';
    }
  });
}

// USER MENU DROPDOWN
function initUserMenu() {
  document.addEventListener('click', function(e) {
    var userEl = e.target.closest('.navbar__user');
    var menus = document.querySelectorAll('.navbar__user');
    menus.forEach(function(u) {
      if (u !== userEl) {
        var menu = u.querySelector('.navbar__user-menu');
        if (menu) menu.classList.add('hidden');
      }
    });
    if (userEl) {
      var menu = userEl.querySelector('.navbar__user-menu');
      if (menu) menu.classList.toggle('hidden');
    }
  });
}

// SCROLL TO TOP
function initScrollToTop() {
  var btn = document.getElementById('scrollTop');
  if (!btn) return;
  window.addEventListener('scroll', function() {
    if (window.pageYOffset > 500) {
      btn.style.opacity = '1';
      btn.style.visibility = 'visible';
    } else {
      btn.style.opacity = '0';
      btn.style.visibility = 'hidden';
    }
  });
  btn.addEventListener('click', function() {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });
}

// DJANGO MESSAGES -> TOAST
function initDjangoMessages() {
  var container = document.getElementById('django-messages');
  if (!container) return;
  var msgs = container.querySelectorAll('span');
  msgs.forEach(function(msg) {
    var type = msg.dataset.type || 'success';
    showToast(msg.textContent, type.includes('error') ? 'error' : 'success');
  });
}

function showToast(message, type) {
  type = type || 'success';
  var existing = document.querySelector('.app-toast');
  if (existing) existing.remove();

  var toast = document.createElement('div');
  toast.className = 'app-toast';
  toast.style.cssText = 'position:fixed;bottom:30px;left:50%;transform:translateX(-50%) translateY(20px);padding:14px 24px;border-radius:10px;display:flex;align-items:center;gap:10px;z-index:9999;opacity:0;transition:all .3s ease;font-size:.9rem;color:#fff;max-width:90%;box-shadow:0 8px 24px rgba(0,0,0,.5);';
  toast.style.background = type === 'success' ? '#16213e' : '#16213e';
  toast.style.borderLeft = '4px solid ' + (type === 'success' ? '#10b981' : '#ef4444');
  toast.innerHTML = '<span>' + (type === 'success' ? '✅' : '❌') + '</span><span>' + message + '</span>';
  document.body.appendChild(toast);

  setTimeout(function() {
    toast.style.opacity = '1';
    toast.style.transform = 'translateX(-50%) translateY(0)';
  }, 50);
  setTimeout(function() {
    toast.style.opacity = '0';
    toast.style.transform = 'translateX(-50%) translateY(20px)';
    setTimeout(function() { toast.remove(); }, 300);
  }, 3500);
}

// BOOKING PAGE TABS
function initBookingTabs() {
  var bookTab = document.getElementById('bookTab');
  var myTab = document.getElementById('myBookingsTab');
  var bookSection = document.getElementById('bookSection');
  var mySection = document.getElementById('myBookingsSection');
  if (!bookTab || !myTab) return;

  bookTab.addEventListener('click', function() {
    bookTab.className = bookTab.className.replace('bg-transparent text-gray-400', '').replace('bg-dark-700 text-accent', '') + ' bg-dark-700 text-accent';
    myTab.className = myTab.className.replace('bg-dark-700 text-accent', '').replace('bg-transparent text-gray-400', '') + ' bg-transparent text-gray-400';
    bookSection.style.display = 'block';
    mySection.style.display = 'none';
  });
  myTab.addEventListener('click', function() {
    myTab.className = myTab.className.replace('bg-transparent text-gray-400', '').replace('bg-dark-700 text-accent', '') + ' bg-dark-700 text-accent';
    bookTab.className = bookTab.className.replace('bg-dark-700 text-accent', '').replace('bg-transparent text-gray-400', '') + ' bg-transparent text-gray-400';
    mySection.style.display = 'block';
    bookSection.style.display = 'none';
  });
}

// LOGIN PAGE TABS
function initLoginTabs() {
  var loginTab = document.getElementById('loginTab');
  var signupTab = document.getElementById('signupTab');
  var loginForm = document.getElementById('loginForm');
  var signupForm = document.getElementById('signupForm');
  if (!loginTab) return;

  loginTab.addEventListener('click', function() {
    loginTab.className = loginTab.className.replace('bg-transparent text-gray-400', '').replace('bg-dark-700 text-accent', '') + ' bg-dark-700 text-accent';
    signupTab.className = signupTab.className.replace('bg-dark-700 text-accent', '').replace('bg-transparent text-gray-400', '') + ' bg-transparent text-gray-400';
    loginForm.style.display = 'block';
    signupForm.style.display = 'none';
  });
  signupTab.addEventListener('click', function() {
    signupTab.className = signupTab.className.replace('bg-transparent text-gray-400', '').replace('bg-dark-700 text-accent', '') + ' bg-dark-700 text-accent';
    loginTab.className = loginTab.className.replace('bg-dark-700 text-accent', '').replace('bg-transparent text-gray-400', '') + ' bg-transparent text-gray-400';
    signupForm.style.display = 'block';
    loginForm.style.display = 'none';
  });
}

// PASSWORD TOGGLE
function initPasswordToggles() {
  document.querySelectorAll('.password-toggle').forEach(function(btn) {
    btn.addEventListener('click', function() {
      var input = btn.previousElementSibling;
      if (input.type === 'password') {
        input.type = 'text';
        btn.textContent = 'Hide';
      } else {
        input.type = 'password';
        btn.textContent = 'Show';
      }
    });
  });
}

// HERO SEARCH
function initSearchInteraction() {
  var input = document.getElementById('search-input');
  var btn = document.getElementById('btn-search');
  if (!input || !btn) return;

  // Typewriter placeholder effect
  var suggestions = ['Plumbing repair...', 'Home cleaning...', 'Electrical work...', 'Painting service...', 'AC repair...'];
  var pIdx = 0, cIdx = 0, isDeleting = false, isPaused = false;

  function typeEffect() {
    if (document.activeElement === input) return setTimeout(typeEffect, 200);
    var current = suggestions[pIdx];
    if (isPaused) { isPaused = false; isDeleting = true; return setTimeout(typeEffect, 1500); }
    if (isDeleting) {
      cIdx--;
      input.placeholder = current.substring(0, cIdx);
      if (cIdx === 0) { isDeleting = false; pIdx = (pIdx + 1) % suggestions.length; }
      return setTimeout(typeEffect, 40);
    }
    cIdx++;
    input.placeholder = current.substring(0, cIdx);
    if (cIdx === current.length) isPaused = true;
    setTimeout(typeEffect, 80);
  }
  setTimeout(typeEffect, 1500);

  btn.addEventListener('click', function() {
    var q = input.value.trim();
    if (q) window.location.href = '/services/?q=' + encodeURIComponent(q);
  });
  input.addEventListener('keypress', function(e) {
    if (e.key === 'Enter') btn.click();
  });
}
