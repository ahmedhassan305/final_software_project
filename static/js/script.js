document.addEventListener("DOMContentLoaded", () => {
    const yearElement = document.getElementById("currentYear");
    if (yearElement) {
        yearElement.textContent = `Academic Project Demo ${new Date().getFullYear()}`;
    }

    document.querySelectorAll(".confirm-delete").forEach((button) => {
        button.addEventListener("click", (event) => {
            const confirmed = window.confirm("Are you sure you want to delete this product?");
            if (!confirmed) {
                event.preventDefault();
            }
        });
    });
});
