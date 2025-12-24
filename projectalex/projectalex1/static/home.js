/* ==============================
   AVASKAR PREMIUM INTERACTIONS
============================== */

// Input focus glow
document.querySelectorAll("input").forEach(input => {
    input.addEventListener("focus", () => {
        input.style.background = "#ffffff";
    });
    input.addEventListener("blur", () => {
        input.style.background = "rgba(255,255,255,0.85)";
    });
});

// Button ripple
document.querySelectorAll("button").forEach(btn => {
    btn.addEventListener("click", e => {
        const ripple = document.createElement("span");
        ripple.style.position = "absolute";
        ripple.style.width = ripple.style.height = "200px";
        ripple.style.borderRadius = "50%";
        ripple.style.background = "rgba(255,255,255,0.6)";
        ripple.style.transform = "scale(0)";
        ripple.style.animation = "ripple 700ms linear";
        ripple.style.pointerEvents = "none";

        const rect = btn.getBoundingClientRect();
        ripple.style.left = `${e.clientX - rect.left - 100}px`;
        ripple.style.top = `${e.clientY - rect.top - 100}px`;

        btn.style.position = "relative";
        btn.style.overflow = "hidden";
        btn.appendChild(ripple);

        setTimeout(() => ripple.remove(), 700);
    });
});

// Ripple animation style
const rippleStyle = document.createElement("style");
rippleStyle.innerHTML = `
@keyframes ripple {
    to {
        transform: scale(4);
        opacity: 0;
    }
}`;
document.head.appendChild(rippleStyle);

// Subtle parallax on mouse move
document.addEventListener("mousemove", e => {
    document.querySelectorAll(".bg-blob").forEach((blob, i) => {
        const speed = (i + 1) * 0.015;
        blob.style.transform = `translate(${e.clientX * speed}px, ${e.clientY * speed}px)`;
    });
});
