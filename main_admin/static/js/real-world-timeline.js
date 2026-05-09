document.addEventListener("DOMContentLoaded", function () {
    const track = document.getElementById("timelineTrack");
    const prevBtn = document.getElementById("prevBtn");
    const nextBtn = document.getElementById("nextBtn");

    if (!track) return;

    // 1. Duplicate content twice to ensure there's always a "next" item visible
    // This prevents the "white gap" during fast scrolling
    const originalContent = track.innerHTML;
    track.innerHTML = originalContent + originalContent + originalContent;

    let currentTranslate = 0;
    let isPaused = false;
    const speed = 0.8; // Pixels per frame

    // 2. The Animation Loop
    function step() {
        if (!isPaused) {
            currentTranslate -= speed;

            // The "Reset" Point
            // We reset once we've scrolled past the first full set of items
            const firstSetWidth = track.scrollWidth / 3;

            if (Math.abs(currentTranslate) >= firstSetWidth) {
                currentTranslate = 0;
            }

            track.style.transform = `translateX(${currentTranslate}px)`;
        }
        requestAnimationFrame(step);
    }

    // Start the auto-scroll
    requestAnimationFrame(step);

    // 3. Navigation Buttons (Manual Overrides)
    nextBtn?.addEventListener("click", () => {
        currentTranslate -= 400; // Slide forward
        checkBounds();
    });

    prevBtn?.addEventListener("click", () => {
        currentTranslate += 400; // Slide backward
        checkBounds();
    });

    // Helper to ensure manual clicks don't go out of bounds
    function checkBounds() {
        const firstSetWidth = track.scrollWidth / 3;
        if (currentTranslate > 0) {
            currentTranslate = -firstSetWidth;
        } else if (Math.abs(currentTranslate) >= firstSetWidth * 2) {
            currentTranslate = -firstSetWidth;
        }
        track.style.transform = `translateX(${currentTranslate}px)`;
    }

    // 4. Hover Controls
    track.addEventListener("mouseenter", () => {
        isPaused = true;
        track.style.transition = "transform 0.5s cubic-bezier(0.23, 1, 0.32, 1)";
    });

    track.addEventListener("mouseleave", () => {
        isPaused = false;
        track.style.transition = "none"; // Remove transition for smooth auto-scroll
    });
});