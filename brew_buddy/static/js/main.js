const navToggle = document.querySelector(".nav-toggle");
const navLinks = document.querySelector(".nav-links");

if (navToggle && navLinks) {
  navToggle.addEventListener("click", () => {
    const isOpen = navLinks.classList.toggle("open");
    navToggle.setAttribute("aria-expanded", String(isOpen));
  });
}

// Automatically hide success messages after a short delay.
document.querySelectorAll(".message").forEach((message) => {
  window.setTimeout(() => message.classList.add("fade-out"), 3500);
});
