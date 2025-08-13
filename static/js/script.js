document.addEventListener("DOMContentLoaded", function () {
    const uploadArea = document.getElementById("upload-area");
    const fileInput = document.getElementById("fileInput");
    const form = document.querySelector("form");
    const button = form.querySelector("button");

    // Click to open file dialog
    uploadArea.addEventListener("click", () => fileInput.click());

    // Highlight on dragover
    uploadArea.addEventListener("dragover", (e) => {
        e.preventDefault();
        uploadArea.classList.add("dragover");
    });

    // Remove highlight on dragleave
    uploadArea.addEventListener("dragleave", () => {
        uploadArea.classList.remove("dragover");
    });

    // Handle file drop
    uploadArea.addEventListener("drop", (e) => {
        e.preventDefault();
        uploadArea.classList.remove("dragover");
        const file = e.dataTransfer.files[0];
        if (file) {
            fileInput.files = e.dataTransfer.files;
            uploadArea.querySelector("p").textContent = `Selected: ${file.name}`;
        }
    });

    // Show file name on file select
    fileInput.addEventListener("change", () => {
        const file = fileInput.files[0];
        if (file) {
            uploadArea.querySelector("p").textContent = `Selected: ${file.name}`;
        }
    });

    // Change button while submitting
    form.addEventListener("submit", () => {
        button.textContent = "Predicting...";
        button.disabled = true;
    });
});
