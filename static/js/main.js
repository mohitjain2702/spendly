// main.js — students will add JavaScript here as features are built

// "See how it works" video modal (landing page)
const videoModal = document.getElementById("video-modal");

if (videoModal) {
    const videoFrame = document.getElementById("video-frame");

    function openVideo(event) {
        event.preventDefault();
        videoFrame.src = videoFrame.dataset.src;
        videoModal.hidden = false;
    }

    function closeVideo() {
        videoModal.hidden = true;
        // Removing the src unloads the player, so the video stops
        videoFrame.removeAttribute("src");
    }

    document.getElementById("video-open").addEventListener("click", openVideo);
    document.getElementById("video-close").addEventListener("click", closeVideo);

    videoModal.addEventListener("click", function (event) {
        // Only the backdrop itself, not anything inside the box
        if (event.target === videoModal) closeVideo();
    });
}

// Registration form: stop the submit if the two passwords differ
const registerForm = document.getElementById("register-form");

if (registerForm) {
    const passwordInput = document.getElementById("password");
    const confirmInput = document.getElementById("confirm_password");
    const registerError = document.getElementById("register-error");

    registerForm.addEventListener("submit", function (event) {
        if (passwordInput.value === confirmInput.value) return;

        event.preventDefault();
        registerError.textContent = "Passwords do not match.";
        registerError.hidden = false;
        passwordInput.focus();
    });
}
