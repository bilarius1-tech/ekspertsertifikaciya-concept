(function () {
  var toggle = document.querySelector(".nav-toggle");
  var mobileNav = document.getElementById("mobile-nav");
  var closeOnLinks = mobileNav ? mobileNav.querySelectorAll("a") : [];

  function setNav(open) {
    if (!toggle || !mobileNav) return;
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
    mobileNav.classList.toggle("is-open", open);
    document.body.classList.toggle("nav-open", open);
    var iconOpen = toggle.querySelector("[data-icon=open]");
    var iconClose = toggle.querySelector("[data-icon=close]");
    if (iconOpen && iconClose) {
      iconOpen.hidden = open;
      iconClose.hidden = !open;
    }
    if (open) {
      var first = mobileNav.querySelector("a");
      if (first) first.focus();
    }
  }

  if (toggle && mobileNav) {
    toggle.addEventListener("click", function () {
      setNav(toggle.getAttribute("aria-expanded") !== "true");
    });
    closeOnLinks.forEach(function (link) {
      link.addEventListener("click", function () {
        setNav(false);
      });
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") setNav(false);
    });
  }

  var form = document.getElementById("lead-form");
  var success = document.getElementById("form-success");
  if (form && success) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      form.classList.add("is-hidden");
      success.classList.add("is-visible");
      success.focus();
    });
  }
})();
