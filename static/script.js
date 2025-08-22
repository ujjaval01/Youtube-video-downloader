document.getElementById("downloadForm").addEventListener("submit", function (e) {
    e.preventDefault();

    const progressContainer = document.getElementById("progressContainer");
    const progressFill = document.getElementById("progressFill");
    const progressText = document.getElementById("progressText");

    progressContainer.classList.remove("hidden");
    progressFill.style.width = "0%";
    progressText.textContent = "Starting download...";

    let fakeProgress = 0;
    const interval = setInterval(() => {
        fakeProgress += 10;
        progressFill.style.width = fakeProgress + "%";
        progressText.textContent = "Downloading... " + fakeProgress + "%";

        if (fakeProgress >= 100) {
            clearInterval(interval);
            progressText.textContent = "Download complete 🎉";
        }
    }, 500);

    // Actually submit form after showing fake progress
    setTimeout(() => {
        e.target.submit();
    }, 2000);
});
